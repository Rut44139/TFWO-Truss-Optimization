# Numerical verification · 23 December 2026

**Verified against the accepted article and the archived MATLAB R2024b results.** The [article by Su et al. (2026)](https://doi.org/10.3390/computation0004746287) appeared in *Computation* (manuscript ID computation-4746287).

## What was checked

| Evidence | Result |
|---|---|
| Original data | All 244 extracted files in the authors’ source archive matched the corresponding files in the public ZIP byte for byte. |
| Run histories | The 80 runs contain 10,200 iteration records across the four benchmarks. The records agree with Supplementary File S1. |
| Structural responses | An independent NumPy finite element analysis reproduced all 80 final feasible designs across 160 load cases. Every computed displacement and member stress was compared with the corresponding archived array. |
| Selected designs | All 63 full-precision group areas agree with the four selected MATLAB runs. The results match Tables 1, 3, 4, 6 and 7 at the printed precision. |
| Statistics | All four CSV files in Supplementary File S1 were reproduced byte for byte from the MATLAB archive. The 510 rows of convergence quantiles use the same 20 seeds per benchmark as Table 8. |
| Figures | Both the archived runs and the S1 histories reproduced Figures 6, 8, 10 and 12. The SVG drawings agreed after excluding export timestamps. The PDF renderings matched. |

## Reproduce the checks

From the repository root with NumPy, SciPy and Matplotlib installed, run

```bash
python tests/check_release_integrity.py
python tests/test_best_feasible_python.py
python tests/verify_archive.py
python tools/reproduce_statistics.py --output results/generated/revision
```

The first three commands read the stored files without replacing results. The last command writes the data for Table 8 and the four convergence plots to a separate directory. To regenerate the [case reports](CODE_REVIEW.md), run `python tests/independent_python_check.py`. It checks all four selected designs before writing fresh copies to `results/generated/`.

## Precision and scope

The analysis uses the full-precision field `result.bestFeasibleAreas` from each MAT file. The original MATLAB text exports contain rounded values. The maximum normalized constraint violation allowed by the study is 1e-8. The area bounds and the applicable discrete catalogues are also checked. The structural comparisons use a relative tolerance of 1e-9 for displacement and stress with absolute tolerances of 1e-10 in and 1e-7 in the model’s stress unit.

The numerical verification uses the model definitions in the accepted article. It evaluates the final designs independently and reprocesses the recorded histories. It does not repeat the stochastic search or establish a global optimum.

## Provenance

The [earlier repository snapshot](https://github.com/Rut44139/TFWO-Truss-Optimization/tree/65ac4c34815f85410d8b1fff62dae9da9e4e6aa7) preserves the original source and the diagnostic results for the superseded draft. Only the accepted design vectors are used in the current reports. The TFWO update rules, finite element calculations and archived MATLAB run files are unchanged.

The [manifest](../results/reference_results/reference_manifest.json) records separate hashes for the original source and current verification files. It also identifies the original RAR file and the public ZIP separately.
