# Replication

This directory contains executable audit and reconstruction packages for the empirical validation program.

## Current status

- **Strict sub-01 SPM12 preprocessing and full-series file-integrity QC: PASS.** Pilot [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086) completed SPM12 r7771 preprocessing and validated all 3,328 smoothed BOLD volumes (832 per run), including exact retained-volume sequences, every image header and voxel payload, cross-run spatial grids, four finite 832-by-6 motion matrices, and the 1-mm anatomical mask. Motion diagnostics include a maximum FD of 2.542 mm in run 3; no censoring threshold was applied at this file-integrity stage. A prespecified, outcome-blind motion censoring/sensitivity policy is required before neural analysis. This is a one-participant pass, not cohort-wide readiness. See [the strict preprocessing QC report](results/IR1.2-SPM12-PREPROCESSING-QC-GATE-2026-12-21.md).
- **Cohort execution register: CREATED; cohort processing NOT YET RUN.** The machine-readable [35-participant register](results/IR12-COHORT-EXECUTION-REGISTER-2026-12-21.csv) records the 31 geometry-eligible participants and four geometry-blocked participants separately. All 35 are explicitly marked `NOT_RUN_COHORT_PIPELINE` for SPM preprocessing, `NOT_RUN` for motion-design screening, and `NOT_RUN` for neural outcomes. This prevents the existing event-only cohort screen or the sub-01 pilot from being mistaken for a cohort-wide motion-aware preprocessing result.
- **Corrected sub-01 preprocessing rerun: PASS.** Workflow [50833790215](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833790215) reran source-matched SPM12 preprocessing, full-series QC, and actual-motion event-design screening after the corrected SPM-native event model. All 3,328 smoothed-volume payloads and four 832 × 6 motion matrices passed QC; all 8 motion-augmented designs were full rank (62/62), with zero errors/rank failures and condition numbers 147.990–169.399 (median 164.559). Artifact [17455550668](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50833790215/artifacts/17455550668) preserves the QC summary and provenance but not all processed BOLD volumes. This remains a sub-01-only result; cohort-wide preprocessing and a frozen motion-censoring policy are still required.
- **SPM-native design generation and sub-01 numerical parity: PASS_NUMERICAL_EQUIVALENCE.** Updated comparator run [50834931921](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50834931921) classified all eight designs as numerically equivalent, with zero blocked designs and zero errors. Maximum task-subspace angle was 2.96 × 10⁻⁶ degrees; maximum absolute task-matrix difference 5.01 × 10⁻¹³; motion residual 5.00 × 10⁻¹²; event-manifest discrepancy 1.14 × 10⁻¹³ seconds; all motion hashes verified. This closes implementation parity for sub-01 only. It does not validate the event assumptions, cohort-wide motion models, or the consciousness hypothesis. See [the design-matrix validation report](results/IR1.2-SPM-DESIGN-MATRIX-VALIDATION-GATE-2026-12-21.md).
- **Full-cohort corrected event-design screen: PASS_SCREEN.** Workflow [50834381893](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50834381893) evaluated 280 designs (35 participants × 4 runs × T0=1/8), all rank 56/56 with zero rank failures; condition numbers ranged 115.179–117.018 (median 115.892). This is event-only: no participant-specific motion regressors, BOLD GLM, or neural outcomes. It is not a scientific pass for the hypothesis. See [the design-matrix validation report](results/IR1.2-SPM-DESIGN-MATRIX-VALIDATION-GATE-2026-12-21.md).
- ds005684 v1.0.1 event-file QA: executed for all 140 event TSVs; reports and per-file hashes are committed under `results/ds005684-event-audit/`.
- ds005684 candidate behavioral reconstruction: executed, but **not an exact BZ-248/BZ-257 reproduction** because the original estimand and analysis specification have not yet been recovered.
- ds005684 real-payload acquisition and geometry: **COMPLETED outcome-blind for all 35 participants**. The pinned v1.0.1 snapshot yielded 140/140 BOLD payloads retrieved and SHA-256 hashed; all 140 headers were readable. Within-participant geometry supports a primary direct voxelwise cohort of n=31; sub-02, sub-06, sub-13, and sub-19 remain blocked for direct cross-run voxelwise analysis pending validated registration/resampling. See [the full-cohort geometry report](results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md).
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

