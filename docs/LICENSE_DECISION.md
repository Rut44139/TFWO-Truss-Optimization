# License decision (author approval required)

**Status:** PENDING. The repository remains PRIVATE. No open-source license or public release has been authorized.

## Required approvals before publication

- Confirm copyright ownership and distribution permissions for the revised MATLAB code, especially any parts retained from the earlier project or ICCM 2021 / thesis source.
- Ask the relevant code contributors and any institution or funding body holding rights whether public distribution is allowed.
- Confirm that no copied third-party TFWO source, confidential data, proprietary models, or third-party assets are distributed without appropriate permission.
- Choose one license explicitly. The license used by another repository owned by this account does not automatically apply to this repository.

## Candidate: MIT

MIT is a permissive, concise license and is already used in the author's separate BESO–Strand7 repository. It would allow reuse, modification, redistribution, and commercial use with preservation of the copyright and permission notice. If all owners approve it, add a genuine `LICENSE` file with approved copyright attribution.

Other potential choices are BSD-3-Clause (also permissive) or GPL-3.0 (copyleft); the research team should choose based on its intended redistribution terms.

## Release gate

1. Author confirms license name and copyright holder(s).
2. Verify all rights and approvals.
3. Replace `LICENSE_PENDING.md` with a genuine `LICENSE`.
4. Create a fixed release pointing to the verified source/results commit (or a descendant whose numerical source and data hashes remain unchanged).
5. Update `CITATION.cff`, manuscript Code Availability, and Response to Editor using the actual release address.

No license decision, public visibility change, or release action has been taken as part of this audit.
