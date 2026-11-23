# TFWO truss sizing optimization — reproducible numerical revision

This MATLAB repository supports the manuscript *Turbulent Flow of Water-Based Algorithm in Structural Truss Optimization*. It contains **only** its four retained benchmarks: the 10-bar, 25-bar, 200-bar, and 72-bar trusses. The 160-bar and unrelated legacy examples are intentionally excluded.

**Status (23 November 2026): pre-release candidate.** The author supplied **20 independent MATLAB runs for each benchmark (80 total)**. The best-feasible designs and their full-precision responses were independently checked with a separate NumPy finite-element implementation. The MATLAB optimizer itself was **not independently re-executed in the preparation environment**. The controller reconstructs and repairs an earlier codebase, so numerical results are **not** claimed to reproduce the unmodified original TFWO algorithm of 2020. See [`docs/ALGORITHM_LINEAGE.md`](docs/ALGORITHM_LINEAGE.md).

## Reproduce the four benchmark results

From the repository root, in MATLAB:

```matlab
run_tests();
r10  = run_benchmark('10');
r25  = run_benchmark('25');
r200 = run_benchmark('200');
r72  = run_benchmark('72');
```

Use 20 different random seeds for a statistical replication:

```matlab
s10  = run_repeated_study('10',20);
s25  = run_repeated_study('25',20);
s200 = run_repeated_study('200',20);
s72  = run_repeated_study('72',20);
```

The stochastic optimizer is seed-dependent. Reproduction requires using the exact implementation and matching its seed, MATLAB environment, and benchmark data. A quick functionality check is `run_benchmark('25',struct('maxIter',2,'seed',1))`; this is **not** a convergence validation.

From Python, check the archived results independently (NumPy required):

```bash
python tests/check_release_integrity.py
python tests/test_best_feasible_python.py
```

The integrity check verifies the archived author-upload SHA256, numeric MATLAB source SHA256s, and presence of all 80 archived `.mat` files. The FEM test reconstructs displacements, stresses, and weights from the stored geometry and areas. Neither test runs the MATLAB TFWO optimizer or demonstrates global optimality.

## Benchmark definitions

| Truss | Groups | Areas | Load cases | Stress/force analysis units | Best feasible (lb) |
|---|---:|---|---:|---|---:|
| 10-bar | 10 | Continuous | 1 | psi, lb, in | 5061.284411 |
| 25-bar | 8 | Continuous | 2 | psi, lb, in | 545.365839 |
| 200-bar | 29 | Discrete | 3 | ksi, kip, in | 28316.008693 |
| 72-bar | 16 | Discrete | 2 | psi, lb, in | 392.584089 |

All structural weights use mass-density-equivalent *weight density* in lb/in³ and are reported in pounds. For 25-bar, tension and compression limits are handled separately by member group. The 200-bar definition has no displacement limit, so its displacements are diagnostic only. For 200-bar, the **author confirmed Node 39 = (600, 1080) in** for the reported analysis; an independent primary benchmark coordinate table has not been verified. See the benchmark input manifests under [`docs/`](docs/).

## Output and statistical interpretation

MATLAB writes individual run output to `results/generated/` (ignored by Git). The history columns are `[iteration, best penalized fitness, best feasible structural weight, cumulative candidate structural evaluations]`. If no feasible candidate is found, the best feasible weight remains `Inf`; **never** substitute minimum penalized fitness as an optimized structural weight.

The [`results/reference_results/`](results/reference_results/README.md) folder contains full-precision areas, the best and mean/standard-deviation statistics from 20 runs, load-case feasibility checks, convergence figures, and the archived user-supplied 80 MATLAB run outputs. Their hashes are documented in `reference_manifest.json`.

The new code maps discrete trial areas onto the allowable section list **before** stiffness, weight, stress, displacement, and penalty evaluation. Fitness is `W*(1+C)^2`, where `C` sums nonnegative normalized load-case constraint violations after category maxima. Actual structural weight is archived separately from fitness.

## Limits and publication

- **Algorithm lineage:** The whirlpool controller was reconstructed from legacy code and includes documented implementation choices, including nonnegative square-root arguments and element-wise updates. It should not be presented as an unchanged copy of the 2020 TFWO implementation.
- **Scientific interpretation:** The four best designs pass the adopted load-case constraints under independent FE analysis. This does not establish global minima or guarantee that every comparator used identical problem definitions and evaluation budgets.
- **Licensing:** `LICENSE_PENDING.md` is **not** a software license. Obtain agreement from all code rights holders and select an approved license before a public open-source release.
- **Publication identifier:** After the repository is published, insert the actual GitHub release/commit identifier into the final manuscript's Code Availability statement. Do not use a placeholder URL.

For operator-level differences between the authors' ICCM 2021 truss variant, the repaired legacy MATLAB source, and a later exposition of TFWO, consult [`docs/ALGORITHM_FIDELITY_AUDIT.md`](docs/ALGORITHM_FIDELITY_AUDIT.md). The documented differences have **not** been applied as new optimizer changes; the archived numerical results remain tied to the recorded source and random seeds.

See [`docs/PREPUBLICATION_CHECKLIST.md`](docs/PREPUBLICATION_CHECKLIST.md), [`docs/MANUSCRIPT_CODE_CONSISTENCY.md`](docs/MANUSCRIPT_CODE_CONSISTENCY.md), and [`CHANGELOG.md`](CHANGELOG.md).
