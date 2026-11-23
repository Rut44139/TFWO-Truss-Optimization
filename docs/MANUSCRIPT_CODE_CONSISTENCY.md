# Manuscript–MATLAB–Results consistency check (23 November 2026)

Scope: only 10-, 25-, 200-, and 72-bar truss sizing benchmarks. The author-approved layout used for the latest numerical tables is `TFWO_Computation_Tables_Formatted.docx`. It contains 31 numbered native Microsoft Word equations and retains the MDPI styling. The code and the author-supplied 20-seed numerical result archive accompany this repository.

## Exact equation/implementation correspondence

| Manuscript | Revised MATLAB implementation | Status |
|---|---|---|
| Eq. (1), structural weight | `src/truss_evaluate.m`, `r.weight=model.weightPerGroup'*areas` | Matches |
| Eq. (2), signed allowable stress and absolute displacements | `src/truss_evaluate.m`, separate tensile/compressive and displacement checks for each load case | Matches the stated constraints |
| Eq. (3), `W_p=W(1+C)^epsilon`, `epsilon=2` | `src/truss_evaluate.m`, `fitness=weight*(1+violation)^2` | Matches |
| Eqs. (4)–(7), nonnegative positive-part violations | `src/truss_evaluate.m`, `violation=sum(max(g,0))` after each per-case category maximum | Matches, provided `m` is interpreted as grouped category/case terms |
| Eqs. (11)–(20), 2D truss strain energy/stiffness | `src/truss_prepare_model.m`; matrix construction | Corrected in manuscript; 2-by-4 local/global transform and 4-by-4 global stiffness |
| Eq. (26), whirlpool separation score | `src/tfwo_optimize.m`, `abs(fitness(o))*sqrt(abs(sum(pos(o,:))-sum(pos(j,:))))` | Matches *reconstructed* optimizer, not necessarily the original 2020 TFWO operator |
| Eq. (27), angular vector perturbation | `src/tfwo_optimize.m`, `movement=(C*d-S*d2)*(1+abs(C*S))` | Matches reconstructed optimizer |
| Eq. (29), random reinitialization threshold | `src/tfwo_optimize.m`, `FE=(abs(C^2*S^2))^2; if rand<FE` | Matches |
| Eqs. (30)–(31), leader exchange | `src/tfwo_optimize.m`, `factor=abs(cos(phase(w))+sin(phase(w)))` with a component-wise leader difference | Matches reconstructed optimizer; Eq. (31) corrected to keep the vector difference **outside** the absolute value |
| Section 5, discrete projection | `src/truss_project.m` used in every `truss_evaluate` | Matches |

**Important:** These correspondences verify the revised *description of the implementation*, not mathematical identity with the original TFWO algorithm proposed by Ghasemi et al. The MATLAB controller was reconstructed to address errors in the uploaded legacy code. Any scientific assertion about the method's algorithmic novelty or fidelity to the 2020 implementation requires an additional method-level audit.

## Numerical results independently reproduced

Execute `python tests/test_best_feasible_python.py` from the repository root. This computes stresses, displacements and weights from the stored geometry and best-feasible area vectors using an independent NumPy finite-element assembly. Expected values (lb):

- 10-bar, seed 9: 5,061.284411 (1 load case)
- 25-bar, seed 10: 545.365839 (2 load cases)
- 200-bar, seed 12: 28,316.008693 (3 load cases)
- 72-bar, seed 2: 392.584089 (2 load cases)

All 4 chosen designs pass the adopted constraints, subject to the code's numerical tolerance. This verification does not establish a global minimum or equal comparability to every external literature method.

## Remaining author-side publication gates

1. **200-bar geometry:** The author confirmed Node 39 = (600, 1080) in for the 200-bar model reported in the manuscript. The original supplied input printed `x_39=60 in`; the independent verification uses 600 in. A primary published node-coordinate table has not been independently checked, so comparisons must identify the adopted model definition.
2. **Modified TFWO operator:** The revised controller contains code-level changes in the whirlpool update. Confirm that these are explained accurately and are appropriate for the intended scientific study. Re-running the *original* TFWO without these changes will not be expected to reproduce the best results.
3. **Public GitHub release:** MIT License is now included. Confirm rights to any inherited or third-party material before public release, then cite a fixed tagged release in the manuscript.
4. **External comparisons:** The manuscript comparisons are descriptive. Differences in run budgets, evaluation counting, material catalogs and boundary conditions require source-by-source reconciliation before claiming method superiority.
