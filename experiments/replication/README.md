# Replication

This directory contains executable audit and reconstruction packages for the empirical validation program.

## Current status

- SPM-native design comparator is hardened to report finite-value checks, singular values, column-scaled condition numbers, zero/near-zero columns, and explicit SPM model-metadata validation, in addition to independent motion SHA-256 verification, task/high-pass subspace comparisons, and event/scan provenance. The first CI attempt of the new metadata-parser regression test failed because its fixture wrote escaped text rather than real tab/newline characters; the fixture was corrected on `main`. Corrected comparator CI run [50731904719](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50731904719) has passed its independent comparator unit-test preflight (15 tests); the workflow is currently waiting for the preprocessing pilot artifact. This is software validation only; no SPM-native matrix gate is passed.

- ds005684 v1.0.1 event-file QA: executed for all 140 event TSVs; reports and per-file hashes are committed under `results/ds005684-event-audit/`.
- ds005684 candidate behavioral reconstruction: executed, but **not an exact BZ-248/BZ-257 reproduction** because the original estimand and analysis specification have not yet been recovered.
- ds005684 real-payload acquisition and geometry: **COMPLETED outcome-blind for all 35 participants**. The pinned v1.0.1 snapshot yielded 140/140 BOLD payloads retrieved and SHA-256 hashed; all 140 headers were readable. Within-participant geometry supports a primary direct voxelwise cohort of n=31; sub-02, sub-06, sub-13, and sub-19 remain blocked for direct cross-run voxelwise analysis pending validated registration/resampling. See [the full-cohort geometry report](results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md).
- SPM12 preprocessing: an earlier sub-01 pilot is documented in [the pilot report](results/IR1.2-SUB01-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-20.md), but it did not inspect every voxel payload. The older strict run [50728553596](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50728553596) checked out pre-affine-QC code and remains in SPM preprocessing; it cannot satisfy the new exact-grid gate. Two intermediate strict attempts [50734248828](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734248828) and [50734253083](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734253083) failed at the unit-test stage before data retrieval because a synthetic NaN fixture used the old affine. That fixture was corrected. Current full strict rerun [50734398750](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734398750) is active with exact SPM canonical EPI/mask affine checks and the corrected tests. No preprocessing/QC result is claimed until this run completes. This is not a cohort-wide preprocessing result.
- SPM-native first-level design-matrix validation: **IMPLEMENTED / COMPARATOR PREFLIGHT PASS / BLOCKED ON STRICT PILOT**. The expanded comparator preflight passed 15 tests in [50731904719](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50731904719). The initial design workflow [50734350719](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734350719) was configured against intermediate pilot run 50734253083, which failed before preprocessing; the workflow default has since been advanced to strict pilot [50734398750](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734398750). A new design workflow execution is expected from that workflow update; no SPM-native matrices have yet been generated or compared. The 30-second BIDS-to-retained-scan onset correction remains implemented and regression-tested. No design-validation PASS is claimed. See [the design-matrix validation gate](results/IR1.2-SPM-DESIGN-MATRIX-VALIDATION-GATE-2026-12-21.md) and [manual validation workflow](../../.github/workflows/ds005684-spm-native-design-validation.yml).
- Event-onset boundary audit: exact SPM12 r7771 onset handling was compared with the pinned sub-01 BIDS event files. The earliest modeled event in the four pilot runs is 2.022616 s after the retained-volume-31 origin, so the Python negative-onset skip branch is not activated for sub-01. This suspected mismatch is ruled out for the pilot only, not for the full cohort. See [the event-onset origin audit](results/IR1.2-SPM12-EVENT-ONSET-ORIGIN-AUDIT-2026-12-21.md).
- Participant-level neural outcome analysis and independent replication: **NOT DONE**.

## Conventions

- Each record follows the relevant template in [`../../templates/`](../../templates/).
- Status labels are enforced from [`../../research/epistemic-status.md`](../../research/epistemic-status.md).
- Reproducibility standards are enforced from [`../../evidence/evidence-policy.md`](../../evidence/evidence-policy.md).

## ds005684 event audit

The script `ds005684_event_audit.py` and tests `test_ds005684_event_audit.py` implement event-file QA for OpenNeuro ds005684 v1.0.1. The executed audit covers all 140 event TSVs and preserves per-file SHA-256 hashes, event summaries, and issue rows.

The audit is not a BZ-248 correlation reproduction and does not analyze NIfTI files. The first trial is retained in the raw QA trail but omitted from behavioral validity denominators, consistent with Hirao et al. (2025), Table 3. The TSV does not expose button-click timestamps, so the 4,000-ms validity criterion cannot be independently checked from score codes alone.

See [the event audit report](ds005684-event-audit-2026-12-12.md).

## Candidate behavioral reconstruction

The candidate reconstruction is implemented in `ds005684_behavioral_reanalysis.py`, tested by `test_ds005684_behavioral_reanalysis.py`, and run by the pinned-data GitHub Actions workflow. See [the report](ds005684-candidate-behavioral-reconstruction-2026-12-12.md) and machine-readable output in `results/ds005684-event-audit/behavioral-reanalysis.json`.

This is a candidate analysis, not an exact BZ-248/BZ-257 reproduction. The original pair set, aggregation unit, hue metric, split-half definition, and bootstrap specification remain unresolved. Results remain COMPUTED-UNVERIFIED and must not be promoted to REPLICATED.

## Upstream analysis-code audit

The pinned OpenNeuro Git tree contains MATLAB fMRI-analysis entries and task-source entries, but the inspected entries are symlinks into Git-annex rather than readable source payloads. Their exact blob SHAs and annex keys, and the distinction between identified pointers and acquired source files, are recorded in [the upstream code audit](ds005684-upstream-code-audit.md). The authors' preprocessing scripts have not yet been retrieved or audited at source level.

## NIfTI acquisition, preprocessing, and neural analysis

The earlier acquisition note below is historical and has been superseded by the completed IR1.2 full-cohort payload acquisition and geometry audit. All 140 BOLD payloads were retrieved from the pinned v1.0.1 snapshot and hashed in the hosted audit; no raw payloads were committed to Git. The current primary direct voxelwise cohort is n=31, with four geometry-blocked participants held out pending validated registration/resampling.

An earlier SPM12 r7771 / GNU Octave sub-01 pilot completed successfully, but its QC checked image headers rather than every voxel payload; see the dated pilot report for its exact scope. The stricter QC implementation now also requires the exact SPM canonical MNI affine for every 2-mm EPI volume and the 1-mm anatomical mask; see [the spatial-grid QC gate](results/IR1.2-SPM12-PREPROCESSING-QC-GATE-2026-12-21.md). The stricter rerun [50728553596](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50728553596) is the current evidence source and remains in the SPM preprocessing step. Its exact 832-file sequence check, complete voxel-payload finite-value QC, motion QC, and artifact upload have not yet completed. Do not treat the earlier pilot as satisfying the stricter gate. Cohort-wide preprocessing has not been completed. No participant-level neural outcome analysis, decoding, RSA, or consciousness inference has been performed.

See the [full-cohort geometry report](results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md) and [sub-01 SPM12 pilot report](results/IR1.2-SUB01-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-20.md).

## Interpretation boundary

Behavioral reconstruction and observational neural representational alignment can test reported color-similarity geometry. Neither, alone or together, establishes phenomenal presence, intrinsic qualitative character, subject unity, or a solution to the hard problem.
