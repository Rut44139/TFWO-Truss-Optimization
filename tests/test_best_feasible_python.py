"""Independent NumPy FEM verification of four best-feasible MATLAB outputs.
Run in the repository root: python tests/test_best_feasible_python.py
Requires NumPy. Source manifests and result CSVs are read without modification.
"""
import csv
from pathlib import Path
from independent_python_check import check
BASE=Path(__file__).resolve().parents[1]
SEEDS={"10":9,"25":10,"200":12,"72":2}
TOL_WT=1.0e-5
for tag in ("10","25","200","72"):
    with (BASE/'results'/'reference_results'/f'best_areas_truss{tag}.csv').open() as f:
        rows=list(csv.DictReader(f))
        areas=[float(row['Area_in2']) for row in rows]
    result=check(tag,areas)
    with (BASE/'results'/'reference_results'/'independent_feasibility_verification.csv').open() as f:
        refs=[r for r in csv.DictReader(f) if r['benchmark']==tag and int(r['seed'])==SEEDS[tag]]
    assert len(refs)==len(result['cases']),tag
    assert result['feasible'],f'{tag}-bar: infeasible best design under stored benchmark definition'
    assert all(abs(result['weight_lb']-float(x['weight_lb']))<TOL_WT for x in refs),tag
    for case,r in zip(result['cases'],refs):
        assert abs(case['maximum_displacement_in']-float(r['max_displacement_in']))<1.0e-7,(tag,case['case'])
        assert case['max_constraint_violation']<=1e-8,(tag,case['case'])
    print(f"PASS {tag}-bar: best seed {SEEDS[tag]}, weight={result['weight_lb']:.9f} lb, {len(refs)} load case(s)")
print('All four best-feasible designs independently verified. This does not establish global optimality.')
