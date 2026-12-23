# Consistency of the accepted article and the implementation

The checks cover the four truss models in *Turbulent Flow of Water-Based Algorithm in Structural Truss Optimization*. The [verification record](VERIFICATION.md) lists the files and commands.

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
| Section 5, discrete projection | `src/truss_project.m` applied to each optimization candidate before FE evaluation | Matches |

**Important:** These correspondences verify the revised *description of the implementation*, not mathematical identity with the original TFWO algorithm proposed by Ghasemi et al. The [operator comparison](ALGORITHM_FIDELITY_AUDIT.md) describes the changes to the earlier implementation.

## Numerical results independently reproduced

Execute `python tests/test_best_feasible_python.py` from the repository root. This computes stresses, displacements and weights from the stored geometry and best-feasible area vectors using an independent NumPy finite-element assembly. Expected values (lb):

- 10-bar, seed 9: 5,061.284411 (1 load case)
- 25-bar, seed 10: 545.365839 (2 load cases)
- 200-bar, seed 12: 28,316.008693 (3 load cases)
- 72-bar, seed 2: 392.584089 (2 load cases)

All 4 chosen designs pass the adopted constraints, subject to the code's numerical tolerance. This verification does not establish a global minimum or equal comparability to every external literature method.

## Scope of the verification

Table A4 places node 39 at (600, 1080) in. Both implementations use these coordinates. The verification checks the adopted benchmark. External benchmark variants can differ in their coordinates, loading and constraints.

Section 4 describes the truss implementation and its changes to the whirlpool update. Comparisons with other methods are descriptive because execution budgets and evaluation conventions can differ.
