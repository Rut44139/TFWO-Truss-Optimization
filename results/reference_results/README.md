# Reference numerical results (20 runs per benchmark)

These files accompany the revised computational study for the 10-, 25-, 200-, and 72-bar trusses only. They were generated using the revised MATLAB code supplied to the author and returned as `generated.rar`, containing 20 random seeds for every benchmark.

## Validated statistics from full-precision `.mat` files

| Benchmark | Best seed | Best feasible weight (lb) | Mean (lb) | Sample SD (lb) | Worst (lb) | Best-run candidate evaluations | Iterations |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10-bar | 9 | 5061.284411 | 5071.871107 | 13.228394 | 5113.608884 | 5095 | 150 |
| 25-bar | 10 | 545.365839 | 546.418234 | 1.328760 | 551.433078 | 3419 | 100 |
| 200-bar | 12 | 28316.008693 | 31178.402385 | 2535.586807 | 37985.128475 | 11658 | 180 |
| 72-bar | 2 | 392.584089 | 486.034273 | 163.404500 | 1137.649288 | 2735 | 80 |

All 80 `.mat` reports flag a feasible best candidate. This was additionally checked with a separate Python linear truss finite element implementation for the four selected best designs. Detailed per-load-case stress and displacement values are in `independent_feasibility_verification.csv`. Note that 200-bar has **no prescribed displacement limit** under this implementation. The numerical stress and displacement values reported are computed using full-precision areas stored in the MAT files.

The four `figure_truss*_convergence.png` files plot the best feasible weight history from the best seed and the median history of all 20 runs. The plots were generated from full-precision MAT histories. The `best_areas_truss*.csv` files preserve the selected area vector.

`full_20_seed_MATLAB_run_data.zip` retains all 244 run output files (including the 4 repeated summaries) returned by the author. The `reference_manifest.json` records the SHA256 of the user upload and MATLAB source files.

## Publication limitations

- The author confirmed X39 = 600 in (Y39 = 1080 in) for the reported 200-bar analysis. The original manuscript and source contained X39 = 60 in. Independent verification of this input against a primary published coordinate table remains outstanding; the adopted model definition is explicit.
- Numerical checks confirm agreement between the author-supplied MATLAB reports and an independent FE implementation **under the same stated benchmark definitions**. This does not prove global optimality or fairness of unrelated literature comparisons.
- The 72-bar method has considerable run-to-run variability, and several literature methods report lighter solutions than the present best run.
- The revised TFWO controller is a reconstruction of legacy algorithm code. Do not describe it as an unmodified TFWO reproduction without a methodological audit.
- Candidate structural evaluations are not the same measure as iteration counts or per-load-case linear solves.
- Native Microsoft Word equations have replaced MathType/OLE objects in the revised manuscript. A final author-side review of the nonlinear TFWO operator and the 200-bar geometric convention is still necessary.
