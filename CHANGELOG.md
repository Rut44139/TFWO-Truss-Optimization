# Changelog

## 23 December 2026 · Accepted article

- Replaced earlier draft examples with the four independently verified designs in the accepted article. The earlier design vectors failed one or more checks and remain in the Git history for traceability.
- Synchronized all 63 area values in the MATLAB reference vectors, Python input files and result tables. The continuous design files now preserve the original MATLAB precision.
- Regenerated the CSV and JSON case reports from the accepted designs. The off-catalogue test now uses a separate synthetic input.
- Checked all 80 final designs and reproduced Table 8 and the four convergence plots from the archived results.
- Preserved the optimizer, FE calculations and original run archive. The repository is public under the MIT License.


## Research implementation and benchmark revision

The MATLAB program was organized around the four examples used in the manuscript. The earlier code was reviewed and the finite element, constraint, and optimization steps were separated into reusable functions.

- Added the prescribed load cases for the 25-bar, 200-bar, and 72-bar trusses.
- Corrected the 25-bar model data and its load-case-dependent stress checks.
- Adopted Node 39 = (600, 1080) in for the reported 200-bar model.
- Removed an inadmissible discrete area from the 72-bar search.
- Projected discrete areas before structural evaluation.
- Corrected whirlpool indexing and recorded both penalized fitness and feasible weight.

## Numerical results and verification

The author supplied 20 MATLAB runs for each benchmark. Their outputs were preserved in the reference archive.

- Added full-precision areas, load-case response tables, convergence histories, and run statistics.
- Independently checked the best feasible design of each truss with a Python finite element implementation.
- Added scripts for model checks and integrity verification.
- Documented the distinctions between the revised truss-oriented TFWO implementation and the original method.

## Repository documentation and licensing

- Reworked the README and accompanying notes for use by other researchers.
- Added the MIT License and updated the citation metadata.
- Prepared the code and data for public distribution.

The numerical MATLAB source and archived optimization results were not modified during the documentation and licensing update.
