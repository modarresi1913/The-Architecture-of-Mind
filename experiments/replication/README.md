# Replication

This directory contains executable audit and reconstruction packages for the empirical validation program.

## Current status

- SPM-native design comparator is hardened to report finite-value checks, singular values, column-scaled condition numbers, zero/near-zero columns, and explicit SPM model-metadata validation, in addition to independent motion SHA-256 verification, task/high-pass subspace comparisons, and event/scan provenance. The first CI attempt of the new metadata-parser regression test failed because its fixture wrote escaped text rather than real tab/newline characters; the fixture was corrected on `main`. Corrected comparator CI run [50731904719](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50731904719) has passed its independent comparator unit-test preflight (15 tests); the workflow is currently waiting for the preprocessing pilot artifact. This is software validation only; no SPM-native matrix gate is passed.

- ds005684 v1.0.1 event-file QA: executed for all 140 event TSVs; reports and per-file hashes are committed under `results/ds005684-event-audit/`.
- ds005684 candidate behavioral reconstruction: executed, but **not an exact BZ-248/BZ-257 reproduction** because the original estimand and analysis specification have not yet been recovered.
- ds005684 real-payload acquisition and geometry: **COMPLETED outcome-blind for all 35 participants**. The pinned v1.0.1 snapshot yielded 140/140 BOLD payloads retrieved and SHA-256 hashed; all 140 headers were readable. Within-participant geometry supports a primary direct voxelwise cohort of n=31; sub-02, sub-06, sub-13, and sub-19 remain blocked for direct cross-run voxelwise analysis pending validated registration/resampling. See [the full-cohort geometry report](results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md).
- SPM12 preprocessing: strict pilot [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086) completed the full SPM12 pipeline for all four sub-01 runs, but failed at QC because the declared canonical affine was incorrectly offset by one voxel on each axis. The observed SPM affine was [-2 0 0 78; 0 2 0 -112; 0 0 2 -70; 0 0 0 1], which matches the pinned SPM12 r7771 source calculation; the prior expected affine was wrong. The expected EPI and mask affines are corrected in the QC script and gate report. No QC PASS is claimed until a fresh run checks all 3,328 image headers and voxel payloads, exact retained-volume sequences, and motion matrices.  
- SPM-native first-level design-matrix validation: **IMPLEMENTED / COMPARATOR PREFLIGHT PASS / RETRY REQUIRED**. Design run [50734476668](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734476668) passed the independent comparator unit-test preflight and restored the pilot artifact, but failed before matrix generation because DataLad/git-annex could not initialize without a Git author identity. Its log also showed the push-trigger fallback still referenced the older pilot ID despite the dispatch default being updated. The Git author identity is set before DataLad installation. A further workflow defect was found: the latest push-triggered design run still read the previous fallback pilot ID (50734398750), which had failed QC. The fallback has now been updated to strict pilot [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086). No SPM-native matrices have yet been generated or compared; no design-validation PASS is claimed. See [the design-matrix validation gate](results/IR1.2-SPM-DESIGN-MATRIX-VALIDATION-GATE-2026-12-21.md) and [manual validation workflow](../../.github/workflows/ds005684-spm-native-design-validation.yml).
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

An earlier SPM12 r7771 / GNU Octave sub-01 pilot completed successfully, but its QC checked image headers rather than every voxel payload; see the dated pilot report for its exact scope. The strict rerun [50734398750](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734398750) completed SPM preprocessing but exposed an incorrect expected affine in the new QC code. The source-derived affine constants have been corrected; a fresh run must still validate all 3,328 image headers and complete voxel payloads, exact 832-file sequences, the anatomical mask, and all motion matrices. See [the spatial-grid QC gate](results/IR1.2-SPM12-PREPROCESSING-QC-GATE-2026-12-21.md). Cohort-wide preprocessing has not been completed. No participant-level neural outcome analysis, decoding, RSA, or consciousness inference has been performed.

See the [full-cohort geometry report](results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md) and [sub-01 SPM12 pilot report](results/IR1.2-SUB01-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-20.md).

## Interpretation boundary

Behavioral reconstruction and observational neural representational alignment can test reported color-similarity geometry. Neither, alone or together, establishes phenomenal presence, intrinsic qualitative character, subject unity, or a solution to the hard problem.