The strict sub-01 SPM12 r7771 / GNU Octave pilot [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086) completed preprocessing and passed full-series QC: all 3,328 smoothed-volume headers and voxel payloads, exact 832-volume sequences, cross-run spatial grids, the anatomical mask, and all four motion matrices were validated. This is a one-participant outcome-blind preprocessing pass only; cohort-wide preprocessing has not been completed. No participant-level neural outcome analysis, decoding, RSA, or consciousness inference has been performed. See [the spatial-grid QC gate](results/IR1.2-SPM12-PREPROCESSING-QC-GATE-2026-12-21.md).

See the [full-cohort geometry report](results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md) and [sub-01 SPM12 pilot report](results/IR1.2-SUB01-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-20.md).

## Interpretation boundary

Behavioral reconstruction and observational neural representational alignment can test reported color-similarity geometry. Neither, alone or together, establishes phenomenal presence, intrinsic qualitative character, subject unity, or a solution to the hard problem.

## Repository-level checks after execution-status reconciliation — 2026-12-21

The documentation reconciliation was committed directly to `main`. The following repository checks completed successfully on the resulting commit sequence: acquisition safety tests (run `50774175430`), repository consistency check (`50774175446`), and Markdown link check (`50774175552`). These checks validate repository hygiene and acquisition safeguards only. They do not validate SPM preprocessing, image QC, or SPM-native design matrices.


## Subject-selectable preprocessing pipeline — implementation status

The sub-01 workflow has been refactored to accept a two-digit BIDS subject label through `workflow_dispatch` (default `01`). The BIDS splitter, SPM12 entry point, QC metadata, and motion-aware event-design audit now accept a subject identifier; the MATLAB preprocessing entry point is `spm_preprocess_subject_octave.m`. The workflow retrieves the four session BOLD files and session-01 T1w for the selected subject from the pinned ds005684 v1.0.1 snapshot.

This is an implementation milestone, **not yet a validated multi-subject pipeline**. The first run triggered by the refactor is currently executing with the default subject 01. A second eligible participant must be run independently and pass the full 3,328-volume payload QC plus the 8-design actual-motion screen before the pipeline can be treated as validated beyond sub-01. The workflow must not be interpreted as a cohort-wide run; no cohort matrix has been launched.


The subject-selectable workflow accepts `workflow_dispatch` input `subject`. For the second-subject pilot, the push-trigger selector also recognizes `[pilot-subject:NN]` in the commit message. This selector is only a run-routing mechanism; it does not confer validation status. The next eligible pilot is sub-03.


## Live second-subject execution update — 2026-12-21

The independent second-subject pilot has now been launched for **sub-03**: [GitHub Actions run 50866244783](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783), triggered on `main` by commit `3698c56223e60b3965e80abf570cee17eceddaa7` using the `[pilot-subject:03]` selector. At the latest status check, setup and data retrieval/timing validation (steps 1–8) had succeeded, while source-matched SPM12 preprocessing remained in progress. Full-series QC, actual-motion design screening, and artifact upload were still pending; no artifact was yet available. Therefore this is **not** a sub-03 PASS and does not yet validate the refactored pipeline beyond sub-01. The cohort register must not be advanced until this run completes and its subject-specific evidence is audited.

This live update supersedes earlier wording above that described the first post-refactor run as default subject 01 or said that the sub-03 pilot was still to be launched. Historical results and their original scopes remain unchanged.


## Second-subject pilot — sub-03 completed

The subject-selectable workflow has now completed a successful independent pilot for **sub-03**: [run 50866244783](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783). Pinned-data retrieval, timing/splitting, source-matched SPM12 preprocessing, full-series QC, actual-motion design screening, and artifact upload all passed. QC checked all 3,328 retained smoothed-volume payloads for finite values and four 832 × 6 motion matrices; cross-run normalized EPI grids matched exactly. The motion-aware screen evaluated 8/8 designs at rank 62/62 with zero rank failures (condition numbers 161.135–330.042; median 210.559). Evidence artifact [17469808800](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783/artifacts/17469808800), SHA-256 `98b0ca6d62f480394a0defd5695827522c373cdd1a3b9bb5914a7704d09c8a66`.

This closes the **second-subject pilot** and validates the refactored pipeline for two participants (sub-01 and sub-03) at preprocessing/QC/design-screen level. It does not establish cohort-wide readiness or neural-outcome validity. The 31-person cohort pipeline remains unrun; no GLM, decoding, RSA, or consciousness inference was performed. Motion censoring/sensitivity policy and independent clean-checkout replay remain open.
