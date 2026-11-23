# TFWO operator comparison

The MATLAB code in this repository is based on the truss-oriented TFWO formulation used in the authors' earlier work. It was revised while preparing the numerical examples for the present manuscript. This note records the differences that matter when interpreting the results.

The comparison draws on the earlier MATLAB files supplied by the authors, the ICCM 2021 truss paper, and the revised code in `src/tfwo_optimize.m`. It also considers a later description of the original TFWO method. That later description is not a substitute for a direct comparison with the complete 2020 source code.

## Main observations

| Part of the method | Current implementation | Interpretation |
|---|---|---|
| Population | A fixed number of whirlpool centers, each associated with several particles | Retains the main population structure of the earlier truss code |
| Leader selection | Uses a fitness-weighted score involving the absolute difference between coordinate sums | Corrects indexing and ensures a nonnegative square-root argument; may change which leader is selected |
| Particle movement | Combines cosine and sine terms with randomized differences to alternative whirlpool centers | Follows the authors' truss-oriented movement rule, including the multiplier `1+abs(cos(delta)*sin(delta))` |
| Centrifugal condition | Tests a random value against a quantity based on the squared cosine and sine factors | Matches the intended condition in the earlier truss code |
| Reinitialization | Redraws one design variable uniformly within its bounds | Follows the truss-oriented implementation described at ICCM 2021 |
| Whirlpool movement | Uses `abs(cos(delta)+sin(delta))` times a component-wise randomized difference | Keeps the scalar absolute value separate from the signed vector difference |
| Discrete areas | Maps each proposed area to an allowed section before analysis | Unlike post-processing-only rounding, this changes which designs the solver evaluates |
| Structural feasibility | Checks all specified load cases and keeps the lightest feasible design separately | Corrects the numerical evaluation of the benchmark problems |

The current separation score is

```matlab
abs(fitness(o))*sqrt(abs(sum(pos(o,:))-sum(pos(j,:))))
```

It is not a Euclidean distance. Moving the absolute value to cover the full scalar difference removes the possibility of a negative radicand. It is also a substantive change from the expression in parts of the legacy code.

The truss-oriented angular movement rule is consistent with the authors' 2021 conference formulation. Some later publications describe TFWO with a different movement multiplier or relocation rule. Consequently, the current code should not be presented as a line-by-line copy of every operator in the original 2020 algorithm.

## Implications for the paper

The clearest description is **a revised implementation of the truss-oriented TFWO method**. Its numerical contribution lies in the corrected benchmark definitions, consistent handling of discrete areas and multiple load cases, and independently checked feasible results. The evidence does not support a claim that a new metaheuristic search operator was invented.

All reported benchmark results correspond to the MATLAB source retained in this repository. Changing an update equation would require new runs and a fresh comparison with the stored tables and figures.

Suggested text for Sections 4–5:

> The TFWO procedure follows the truss-oriented formulation reported by Khaing et al. [48]. The present implementation corrects the indexing of whirlpool interactions and ensures that the separation score remains real-valued. Discrete cross-sectional areas are selected from the prescribed catalogue before structural analysis. Stress and displacement constraints are evaluated for every specified load case. These revisions may affect the search trajectory, and the reported results therefore refer to the revised TFWO implementation.

## Sources

- [Ghasemi et al. (2020), original TFWO article](https://doi.org/10.1016/j.engappai.2020.103666)
- [Khaing et al. (2021), truss sizing at ICCM](https://sci-en-tech.com/ICCM2021/PDFs/4630-14964-1-PB.pdf)
- [Later discussion of TFWO operators (2023)](https://www.nature.com/articles/s41598-023-41749-3)

The four selected designs passed the independent finite element check under the recorded problem definitions. This verifies the structural responses, not the global optimality of the search or mathematical identity with the original TFWO software.
