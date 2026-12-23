"""Check every archived final feasible design independently, without running TFWO.

Run with Python 3, NumPy and SciPy. No files are written.
"""
from pathlib import Path
import csv
import io
import json
import re
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat
from independent_python_check import check, verified_results

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "results" / "reference_results"
ARCHIVE = REF / "full_20_seed_MATLAB_run_data.zip"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(file):
    with file.open(newline="") as stream:
        return list(csv.DictReader(stream))


def verify_selected(tag, areas, table):
    design = json.loads((ROOT / "docs" / f"truss{tag}_input_manifest.json").read_text())
    code = (ROOT / "benchmarks" / f"truss{tag}.m").read_text()
    vec = re.search(r"model\.manuscriptAreas\s*=\s*\[([^]]+)\]", code)
    require(vec, f"{tag}: missing MATLAB reference vector")
    rows = [x for x in table if x["Benchmark"] == tag]
    require([int(x["Group"]) for x in rows] == list(range(1, len(areas)+1)),
            f"{tag}: incorrect group identifiers")
    np.testing.assert_array_equal([float(x["ReportedArea_in2"]) for x in rows], areas)
    np.testing.assert_array_equal(np.array(vec[1].split(), float), areas)
    np.testing.assert_array_equal(design["a"], areas)
    require(all(x["Status"]=="verified" for x in rows), f"{tag}: incorrect status")


def compare_case(run, label):
    report = run["bestFeasibleReport"]
    a = run["bestFeasibleAreas"]
    tag = run["model"].split("-")[0]
    result, u, stress = check(tag, a, return_fields=True)
    require(report["feasible"] and report["areasAllowed"] and result["feasible"], label)
    np.testing.assert_array_equal(report["areas"], a)
    np.testing.assert_allclose([report["weight"], run["bestFeasibleWeight"]],
                               result["weight_lb"], rtol=1e-11, atol=1e-9, err_msg=label)
    for key, computed, tol in [("displacement", u, 1e-10), ("stress", stress, 1e-7)]:
        np.testing.assert_allclose(computed.squeeze(), report[key], rtol=1e-9, atol=tol,
                                   equal_nan=False, err_msg=f"{label}: {key}")
    return len(result["cases"])


def main():
    table = read_csv(ROOT / "results" / "manuscript_reported_areas.csv")
    require(len(table)==63, "Expected 63 group areas")
    selected = verified_results()
    count = load_cases = iterations = 0
    with ZipFile(ARCHIVE) as z:
        require(z.testzip() is None, "Corrupt ZIP member")
        require(len([n for n in z.namelist() if n.endswith(".mat")])==80,
                "Expected 80 MATLAB files")
        for best, steps in zip(selected, [150,100,180,80]):
            tag = best["benchmark"]
            runs = []
            for seed in range(1,21):
                label = f"truss{tag}_seed{seed}.mat"
                run = loadmat(io.BytesIO(z.read(label)), simplify_cells=True)["result"]
                require(run["seed"]==seed and run["model"]==f"{tag}-bar truss", label)
                h = run["history"]
                require(h.shape==(steps,4) and np.isfinite(h).all(), label)
                np.testing.assert_array_equal(h[:,0], np.arange(1,steps+1))
                require((np.diff(h[:,2])<=0).all() and (np.diff(h[:,3])>0).all(), label)
                require(h[-1,2]==run["bestFeasibleWeight"] and h[-1,3]==run["evaluations"], label)
                load_cases += compare_case(run, label)
                runs.append(run)
                count += 1
                iterations += steps
            winner = min(runs, key=lambda r:r["bestFeasibleWeight"])
            require(winner["seed"]==best["seed"], f"{tag}: best seed mismatch")
            verify_selected(tag, winner["bestFeasibleAreas"], table)
            print(f"PASS {tag}-bar: 20 final designs, selected seed {winner['seed']}")
    require((count,load_cases,iterations)==(80,160,10200), "Incorrect archive coverage")
    print(f"Verified {count} final designs, {load_cases} load cases and {iterations} history rows.")


if __name__ == "__main__":
    main()
