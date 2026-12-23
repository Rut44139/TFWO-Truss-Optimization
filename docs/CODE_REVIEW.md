# Verification of the accepted truss designs

The [full-precision areas](../results/manuscript_reported_areas.csv) correspond to the selected runs in the accepted article. Each row belongs to one of four complete designs. Feasibility was checked for the complete structure under every load case.

| Model | Selected seed | Groups | Weight (lb) | Load cases passed |
|---|---:|---:|---:|---:|
| 10-bar | 9 | 10 | 5061.284411 | 1 of 1 |
| 25-bar | 10 | 8 | 545.365839 | 2 of 2 |
| 200-bar | 12 | 29 | 28316.008693 | 3 of 3 |
| 72-bar | 2 | 16 | 392.584089 | 2 of 2 |

The [CSV](../results/independent_check_verified_manuscript.csv) and [JSON](../results/independent_check_verified_manuscript.json) files report each load case. Stress units are psi for the 10-, 25- and 72-bar trusses and ksi for the 200-bar truss. The maximum permitted normalized violation is 1e-8. The displacement ratio of zero for the 200-bar model indicates that no displacement limit applies. The displacement itself is reported in inches.

## Differences from the early draft

An earlier set of example vectors failed the checks under the adopted models. These inputs and their diagnostic reports remain in the parent commit recorded in the [verification record](VERIFICATION.md). The accepted designs come directly from the best feasible runs of the MATLAB archive.

| Model | Adopted formulation |
|---|---|
| 10-bar | Downward loads of 100 kips at nodes 2 and 4. The displacement check uses all digits before rounding to the precision of Table 7. |
| 25-bar | Two load cases from Table 2. Compression limits depend on the member group. The allowable tensile stress is 40 ksi. |
| 200-bar | Three load cases. Node 39 is at (600, 1080) in as recorded in Table A4. |
| 72-bar | Two load cases and 64 available areas. Group 5 uses 1.457 in². The MATLAB rejection test supplies an off-catalogue value separately. |

## Implementation

The controller corrects the indexing of alternate whirlpools. The objective uses the quadratic penalty specified in Equation (3). Each discrete candidate is projected before evaluation. The archive keeps the lightest feasible design separately from the lowest penalized fitness. See the [method notes](ALGORITHM_LINEAGE.md) for the implementation history.

## Reference definitions consulted

- Original uploaded source `TFWO.zip` and uploaded manuscript `computation-4746287(1).docx`.
- Two-case 25-bar loads and groupwise stress limits:
  https://www.sciencedirect.com/org/science/article/pii/S1526149222000315
  https://doi.org/10.1155/2019/2482543
- Two-case 72-bar loads:
  https://www.techscience.com/CMES/v134n1/49440/html
