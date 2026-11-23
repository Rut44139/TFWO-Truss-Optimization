# About the TFWO implementation

This project grew out of the authors' work on applying turbulent flow of water-based optimization (TFWO) to the sizing of truss structures. TFWO was originally introduced by Ghasemi et al. (2020). The truss-oriented formulation was subsequently described by Khaing et al. (2021).

The current MATLAB program retains the main idea of organizing candidate designs around whirlpool centers. Candidate positions change through randomized movements influenced by other whirlpools. A centrifugal-force condition can also trigger the reinitialization of one design variable.

Some parts of the earlier truss program required correction before the four examples in the manuscript could be evaluated consistently. The present implementation therefore differs from the original software in several ways.

## What changed

**Whirlpool interactions.** The indexing and selection of alternative whirlpool centers were corrected. The separation score is evaluated as

```matlab
abs(fitness(o))*sqrt(abs(sum(pos(o,:))-sum(pos(j,:))))
```

The inner absolute value applies to the full difference between the coordinate sums. This prevents a negative argument inside the square root. The expression is a scalar score based on coordinate sums, not a Euclidean distance.

**Particle and leader movement.** The truss-oriented angular movement rule is retained. The leader update uses a nonnegative trigonometric factor and a component-wise randomized difference between leader positions. The detailed expressions are given in the manuscript and in `src/tfwo_optimize.m`.

**Discrete areas.** A trial design is mapped to the closest available cross-sectional area before it is evaluated. The reported design and the areas used in finite element analysis are therefore identical.

**Structural constraints.** Each prescribed load case is analyzed. Tensile and compressive stresses are checked separately, and nodal displacement limits are included when required by the benchmark. The best feasible weight is recorded independently of penalized fitness.

These revisions make the numerical procedure more consistent, but they can also change the optimization trajectory. The MATLAB results in this repository correspond to the revised code. They should not be interpreted as results from an unchanged copy of the 2020 TFWO implementation.

## Reproducing the results

The repository includes the stored outputs from 20 independent MATLAB runs for each of the four trusses. Full-precision area vectors from the selected runs have been analyzed again with an independent Python finite element program.

That comparison checks the reported structural responses. It does not prove that the search has found a global optimum or that every operator is identical to the original TFWO method.

For readers interested in the differences between the available formulations, [the operator comparison](ALGORITHM_FIDELITY_AUDIT.md) provides a more detailed discussion.

## References

- Ghasemi, M., et al. (2020). *A novel and effective optimization algorithm for global optimization and its engineering applications: Turbulent Flow of Water-based Optimization (TFWO).* Engineering Applications of Artificial Intelligence, 92, 103666.
- Khaing, S. T., Huynh, V. T., and Tangaramvong, S. (2021). *A turbulent flow of water-based optimization for the optimal sizing design of steel trusses.* Proceedings of ICCM2021, 352–357.
