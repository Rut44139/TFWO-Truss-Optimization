# TFWO algorithm-fidelity audit (private pre-release)

**Audit date:** 24 November 2026  
**Repository:** `Rut44139/TFWO-Truss-Optimization` (private)  
**Frozen numerical source/results commit:** `fe72b8d3ec265c708a9c54d84d51f429fd8a6697`

## Evidence and scope

This review compared (a) the original MATLAB files supplied by the authors in `TFWO.zip`, particularly `TFWO/Effectsofwhirlpools.m`, `TFWO/Pseudocode6.m`, `TFWO/Initialize.m`, and `TFWO/72 Bars/TFWO.m`; (b) the revised `src/tfwo_optimize.m`, `src/truss_evaluate.m`, benchmark definitions, and archived outputs; (c) the authors' [ICCM 2021 truss paper](https://sci-en-tech.com/ICCM2021/PDFs/4630-14964-1-PB.pdf), especially Eqs. (3)–(8); and (d) a later [2023 publication explicitly describing the original TFWO operators](https://www.nature.com/articles/s41598-023-41749-3), especially its Eqs. (33)–(40). The last publication is **secondary evidence**, not a line-by-line verification of the canonical 2020 source or official MATLAB package. The original TFWO article is [Ghasemi et al. (2020)](https://doi.org/10.1016/j.engappai.2020.103666). The [MathWorks File Exchange package](https://www.mathworks.com/matlabcentral/fileexchange/75868-turbulent-flow-of-water-based-optimization-tfwo) is identified but its code was not downloaded or compared.

## Operator-level findings

| Operator / issue | Author-supplied legacy truss code and ICCM 2021 | Revised repository | Fidelity and scientific consequence |
|---|---|---|---|
| Population groups | Best initial members become whirlpool centers; remaining objects are randomized across groups | Retains three leaders and grouped objects in a flat population array | Same broad grouping concept; implementation data structures and random-number consumption differ |
| Alternate leader scoring (manuscript Eq. 26) | Legacy expression uses `abs(fitness_t)*sqrt(abs(sum(Wh_t))-sum(X_i))`, which can yield a negative radicand. The legacy loop also contains `for t=1:AA` with `AA` a vector | `abs(fitness_t)*sqrt(abs(sum(Wh_t)-sum(X_i)))`; correctly iterates over alternate leader indices | **Material mathematical and indexing repair.** The absolute value moves from the leader-coordinate sum to the complete scalar difference. The revised trajectory need not agree with the legacy code |
| Object angular movement (manuscript Eq. 27) | Legacy code and ICCM 2021 Eq. (3) multiply the cosine/sine displacement mixture by `1+abs(cos(delta)*sin(delta))` (sign convention inside absolute value is immaterial) | `(C*d-S*d2)*(1+abs(C*S))` | **Matches the truss-specific implementation used by these authors**. The 2023 exposition of original TFWO instead prints `1+abs(cos(delta)-sin(delta))`; do not assert operator-level identity with the canonical Ghasemi 2020 code without verifying its primary implementation |
| Centrifugal activation (Eq. 29) | Legacy and ICCM 2021 use `(cos(delta)^2*sin(delta)^2)^2` and activation when `rand<FE` | `FE=(abs(C^2*S^2))^2`, then `rand<FE` | Equivalent for real-valued angles; extraneous absolute value is harmless |
| Centrifugal relocation (Section 5 Step 9) | ICCM 2021 Eq. (6) and legacy code draw a selected coordinate uniformly from the bounds | Uniformly redraws a selected coordinate and immediately re-evaluates it | Consistent with the **authors' 2021 truss variant**. The 2023 exposition gives a different deterministic reflection formula for the original TFWO; versions must not be conflated |
| Whirlpool interactions (Eqs. 30–31) | Legacy update uses absolute value of `cos(delta)+sin(delta)` times a random component-wise leader difference, though its indexing and selection logic are fragile | Uses `abs(cos(delta)+sin(delta))*rand(1,D).*(Wh_f-Wh_j)` and checks fitness | The main vector operation follows the truss variant, but revised selection/indexing and fitness handling can change trajectories |
| Group leader replacement | Legacy `Pseudocode6.m` exchanges a better object and a whirlpool center | Exchanges their stored position and fitness | Same intended selection concept |
| Discrete cross sections | Legacy 72-bar script rounds the *reported* best position after optimization, while objective functions may have used other areas | Projects each trial area to the allowed list **before** weight and all response evaluations | **Material constraint-handling change**. This is preferable for valid discrete comparisons but not equivalent to post-hoc rounding |
| Constraint evaluation / archival | Incomplete legacy 25-bar case; multiple-case and feasibility logic inconsistent | Applies all defined load cases and archives best feasible structural weight separately from penalized fitness | **Material numerical-problem correction.** New results are not directly comparable with infeasible 2021 25-bar value (482.0268 lb) |
| Reproducibility | Legacy random draws and variable references were not reliably reproducible across all four benchmarks | Explicit seeds, recorded area vectors, load-case reports, and run histories | Improves auditability; does not establish unchanged optimizer identity |

## Conclusion for the manuscript

The current code should be described as a **revised, truss-oriented TFWO implementation**, not as the unmodified canonical 2020 implementation. Its object-movement multiplier and centrifugal random relocation are supported by the authors' ICCM 2021 truss formulation, while some other literature describes different formulas under the TFWO name. The revised code further changes candidate generation, selection/indexing reliability, constraint evaluation, and the timing of discrete area projection. These affect optimization trajectories and may affect final designs.

**Do not silently change any movement equation now:** all reported numerical values were produced with the frozen implementation. Changing an operator would require rerunning all 80 optimizations and re-verifying the manuscript tables and figures.

### Recommended concise disclosure in Section 4–5

> The TFWO search procedure follows the truss-oriented formulation described by Khaing et al. [48]. The present implementation corrects the indexing of whirlpool interactions and safeguards the evaluation of the separation score. It also projects discrete cross-sectional areas before structural analysis and evaluates the stress and displacement constraints under every prescribed load case. These implementation changes may influence the search trajectory. Accordingly, the reported results refer to the revised TFWO implementation rather than an unchanged reproduction of the original algorithm.

The passage is **proposed wording** and has **not** been inserted into the Word manuscript. Check against the final equation and reference numbering before insertion.

## Validation performed without modifying MATLAB numerical source

- `python tests/check_release_integrity.py`: PASS for all 16 MATLAB numerical-source SHA256 records, all 80 archived `.mat` files, and expected reference artifacts.
- `python tests/test_best_feasible_python.py`: PASS for the four best feasible designs (10-bar: 5061.284411 lb; 25-bar: 545.365839 lb; 200-bar: 28316.008693 lb; 72-bar: 392.584089 lb).
- This check did not re-execute the MATLAB stochastic optimizer and is not a proof of global optimality or equivalence to Ghasemi et al. (2020).

## Publication gates

1. Keep the GitHub repository private until all code rights holders approve the license and permission to distribute the authors' earlier software.
2. The author has confirmed the 200-bar Node 39 coordinates as (600, 1080) in; maintain this definition consistently.
3. Use the fixed commit listed above for reproducibility. Create a release only after authors approve its content and licensing.
4. Make sure the manuscript, Response to Editor, and future Code Availability statement explicitly characterize the **revised** code and do not overstate optimality or algorithm identity.
5. If canonical 2020 operator identity is required, obtain the original authors' TFWO source and run a separate operator-level comparison. The available evidence does not establish exact identity.
