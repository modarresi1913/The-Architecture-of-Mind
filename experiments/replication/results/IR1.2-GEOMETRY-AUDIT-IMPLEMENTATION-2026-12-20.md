# IR1.2 NIfTI Geometry Audit — Implementation and Synthetic Verification

**Audit ID:** \`IR12-GEOMETRY-HEADER-001\`  
**Date:** 2026-12-20  
**Code:** [\`ds005684_ir1_2_geometry_audit.py\`](../ds005684_ir1_2_geometry_audit.py)  
**Tests:** [\`test_ds005684_ir1_2_geometry_audit.py\`](../test_ds005684_ir1_2_geometry_audit.py)  
**Workflow:** [GitHub Actions run 50625549265](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625549265)  
**Commit tested:** \`4a2d4bb7001aa7f3883d1ebe2f5e3e19fb515ce8\)

## 1. What was implemented

The new outcome-blind audit reads NIfTI headers only. It does not load voxel arrays, fit models, inspect decoding outcomes, or select preprocessing based on neural results.

For each BOLD run it records:
- BIDS subject/session/task/run identity and relative path;
- image shape, voxel sizes, datatype, and selected affine;
- orientation codes;
- qform and sform matrices and their codes;
- maximum absolute qform–sform difference when both are coded;
- world-coordinate bounds of the voxel-grid corners;
- TR with explicit temporal-unit conversion;
- payload byte size and SHA-256.

It also checks expected run/subject counts and within-participant run-grid consistency.

## 2. Important methodological correction

**Across-participant affine equality is not a requirement** for the proposed analysis when decoding is performed within each participant and group inference is performed on scalar participant-level metrics. Different participants may legitimately have different voxel-to-world origins, orientations, and affines.

The critical condition for direct voxelwise comparisons is that runs within a participant share a compatible voxel grid, unless a separately specified and validated within-participant transform is applied. A participant must not be excluded merely because their affine differs from another participant's affine.

The historical IR1.1 summary reports four participants with within-participant affine inconsistency. That historical summary is a useful flag, not a substitute for re-reading all 140 current-snapshot NIfTI headers and checking qform/sform codes and matrices.

## 3. Synthetic adversarial verification

GitHub Actions run 50628748221 completed successfully; its log confirms 9 passed in 0.27 s:

1. Consistent within-participant grids pass even when two participants have different affines.
2. A within-participant affine mismatch blocks direct voxelwise analysis.
3. Coded qform/sform disagreement is flagged.
4. An incomplete expected run inventory is blocked.
5. An uneven per-subject run inventory is blocked even when the total run count is correct.
6. A within-participant TR mismatch is blocked.
7. A wrong session/run pair is blocked even when total counts and geometry match.
8. Incorrect v1.0.0 dataset metadata is blocked.
9. A sub-millimetre qform/sform rounding difference is tolerated at the revised 0.01-mm threshold.

These tests verify the audit implementation's behavior under controlled synthetic fixtures. They do not establish the geometry status of the real dataset.

## 4. Real-data status and boundary — superseding result

**G3: PASS FOR PRIMARY COHORT n=31; FOUR PARTICIPANTS BLOCKED FOR DIRECT VOXELWISE CROSS-RUN ANALYSIS.**

The real-payload workflow [50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010) completed successfully. It retrieved and hashed all 140 BOLD NIfTI payloads across 35 participants and audited all 140 headers from the pinned ds005684 v1.0.1 snapshot. The final cohort summary records 31 participants with consistent within-participant run grids and four geometry-blocked participants: sub-02, sub-06, sub-13, and sub-19. There were no critical acquisition, header, or run-inventory failures.

The first full-payload pass used 0.0001 mm and falsely flagged sub-12 and sub-35 for qform/sform differences below 0.001 mm. The tolerance was corrected to 0.01 mm, a synthetic regression test was added, and the final full-cohort workflow completed with a PASS_WITH_GEOMETRY_EXCLUSIONS disposition. The four genuine within-participant mismatches remain several millimetres and are still blocked. Details are in [IR1.2 Real-Payload Geometry Cohort Audit](IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md).

This is a header/geometry result, not a neural analysis. It does not validate resampling for the four excluded participants and does not authorize outcome analysis.

## 5. Decision

- Audit implementation: **COMPLETE**
- Synthetic geometry tests: **PASS (9/9)**
- Full 140-run current-snapshot header audit: **COMPLETE**
- Primary geometry cohort: **31/35 PASS**
- Secondary geometry cases: **4 BLOCKED pending validated resampling**
- G3: **PASS FOR PRIMARY n=31**
- IR1.2 primary neural outcome analysis: **NOT AUTHORIZED; G1 and G4–G9 remain open**

A passing synthetic audit suite is not a scientific pass for the dataset.


> **Historical-note boundary:** The dated implementation notes below record intermediate states before the successful full-cohort run 50628726010. Any earlier statement that the 140-run payload audit had not run or that G3 was wholly blocked is superseded by Section 4 above.

## Post-implementation verification correction — 2026-12-20

The report metadata was reconciled against the current `main` snapshot. The six-test run [50625786393](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625786393) is historical and is superseded by the eight-test run [50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897), which completed with 8/8 passing tests. On main snapshot `9044965602403d234935e88a67ce53b764695825`, the Markdown Link Check ([50625863258](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863258)), Repository Consistency Check ([50625863274](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863274)), and ds005684 acquisition safety tests ([50625863357](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863357)) all completed successfully.

This correction changes documentation only. The full 140-run NIfTI payload audit remains NOT RUN; G3 remains BLOCKED; no neural outcome analysis is authorized.


## Exact session/run inventory hardening — 2026-12-20

A post-review found that the first implementation checked total run count and four files per participant but did not require the dataset's exact one-run-per-session mapping. This could allow a substituted session/run arrangement to pass count-only inventory checks. The audit now explicitly requires the four pairs `ses-01/run-01`, `ses-02/run-02`, `ses-03/run-03`, and `ses-04/run-04` for every participant, records missing and unexpected pairs, and includes a hostile fixture in which four runs are placed in one session. The updated GitHub Actions run [50626215103](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215103) completed successfully; its log confirms **7 passed in 0.23s**. Acquisition-safety tests [50626215014](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215014) and Repository Consistency Check [50626215049](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215049) also completed successfully.

This is a material inventory-control improvement, not a real-data result. The full 140-run NIfTI payload audit remains NOT RUN; G3 remains BLOCKED; no participant inclusion/exclusion decision or neural outcome analysis is authorized.


## Dataset-version identity hardening — 2026-12-20

A further review found that the full-payload workflow checked only for the presence of `dataset_description.json`; it did not itself verify that the staged BIDS root was the pinned ds005684 v1.0.1 dataset. The audit now parses this file and requires the exact `DatasetDOI` `doi:10.18112/openneuro.ds005684.v1.0.1` and `BIDSVersion` `1.9.0`. It also scans both compressed and uncompressed BOLD NIfTI filename candidates so unexpected uncompressed payloads cannot be silently ignored by a compressed-only inventory. A hostile test with v1.0.0 metadata is blocked. The updated GitHub Actions run [50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897) passed **8 tests in 0.24s**. The earlier seven-test run [50626215103](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215103) is superseded for the current code.

This closes a dataset-metadata guard in the implementation; it does not prove that the payload bytes actually originate from the pinned source commit. The full 140-run payload audit remains NOT RUN, G3 remains BLOCKED, and no neural outcome analysis is authorized.
