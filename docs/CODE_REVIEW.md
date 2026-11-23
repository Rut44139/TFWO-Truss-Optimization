# Editor-comment code review and open items

Scope: **only** the manuscript's 10-, 25-, 200- and 72-bar examples.
The missing 160-bar case was excluded, not repaired or uploaded to this repository.

## Source audit (original `TFWO.zip`)

| Benchmark | Original issue | Correction in this package | Remaining author check |
|---|---|---|---|
| 10-bar | Source load is 100,000 lb per loaded node, unlike manuscript's `F=10 kips`; source optimizer 50 iterations, manuscript 150 | 100 kips in negative Y at nodes 2 and 4; 150 iterations default | Verify arrow directions and rerun to establish 20-run statistics |
| 25-bar | `Cost.m` duplicates 10-bar code; constraint routine refers to missing `data160bars`, `A`, `E`, and `k` | Rebuilt the exact 25-bar Appendix geometry (node 1 corrected), grouped 8 variables, standard 2 load cases | Confirm the benchmark stress limits and the published methodology; no original executable 25-bar implementation is present |
| 200-bar | Source checks one simultaneous case despite three cases in the manuscript; `X39=60` is inconsistent with the 120-in grid; default 100 vs manuscript 180 iterations | All three load cases; `X39=600` candidate correction; 180 iteration default | **Important:** author must confirm X39=600 instead of 60; verify load-node list (manuscript and source differ) |
| 72-bar | Second load case commented out; `1.13 in^2` illegally inserted in allowed cross-sections; source rounds design *after* fitness evaluation; optimizer 51 objects vs 33 in manuscript | Two load cases and 64 allowed areas copied from Table 5; rounded *before* FE; default 33 objects | Re-optimize and compare discrete candidates, not merely change group 5 |

## Numerical cross-check of manuscript-reported areas

Evaluated using a **separate NumPy 2D/3D linear-truss implementation**,
not by running TFWO in MATLAB. The test uses the benchmark definitions in this
repo, so the result depends on the stated interpretations, including X39=600
for 200-bar and both load cases for 25- and 72-bar.

| Example | Independent structural weight (lb) | Manuscript weight (lb) | Constraint status |
|---|---:|---:|---|
| 10-bar | 5,060.8865 | 5,060.89 | Displacement exceeds 2.0 in by about 0.000004 in, consistent with rounding of tabulated areas; high precision requires original design variables |
| 25-bar | 524.3609 | 524.35 | **Infeasible** under the missing benchmark load case: max displacement = 0.433237 in (>0.35); max groupwise compressive stress utilization approximately 1.416 |
| 200-bar | 25,993.8192 | 27,129.849 | **Inconsistent weight and infeasible**: combined load-case max stress approximately 17.1414 ksi (>10 ksi). X39=60 instead yields about 26,244.76 lb, still differing from the manuscript |
| 72-bar | 373.5428 | 377.886 | **Infeasible and illegal discrete area**: 1.130 in^2 absent from Table 5. LC2 max absolute stress approximately 31.5677 ksi (>25 ksi); max displacement ~0.281692 in (>0.25) |

The full per-load-case results are in `results/independent_check_unverified_manuscript.csv` and `.json`.
The values above are **not new optimal solutions**. Do not substitute these
independent weight calculations directly into the manuscript's optimization
tables. Re-optimize, verify and document all constraints first.

## Algorithm and numerical changes

1. The legacy `Effectsofwhirlpools.m` contains a `for t=1:AA` loop where
   `AA` is an array of other whirlpool indices. This is not a valid scalar
   iteration bound. The revised controller iterates over the correct indices.
2. The original objective uses a quadratic static penalty:
   `W*(1+sum(max(0,g)))^2`, while manuscript Eq. (3) and the declared
   penalty exponent epsilon=1 are not clearly consistent. The revised code
   preserves the **coded quadratic** penalty; the paper must be corrected to
   match it or the fitness must be changed and rerun.
3. The original discrete cases round the best area vector only *after*
   obtaining fitness. This can produce an output area vector with a weight
   and constraints different from the evaluated vector. The revised code
   explicitly projects **at each evaluation**.
4. A separate archive keeps only **verified feasible** designs. `bestFitness`
   may represent an infeasible design. Mean and best feasible weights must
   not be computed from penalized fitness.
5. `run_repeated_study` uses independent RNG seeds, stores every evaluation
   count, and excludes runs without a feasible design from feasible-weight
   summaries (while clearly reporting the denominator).
6. The 25-bar benchmark's unequal compression stress limits were taken
   from the cited standard benchmark studies, not the manuscript's statement
   that the symmetric ±40 ksi limit applies to all members.

## Scientific validity / manuscript to-do

- Update Table 2 for both 25-bar load cases and add compression allowable
  stress limits by member group; correct Node 1 of its Appendix.
- Update 72-bar Section 6.4: both load cases and discrete section handling.
- Correct Node 39 and 200-bar load node list only **after source verification**.
- Rerun every benchmark with correct problem specification; store *all*
  optimal group areas and per-load-case max stresses/displacements.
- Reconcile manuscript objective Eq. (3), fitness evaluation and step 7.
- Reconcile the 33/51 object count for 72-bar, and actual optimization
  iterations / structural evaluations for all examples.
- Recompute best, mean and standard deviation using identical seeds and
  conditions. A fair method comparison requires matching load cases,
  constraints and a consistent method of counting function evaluations.
- Remove references to 160-bar throughout the paper, update captions and
  figures, and write a response letter with the corrected statistics.
- Claim only the novelty that is substantiated by real methodological
  differences and reproducible numerical comparisons.

## Reference definitions consulted

- Original uploaded source `TFWO.zip` and uploaded manuscript `computation-4746287(1).docx`.
- Two-case 25-bar loads and groupwise stress limits:
  https://www.sciencedirect.com/org/science/article/pii/S1526149222000315
  https://doi.org/10.1155/2019/2482543
- Two-case 72-bar loads:
  https://www.techscience.com/CMES/v134n1/49440/html

**Outstanding gate:** MATLAB/Octave was not installed in the execution
environment used to prepare this package. All MATLAB `.m` files are unexecuted
revision candidates. The separate Python analysis does not validate the
search algorithm or establish its convergence.
