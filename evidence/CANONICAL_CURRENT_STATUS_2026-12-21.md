# Canonical Current Evidence Status — 2026-12-21

**Record ID:** EVIDENCE-STATUS-2026-12-21-001  
**Applies to:** `main`  
**Purpose:** Superseding status record for ds005684 IR1.2 acquisition, preprocessing, event-design, and SPM-native design validation.  
**Historical policy:** Earlier records remain available as dated history. Where they conflict with this record, this record governs status as of 2026-12-21.

## Executive status

The research program remains open and self-correcting. The hard problem of consciousness and E1, E2, and E3 remain unresolved. The latest work has established a strict, outcome-blind SPM12 preprocessing and file-integrity QC pass for sub-01, a full-cohort event-only design feasibility screen, and a source-matched numerical reconstruction of the SPM12 first-level event-regressor construction. These are methodological and computational results. They do not establish that the event assumptions are scientifically correct, do not validate a consciousness hypothesis, and do not constitute participant-level neural outcome analysis.

## ds005684 source and acquisition status

| Item | Current status | Scope and limitation |
|---|---|---|
| Dataset identity | **PASS FOR PINNED INPUTS** | OpenNeuro ds005684 v1.0.1, commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`; pinned DOI/BIDSVersion. |
| Event TSV files | **140/140 audited** | 22,680 rows; 11,340 Stim and 11,340 Eval events. BIDS Eval is the post-evaluation reminder; the rating window is reconstructed and exact response-selection onset is unavailable. |
| BOLD payloads | **140/140 retrieved and SHA-256 hashed** | Real-payload acquisition and geometry evidence is preserved in the 2026-12-20 cohort report. Raw payloads are not committed to Git. |
| T1w payloads | **35/35 retrieved and provenance-audited** | Session-01 T1w selection is consistent and pinned; it is not claimed to reproduce the investigators' undocumented exact T1 selection. |
| Within-participant geometry | **PASS FOR PRIMARY n=31; FOUR PARTICIPANTS BLOCKED** | sub-02, sub-06, sub-13, and sub-19 remain blocked for direct cross-run voxelwise analysis pending validated registration/resampling. |
| Canonical BIDS validation | **BLOCKED** | Custom structural checks are not a substitute for canonical dataset-level BIDS validation. |

## IR1.2 authorization gates

**The primary neural outcome analysis remains unauthorized.** The current gate states are:

| Gate | Current status | Evidence and remaining boundary |
|---|---|---|
| G1 — Dataset/source identity | **PASS FOR PINNED INPUTS** | v1.0.1 BOLD, event, and T1w inputs have provenance records. The original contrast workbook remains unavailable. |
| G2 — Source/timing | **PASS FOR PRIMARY TIMING CONVENTION** | Primary model uses zero-duration impulse regressors, original BIDS onset origin, and one 30-volume discard. Exact click-onset and original contrast workbook remain unavailable. |
| G3 — Geometry | **PASS FOR PRIMARY n=31; FOUR SECONDARY PARTICIPANTS BLOCKED** | Within-participant run-grid audit passed for 31/35. |
| G4 — Leakage | **OPEN** | Training-fold isolation, mask/scaler construction, and adversarial leakage tests must be established for the final pipeline. |
| G5 — GLM design | **PARTIAL; SUB-01 NUMERICAL PARITY PASS** | Full-cohort event-only screen: 280/280 designs, rank 56/56, zero rank failures; no participant motion regressors. Sub-01 motion-augmented feasibility screen: 8/8 designs, rank 62/62, zero rank failures. SPM-native numerical parity: 8/8 designs **PASS_NUMERICAL_EQUIVALENCE** in [run 50834931921](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50834931921). Full-cohort motion-augmented design and scientific event-assumption validation remain outstanding. |
| G6 — Confounds/preprocessing | **OPEN; SUB-01 FILE-INTEGRITY QC PASS** | Strict SPM12 r7771 preprocessing and full QC passed for sub-01 only (3,328 smoothed volumes). Cohort-wide preprocessing, participant-specific motion integration, and a prespecified motion-censoring/sensitivity policy remain outstanding. |
| G7 — Statistics/outcome separation | **OPEN** | Exchangeability, permutation unit/count, multiplicity, uncertainty, calibration, and confirmatory/exploratory boundaries must be frozen before outcomes. |
| G8 — Software/end-to-end tests | **PARTIAL** | SPM-native comparator tests and source-timing regression tests pass. Complete neural-pipeline known-signal, null, leakage, and end-to-end validation remains outstanding. |
| G9 — Freeze/provenance | **OPEN** | Protocol, code, environment, dataset manifest, seeds, and analysis configuration are not yet frozen as the final pre-outcome package. |
| G10 — Independent check | **OPEN** | A clean-checkout independent rerun or genuinely independent external implementation is not yet documented. |

## Executed SPM12 preprocessing pilot

Strict pilot [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086) completed with a successful job conclusion. It used pinned SPM12 r7771 with the documented GNU Octave patch and validated:

- 3,328 smoothed BOLD volumes (832 per run), with exact retained filenames `swar0031.nii` through `swar0862.nii`.
- Every image header and complete voxel payload for finite values.
- Cross-run normalized EPI grid equality and the source-derived SPM affine.
- Four finite 832 × 6 motion matrices.
- The 1-mm anatomical mask.

This is an outcome-blind preprocessing and file-integrity pass for sub-01 only. It is not cohort-wide preprocessing and did not fit a GLM or inspect neural outcomes.

### Motion limitation

Power framewise displacement (50-mm rotation radius) was recorded across 831 transitions per run. No censoring threshold was applied in this file-integrity gate.

| Run | Mean FD (mm) | Median FD (mm) | Maximum FD (mm) | Frames >0.5 mm | Frames >1.0 mm |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.198 | 0.179 | 0.841 | 16 | 0 |
| 2 | 0.191 | 0.165 | 1.144 | 20 | 1 |
| 3 | 0.197 | 0.177 | 2.542 | 12 | 4 |
| 4 | 0.211 | 0.184 | 1.532 | 23 | 3 |

The six motion regressors should not be assumed to neutralize high-motion outlier volumes. A justified, outcome-blind censoring and sensitivity policy is required before neural analysis.

## Event-design and SPM-native numerical results

### Full-cohort event-only feasibility screen

Workflow [50834381893](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50834381893) completed against the pinned snapshot and evaluated 280 designs (35 participants × 4 runs × T0=1/8):

- `PASS_SCREEN`; all 280 designs rank 56/56; zero rank failures.
- Column-scaled condition number: minimum 115.179, median 115.892, 95th percentile 116.915, maximum 117.018.
- No participant-specific motion regressors, BOLD GLM estimates, or neural outcomes were used.

This is an event-only design-feasibility screen, not a final GLM or scientific validation.

### Sub-01 SPM-native comparison

The first SPM-native workflow [50772492526](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772492526) generated all eight SPM-native designs but showed 1.184°–1.325° task-subspace differences. A source-level audit identified differences in HRF support/normalization and SPM's discrete boxcar endpoint and rounding conventions.

The independent Python event model was corrected to reproduce pinned SPM12 r7771 semantics. Corrected workflow [50833847087](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833847087) generated and compared all eight designs:

- Zero blocked designs, zero global errors, and no per-design errors.
- Task-subspace maximum angles: 1.91 × 10⁻⁶–2.70 × 10⁻⁶ degrees.
- High-pass basis maximum angle: approximately 1.48 × 10⁻⁶ degrees.
- Independent replay of the pinned SPM equations against the exported task matrices: maximum absolute elementwise difference 5.01 × 10⁻¹³.
- Event manifests and motion provenance matched.

The comparator was then extended with explicit numerical-equivalence criteria (task-subspace angle ≤10⁻⁴ degrees; maximum absolute task-matrix difference ≤10⁻⁸; corresponding high-pass, motion, and event-provenance checks). The updated rerun [50834931921](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50834931921) completed with **8/8 PASS_NUMERICAL_EQUIVALENCE**, zero blocked designs, and zero errors. Maximum task angle was 2.96 × 10⁻⁶ degrees; maximum task-matrix absolute difference was 5.01 × 10⁻¹³; maximum motion residual was 5.00 × 10⁻¹²; event-manifest discrepancy was 1.14 × 10⁻¹³ seconds; all motion hashes verified. Even this parity pass establishes implementation agreement only; it does not validate the inferred rating-window/cue assumptions or the scientific hypothesis.

## Corrected sub-01 preprocessing rerun — completed

The corrected rerun [50833790215](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833790215) completed successfully on 2026-12-21. Its job passed all 11 substantive steps, including source-matched SPM12 preprocessing, full-series/full-payload QC, and the actual-motion design screen. The latter evaluated all eight designs (four runs × T0=1/8), each with 62 columns and rank 62/62; there were zero rank failures or errors. Condition numbers ranged from 147.990 to 169.399 (median 164.559). The rerun artifact is [17455550668](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833790215/artifacts/17455550668), SHA-256 `d4eefae2fe59f7969950db6f334500bf7ce4e7368510d99d7e142261a74c2e54`. The artifact preserves summaries and provenance but not all processed BOLD volumes. This closes the corrected sub-01 rerun only; it does not close cohort-wide preprocessing or authorize neural outcome analysis.

## Cohort execution register — 2026-12-21

A machine-readable register now records all 35 participants at `experiments/replication/results/IR12-COHORT-EXECUTION-REGISTER-2026-12-21.csv`. The 31 participants passing the declared direct cross-run geometry gate are marked eligible; sub-02, sub-06, sub-13, and sub-19 remain geometry-blocked. Crucially, every participant is marked `NOT_RUN_COHORT_PIPELINE` for SPM preprocessing, `NOT_RUN` for motion-aware design screening, and `NOT_RUN` for neural outcomes. This register is a tracking/control artifact, not evidence that cohort processing has occurred.

## Remaining empirical work

1. **Sub-01 corrected preprocessing rerun: CLOSED.** Workflow [50833790215](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833790215) completed successfully after the corrected SPM-native event model was merged. All preprocessing, full-series QC, and event-design-with-motion steps passed; 3,328 smoothed-volume payloads and four 832 × 6 motion matrices were checked. The updated event-plus-motion screen evaluated 8/8 designs at rank 62/62, with zero rank failures and condition numbers 147.990–169.399 (median 164.559). Artifact [17455550668](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833790215/artifacts/17455550668) preserves the QC summary, manifest, logs, mask, mean EPI, motion files, and design outputs. It does not contain all 3,328 processed BOLD volumes.
2. **Subject-selectable pipeline refactor: IMPLEMENTED, VALIDATION PENDING.** The splitter, generic SPM12 entry point, QC subject metadata, motion-aware event audit, and workflow-dispatch input now accept a two-digit BIDS subject label. The first post-refactor push run is executing with default subject 01; an independent second-subject pilot is still required before cohort expansion.
3. Define and freeze motion censoring and sensitivity rules before neural outcomes.
4. Complete leakage, inferential calibration, full pipeline testing, and preregistration/freeze gates.
5. Arrange an independent clean-checkout rerun before any confirmatory neural interpretation.

No participant-level neural outcome analysis, decoding, RSA, or consciousness inference has been run under the corrected IR1.2 pipeline. The hard problem remains **UNRESOLVED**; E1, E2, and E3 remain **OPEN**.


### Preprocessing artifact retention boundary

The successful preprocessing artifact preserves QC JSON, input manifest, logs, anatomical mask, mean EPI, four motion matrices, and event-design-with-motion outputs. It does not archive all 3,328 processed BOLD volumes. The full voxel payloads were read and checked inside the successful hosted job before artifact upload. A reviewer who needs to inspect the full processed image series must rerun the pinned workflow from the immutable inputs. The result is an executed in-job QC pass with preserved summaries and provenance, not an independently re-read archive of every processed volume.


### Subject-selectable pipeline refactor — 2026-12-21

The pipeline now has a subject argument from BIDS retrieval through splitting, SPM preprocessing, QC metadata, and actual-motion event-design screening. The generic MATLAB entry point is `experiments/replication/spm_preprocess_subject_octave.m`; the workflow accepts a two-digit subject input and defaults to 01 for push-triggered compatibility. The refactor is committed on `main`, but it is **not yet validated for a second participant**. The first post-refactor run is currently executing with subject 01. No multi-subject or cohort-wide preprocessing result is claimed.


## Live second-subject execution update — 2026-12-21

This section supersedes earlier statements in this record that described the post-refactor run as subject 01 or described sub-03 as not yet launched.

- Workflow: [50866244783](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783)
- Trigger commit: `3698c56223e60b3965e80abf570cee17eceddaa7`
- Requested subject: **sub-03**, selected by the explicit `[pilot-subject:03]` commit-message selector.
- Latest checked job state: `in_progress`; the active step is source-matched SPM12 preprocessing.
- Steps 1–8 completed successfully, including subject resolution, retrieval from the pinned dataset snapshot, BOLD splitting/timing validation, and pinned SPM12/Octave setup.
- The full-series QC step, actual-motion event-design screen, and evidence upload have not yet completed. No run artifact was present at the latest check.

**Evidence classification:** sub-03 data retrieval and setup are confirmed; sub-03 preprocessing, QC, and design-screen outcomes are **PENDING**. This run is not a PASS and does not validate the pipeline beyond sub-01. The cohort execution register remains unchanged until the completed job provides auditable subject-specific outputs. No neural outcomes have been inspected or analyzed.


## Second-subject pilot — sub-03 completed, 2026-12-21

The previously pending run [50866244783](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783) has now completed successfully on `main` (trigger commit `3698c56223e60b3965e80abf570cee17eceddaa7`). All substantive workflow steps passed: pinned-data retrieval, timing reconstruction and BOLD splitting, source-matched SPM12 preprocessing, full-series QC, actual-motion design screening, and evidence upload.

- Subject: **sub-03**; four runs, 832 retained volumes per run (3,328 total).
- QC: all 3,328 smoothed-volume headers and complete voxel payloads were read and checked for finite values; four 832 × 6 motion matrices were finite; normalized cross-run EPI grids matched exactly (maximum affine delta 0).
- Actual-motion event-design screen: **8/8 PASS_SCREEN**, 62 columns per design, rank 62/62, zero rank failures and zero errors; condition number min 161.135, median 210.559, max 330.042.
- Artifact: [17469808800](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783/artifacts/17469808800), SHA-256 `98b0ca6d62f480394a0defd5695827522c373cdd1a3b9bb5914a7704d09c8a66`. It preserves 11 evidence files, including QC summary, manifest, logs, mask, mean EPI, motion files, and design outputs; it does not archive all processed BOLD volumes.

**What this establishes:** the subject-selectable pipeline has now passed a second independent participant-level preprocessing/QC/design-screen execution (sub-03), in addition to the corrected sub-01 pilot. It is no longer accurate to call the refactor unvalidated beyond sub-01.

**What it does not establish:** this is still a two-subject pilot, not cohort-wide preprocessing; it does not validate the full n=31 pipeline, neural outcomes, decoding, RSA, or any consciousness claim. No neural outcome arrays were read. The cohort execution register's cohort-wide fields therefore remain NOT_RUN. Motion censoring/sensitivity policy and independent clean-checkout replay remain open gates.
