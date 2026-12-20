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

GitHub Actions run 50626325897 completed successfully. The current synthetic test job passed all eight tests:

1. Consistent within-participant grids pass even when two participants have different affines.
2. A within-participant affine mismatch blocks direct voxelwise analysis.
3. Coded qform/sform disagreement is flagged.
4. An incomplete expected run inventory is blocked.
5. An uneven per-subject run inventory is blocked even when the total run count is correct.
6. A within-participant TR mismatch is blocked.

These tests verify the audit implementation's behavior under controlled synthetic fixtures. They do not establish the geometry status of the real dataset.

## 4. Real-data status and boundary

**G3 remains BLOCKED / NOT YET RE-RUN ON ALL 140 PAYLOADS.**

The workflow's push-triggered run executed the synthetic test job only. The full-payload job was correctly skipped because it is reserved for manual dispatch on the designated self-hosted runner with the pinned BIDS payloads staged. The prior 39.2-GB acquisition report documents an earlier acquisition/verification operation, but the payloads are not thereby established as currently staged on the required runner.

No real-data qform/sform result, participant inclusion/exclusion, resampling success, or neural outcome is claimed here. The next data operation is to stage the exact ds005684 v1.0.1 snapshot on the designated runner and manually dispatch the full-payload audit. Preserve the resulting JSON, CSV, subject-level summary, logs, and hashes as immutable evidence.

## 5. Decision

- Implementation: **COMPLETE**
- Synthetic audit tests: **PASS (8/8)**
- Full 140-run current-snapshot header audit: **NOT RUN**
- G3: **BLOCKED**
- IR1.2 primary neural outcome analysis: **NOT AUTHORIZED**

A passing synthetic audit suite is not a scientific pass for the dataset.


## Post-implementation verification correction — 2026-12-20

The report metadata was reconciled against the current `main` snapshot. The six-test run [50625786393](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625786393) is historical and is superseded by the eight-test run [50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897), which completed with 8/8 passing tests. On main snapshot `9044965602403d234935e88a67ce53b764695825`, the Markdown Link Check ([50625863258](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863258)), Repository Consistency Check ([50625863274](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863274)), and ds005684 acquisition safety tests ([50625863357](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863357)) all completed successfully.

This correction changes documentation only. The full 140-run NIfTI payload audit remains NOT RUN; G3 remains BLOCKED; no neural outcome analysis is authorized.


## Exact session/run inventory hardening — 2026-12-20

A post-review found that the first implementation checked total run count and four files per participant but did not require the dataset's exact one-run-per-session mapping. This could allow a substituted session/run arrangement to pass count-only inventory checks. The audit now explicitly requires the four pairs `ses-01/run-01`, `ses-02/run-02`, `ses-03/run-03`, and `ses-04/run-04` for every participant, records missing and unexpected pairs, and includes a hostile fixture in which four runs are placed in one session. The updated GitHub Actions run [50626215103](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215103) completed successfully; its log confirms **7 passed in 0.23s**. Acquisition-safety tests [50626215014](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215014) and Repository Consistency Check [50626215049](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215049) also completed successfully.

This is a material inventory-control improvement, not a real-data result. The full 140-run NIfTI payload audit remains NOT RUN; G3 remains BLOCKED; no participant inclusion/exclusion decision or neural outcome analysis is authorized.


## Dataset-version identity hardening — 2026-12-20

A further review found that the full-payload workflow checked only for the presence of `dataset_description.json`; it did not itself verify that the staged BIDS root was the pinned ds005684 v1.0.1 dataset. The audit now parses this file and requires the exact `DatasetDOI` `doi:10.18112/openneuro.ds005684.v1.0.1` and `BIDSVersion` `1.9.0`. It also scans both compressed and uncompressed BOLD NIfTI filename candidates so unexpected uncompressed payloads cannot be silently ignored by a compressed-only inventory. A hostile test with v1.0.0 metadata is blocked. The updated GitHub Actions run [50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897) passed **8 tests in 0.24s**. The earlier seven-test run [50626215103](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215103) is superseded for the current code.

This closes a dataset-metadata guard in the implementation; it does not prove that the payload bytes actually originate from the pinned source commit. The full 140-run payload audit remains NOT RUN, G3 remains BLOCKED, and no neural outcome analysis is authorized.
