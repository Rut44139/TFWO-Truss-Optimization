# Changes in this pre-release revision (v0.1.0)

- Removed all 160-bar and non-manuscript example folders from the publication package.
- Separated the four benchmark data models from the FE solver and optimization engine.
- Implemented all load cases for 25-bar, 200-bar, and 72-bar trusses.
- Rebuilt the missing/incorrect 25-bar objective from the manuscript Appendix.
- Corrected 25-bar Node 1 and provisionally corrected 200-bar Node 39.
- Used member-group-specific compression limits for the standard 25-bar case.
- Removed the invalid 1.130 in^2 72-bar entry from the discrete cross-section set.
- Replaced output-only rounding with nearest-allowed-area projection during every objective evaluation.
- Reconstructed TFWO leader/object update rules to avoid legacy indexing errors.
- Added explicit per-load-case displacement and stress feasibility reports.
- Added seed-controlled repeated runs and MATLAB model/analytic FE tests.
- Added independent Python model cross-check and recorded the unresolved weight/constraint discrepancies.

This is a working correction package requiring MATLAB execution, parameter
review, and fresh statistically sound benchmark runs before journal resubmission.

## Numerical verification release candidate (2026-11-23)
- Ingested the author-supplied 20-seed outputs for each of four manuscript examples, preserving all original run files in an archive.
- Independently re-solved the best feasible designs with NumPy FE and compared stresses, displacements, and weight against MAT reports.
- Generated best-run/20-run-median convergence plots and per-case feasibility statistics.
- Revised the manuscript comparison columns and added benchmark feasibility and statistical tables.
- Retained benchmark 200 X39 = 600 in as a **pending author confirmation**, not a validated source correction.

## Pre-release documentation and integrity update (2026-11-23)
- Recorded author confirmation of 200-bar Node 39 as (600, 1080) in, without treating it as independent evidence of a universal benchmark definition.
- Updated README to reflect the supplied 80-run MATLAB archive and completed independent NumPy FE checks; removed superseded pre-results caveats.
- Added an automated integrity check and algorithm-lineage notes. Numeric MATLAB source and best-design reference results are unchanged from pre-release v3.
