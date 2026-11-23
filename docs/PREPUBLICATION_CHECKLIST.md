# Checklist before public release

This repository is private while the paper is being revised. The following checks distinguish work already completed from tasks that need to be finished before public release.

## Numerical material

- [x] Include only the four benchmarks used in the manuscript.
- [x] Archive 20 independent runs for each benchmark.
- [x] Verify the selected best designs with an independent finite element implementation.
- [x] Record the adopted coordinates of Node 39 in the 200-bar model as (600, 1080) in.
- [x] Preserve the MATLAB numerical source used for the archived results.
- [ ] Run the full MATLAB test suite once more in the environment used for the final release and retain the log and version information.
- [ ] Review benchmark definitions before making strict performance comparisons with results from other papers.

## Manuscript

- [x] Distinguish structural weight from penalized fitness.
- [x] Report feasibility for each prescribed load case.
- [x] Include the statistics from 20 independent runs.
- [ ] Check the final Word equations, tables, and references on the author's machine.
- [ ] Describe the implementation as revised TFWO and discuss the changes that may affect the search.
- [ ] Add the final repository release and article citation details when available.

## Repository

- [x] Organize the source, tests, benchmark definitions, and reference results.
- [x] Add the MIT License.
- [x] Keep the repository private during the final checks.
- [ ] Confirm that all contributed and inherited material may be distributed under the selected license.
- [ ] Create a versioned GitHub release after the review.
- [ ] Update the citation metadata with the published article DOI once available.

The independent finite element checks support the reported feasibility of the selected designs. They do not establish a global optimum or replace a full rerun of the MATLAB optimizer.
