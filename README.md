# Turbulent Flow of Water-Based Optimization for Truss Sizing

This repository contains the MATLAB implementation used in our study, *Turbulent Flow of Water-Based Algorithm in Structural Truss Optimization*. It covers four sizing benchmarks: the 10-bar, 25-bar, 200-bar, and 72-bar trusses.

The program combines turbulent flow of water-based optimization (TFWO) with a linear elastic truss finite element solver. Both continuous and discrete cross-sectional areas are supported. The code evaluates all prescribed load cases and keeps the lightest feasible design separate from the solution with the lowest penalized fitness.

The implementation builds on the truss-oriented TFWO formulation reported by Khaing et al. (2021). It includes corrections to the earlier MATLAB program and improvements to constraint checking and discrete section selection. These changes are described in [Algorithm notes](docs/ALGORITHM_LINEAGE.md).

**Published in [*Computation* (2026)](https://doi.org/10.3390/computation0004746287).** The numerical results were independently verified on 23 December 2026. The [verification record](docs/VERIFICATION.md) identifies the source data, tests and tolerances. The [verified designs](results/manuscript_reported_areas.csv) contain the full-precision values reported in the study.

## Getting started

Open MATLAB in the repository root and run the model checks:

```matlab
run_tests();
```

To optimize one of the four benchmark structures:

```matlab
r10  = run_benchmark('10');
r25  = run_benchmark('25');
r200 = run_benchmark('200');
r72  = run_benchmark('72');
```

You can specify a seed or change the iteration limit through an options structure:

```matlab
r25 = run_benchmark('25',struct('seed',10,'maxIter',100));
```

For 20 independent runs with seeds 1–20:

```matlab
s10  = run_repeated_study('10',20);
s25  = run_repeated_study('25',20);
s200 = run_repeated_study('200',20);
s72  = run_repeated_study('72',20);
```

The scripts save individual `.mat` files, area vectors, convergence histories, and statistical summaries in `results/generated/`. This folder is excluded from Git so that new runs do not overwrite the archived reference data.

## Benchmark problems and reference results

The table gives the lightest feasible design obtained from 20 independent runs of each benchmark.

| Benchmark | Area variables | Load cases | Best feasible weight (lb) | Seed |
|---|---|---:|---:|---:|
| 10-bar | 10 continuous | 1 | 5,061.284 | 9 |
| 25-bar | 8 continuous groups | 2 | 545.366 | 10 |
| 200-bar | 29 discrete groups | 3 | 28,316.009 | 12 |
| 72-bar | 16 discrete groups | 2 | 392.584 | 2 |

The 25-bar problem uses different allowable compression stresses for its member groups. The 200-bar problem has no displacement constraint in the adopted formulation. Its Node 39 is located at **(600, 1080) in**. The benchmark definitions are recorded in `benchmarks/` and the associated input manifests in `docs/`.

The complete 20-run results and the convergence plots are available in [Reference results](results/reference_results/README.md). The selected designs were also checked with an independent Python finite element implementation. Their calculated structural weights, member stresses, and nodal displacements agree with the stored results under the same benchmark definitions.

## Reproduce Table 8 and the convergence plots

From the repository root, use Python 3 with NumPy 1.22 or later, Matplotlib and SciPy.

```bash
python tools/reproduce_statistics.py --output results/generated/revision
```

The script reads all 80 archived MATLAB runs. It writes the per-seed endpoints, full iteration histories, pointwise quartiles and Table 8 as CSV files. It also writes Figures 6, 8, 10 and 12 in PDF, SVG and PNG formats. The shaded region is the middle 50% of the 20 best-feasible-weight histories at each iteration. The evaluation count in Table 8 belongs to the seed with the lowest final feasible weight.

## How the optimization is evaluated

Each candidate is analyzed using the same cross-sectional areas for structural weight, stiffness, stresses, displacements, and fitness. For discrete problems, trial areas are first mapped to the nearest section in the allowed catalogue.

Constraint violations are collected across the relevant load cases, and the penalized objective is

```text
fitness = weight * (1 + total_positive_violation)^2
```

The optimizer records the best feasible weight separately. This distinction matters because a small penalized objective does not necessarily indicate a design that satisfies every constraint.

## Repository layout

```text
benchmarks/                 Geometry, loads, supports, and design variables
src/                        TFWO search, truss FE analysis, and constraints
tests/                      MATLAB and independent Python checks
results/reference_results/  Best designs, run statistics, plots, and archived runs
docs/                       Formulations, benchmark data, and method notes
run_benchmark.m             Run one benchmark
run_repeated_study.m        Run multiple random seeds
run_tests.m                 Run MATLAB verification checks
```

You can inspect the archived results without running the stochastic optimization again. With Python and NumPy installed, use:

```bash
python tests/check_release_integrity.py
python tests/test_best_feasible_python.py
```

The first script checks file integrity. The second evaluates the four selected designs. To check all 80 final designs against the original MATLAB outputs, install SciPy and run

```bash
python tests/verify_archive.py
```

The independent analysis checks every displacement and member stress across 160 load cases. The [case report](results/independent_check_verified_manuscript.csv) covers the eight cases in Table 7. The 200-bar model has no displacement constraint. The checks establish feasibility under the stated models. They do not establish global optimality.

## Notes on the method

TFWO was introduced by Ghasemi et al. (2020). The code here follows the authors' subsequent truss-sizing formulation and includes revisions to some of its implementation details. In particular, whirlpool indexing was corrected and the separation score was safeguarded against a negative square-root argument. The discrete and multi-load-case evaluation procedures were also made consistent.

As a result, this repository should be regarded as a **revised TFWO implementation for truss sizing**, rather than an unchanged reproduction of the original TFWO software. See [Algorithm notes](docs/ALGORITHM_LINEAGE.md) for a brief explanation and [Operator comparison](docs/ALGORITHM_FIDELITY_AUDIT.md) for the detailed comparison.

Results from this stochastic method can vary with the random seed. We therefore provide all 20 runs for each example instead of reporting a single optimized weight without supporting data.

## Citation and license

If you use this code in your research, please cite the following article.

R. Su, S. T. Khaing, E. C. Pyone, P. Sukontasukkul, and S. Tangaramvong (2026). Turbulent flow of water-based algorithm in structural truss optimization. *Computation*. [https://doi.org/10.3390/computation0004746287](https://doi.org/10.3390/computation0004746287)

The [citation file](CITATION.cff) lists the article as the preferred citation and retains the software metadata.

The code is provided under the [MIT License](LICENSE). Researchers may reuse and extend the implementation under these terms.

For the current manuscript-to-code comparison, see [Consistency notes](docs/MANUSCRIPT_CODE_CONSISTENCY.md).
