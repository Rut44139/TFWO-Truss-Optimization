# Algorithm lineage and method-level limitations

The TFWO method was proposed by Ghasemi et al. (2020), *Engineering Applications of Artificial Intelligence* 92, 103666. This repository contains a **reconstructed implementation** of a pre-existing structural optimization program, not a byte-for-byte copy of the original 2020 algorithm and not an independent novel metaheuristic proposal.

The uploaded source included an incorrect 25-bar cost function and a constraint file pointing to the unavailable 160-bar model. It also had indexing problems in the whirlpool update. These were corrected while building a reproducible implementation for the four benchmark models retained in the manuscript.

## Operations implemented by the current MATLAB code

- `src/tfwo_optimize.m` scores alternate whirlpool leaders using `abs(fitness(o))*sqrt(abs(sum(pos(o,:))-sum(pos(j,:))))`. The inner absolute value avoids a negative square-root argument; the outer absolute value makes the fitness weighting nonnegative. **This is a scalar difference of coordinate sums, not Euclidean distance.**
- Object movement combines cosine/sine angular terms and component-wise randomized leader differences. A single-coordinate reinitialization is triggered by a randomized threshold based on the centrifugal-force scalar.
- Leader movement uses `abs(cos(angle)+sin(angle))` as a scalar multiplying a component-wise randomized leader-difference vector, matching manuscript Eq. (31) after correction.
- Actual feasible weight and penalized fitness are tracked separately, and trial discrete areas are projected before analysis. These changes affect evaluated candidate designs and potentially the optimization path.

These choices reflect the **verified revised code**. Their mathematical plausibility and code–equation consistency do **not** prove they are identical to all operators of the original published TFWO. Authors should check the reconstructed implementation against the canonical 2020 method and decide how to characterize any differences in the submitted article. Do not call these operations novel without new mathematical and comparative evidence.

Source: Ghasemi, M. et al. (2020), “A novel and effective optimization algorithm for global optimization and its engineering applications: Turbulent Flow of Water-based Optimization (TFWO),” *Engineering Applications of Artificial Intelligence*, 92, 103666. DOI and bibliographic details should be independently checked before publication.
