# Reference results

This folder contains the numerical data used for the four truss benchmarks in the accepted article. There are 20 independent MATLAB runs for each problem. The best feasible design from each set is used for the main comparison tables.

## Results from 20 independent runs

| Truss | Best seed | Best (lb) | Mean (lb) | Sample SD (lb) | Worst (lb) | Evaluations for best run |
|---|---:|---:|---:|---:|---:|---:|
| 10-bar | 9 | 5,061.284411 | 5,071.871107 | 13.228394 | 5,113.608884 | 5,095 |
| 25-bar | 10 | 545.365839 | 546.418234 | 1.328760 | 551.433078 | 3,419 |
| 200-bar | 12 | 28,316.008693 | 31,178.402385 | 2,535.586807 | 37,985.128475 | 11,658 |
| 72-bar | 2 | 392.584089 | 486.034273 | 163.404500 | 1,137.649288 | 2,735 |

The `best_areas_truss*.csv` files contain the selected cross-sectional areas. The `best_history_truss*.csv` files give their convergence histories. The PNG previews compare the selected run with the median of the 20 runs. To regenerate the article figures with quartile bands and enlarged final panels, run `python tools/reproduce_statistics.py` from the repository root.

The `full_20_seed_MATLAB_run_data.zip` archive contains the original MATLAB outputs for all four problems. The full-precision data were retained for independent checking. File hashes are listed in `reference_manifest.json`.

## Feasibility checks

An independent NumPy finite element solver checked the 80 final designs across all 160 load cases. The [verification record](../../docs/VERIFICATION.md) describes the procedure. The resulting weights, stresses, and displacements agree with the stored MATLAB responses for the adopted model definitions. See `independent_feasibility_verification.csv` for the checks for each load case.

In the 25-bar example, allowable compression stresses depend on the member group. In the 200-bar example, the adopted model has no displacement limit. Node 39 is at (600, 1080) in.

The observed variation is greater for the larger discrete problems, particularly the 72-bar truss. The best values should therefore be read together with the mean, standard deviation, and run histories rather than treated as guaranteed outcomes of a single execution.

The independent calculations check the selected structural designs. They do not establish global optimality or replace the MATLAB optimization runs.
