# Final publication checklist (23 November 2026)

## Numerical source and results
- [x] Four manuscript benchmarks only (10, 25, 200, 72 bars)
- [x] Full 20-seed archive received for each benchmark
- [x] MATLAB numeric source hashes match archived manifest
- [x] Four selected best feasible designs pass independent NumPy FEM checks for all adopted load cases
- [x] Author confirmed adopted 200-bar Node 39 = (600, 1080) in
- [ ] Verify exact comparability of the adopted 200-bar model with every cited numerical comparator if making quantitative cross-method claims
- [ ] Confirm TFWO reconstruction's operator-level fidelity to the 2020 method and disclose relevant differences
- [ ] Run MATLAB tests in the intended publication environment and retain version/toolbox information and log

## Manuscript and editor response
- [x] Retained four benchmarks, with Tables 1–8 and Figures 1–12
- [x] Distinguish optimal feasible weight from penalized fitness
- [x] Equation (31) corrected to apply absolute value only to scalar trigonometric factor
- [x] Manuscript equations retained as editable Word equations
- [x] 20-run statistics and per-load-case feasibility reported
- [ ] Final proof in Microsoft Word on author's machine, including all equations and oversized tables
- [ ] Review citations and reference formatting for MDPI house style
- [ ] Add correct *actual* GitHub repository version/commit or archival DOI to Code Availability once publicly released

## Software publication
- [ ] Agree on rights/ownership of the reconstructed/legacy program and a suitable license
- [ ] Replace LICENSE_PENDING.md with an approved LICENSE and commit it
- [ ] Create repository, choose public/private visibility, record exact commit SHA and tag
- [ ] Re-run test suite at release commit; freeze sample data and identify it unambiguously
- [ ] Update CITATION.cff with final paper DOI and accurate publication metadata once available

**Not yet complete:** A verified code repository is not the same as a successful independent MATLAB re-execution in the preparation environment. The four numerical checks show feasibility under the adopted data but not global optimality, and a publication-ready open-source license is still absent.
