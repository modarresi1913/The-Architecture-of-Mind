# IR1.2 — sub-03 second-subject SPM12 preprocessing pilot: execution and QC

**Date:** 2026-12-22  
**Subject:** sub-03  
**Dataset:** OpenNeuro ds005684 v1.0.1, pinned snapshot `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Workflow run:** [50866244783](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783)  
**Workflow commit:** `3698c56223e60b3965e80abf570cee17eceddaa7`  
**Artifact:** `ds005684-sub-03-spm12-octave-preprocessing` (ID `17469808800`)  
**Artifact ZIP SHA-256:** `98b0ca6d62f480394a0defd5695827522c373cdd1a3b9bb5914a7704d09c8a66`  
**Artifact size / retention:** 636,823 bytes; retained until 2027-03-21.  
**Outcome-blind:** Yes. No GLM beta, decoding, RSA, or neural outcome analysis was run.

## 1. Execution result

The GitHub Actions run completed successfully. Its only job and all listed steps completed with `success`, including source checkout, exact-snapshot acquisition, multiband timing validation, SPM12 installation, preprocessing, image/motion QC, design-with-motion screening, and artifact upload.

The workflow installed SPM12 r7771 with the official Octave compatibility patch and ran the source-matched preprocessing implementation for sub-03. It discarded volumes 1–30 once and retained volumes 31–862.

## 2. Preprocessing and image QC

- Four functional runs completed.
- 832 retained volumes per run; 3,328 smoothed output volumes in total.
- All 3,328 NIfTI headers and complete voxel payloads were checked; voxel values were finite.
- Each smoothed image had shape 79 × 95 × 79 at 2-mm isotropic resolution.
- The normalized cross-run affine delta was 0.0.
- The 1-mm anatomical brain mask contained 1,517,779 nonzero voxels.
- QC status: **PASS**.

This is an output-integrity and preprocessing result, not a validation of neural effects or the scientific adequacy of the downstream GLM.

## 3. Actual SPM motion regressors

All four SPM realignment files were present, each with 832 rows and six columns; every value was finite. The QC code computes Power FD as:

`FD_t = |Δx| + |Δy| + |Δz| + 50(|Δr_x| + |Δr_y| + |Δr_z|)`

where translations are in mm and rotations in radians. FD therefore has 831 adjacent-volume differences per run.

| Run | Mean FD (mm) | Frames >0.5 mm | Frames >1.0 mm |
|---:|---:|---:|---:|
| 1 | 0.21695 | 4 | 0 |
| 2 | 0.20716 | 7 | 0 |
| 3 | 0.19861 | 3 | 0 |
| 4 | 0.21384 | 2 | 0 |

All four motion files have individual SHA-256 values recorded in the workflow's `preprocessing-qc.json` artifact. The artifact also includes per-run maximum translations/rotations and FD medians/maxima. No raw BOLD payloads were committed to Git.

## 4. Event-design plus actual motion screen

The outcome-blind audit `IR12-DESIGN-WITH-MOTION-SUB-03-001` evaluated all eight expected designs (four runs × two microtime settings). Each matrix contained 62 columns: 56 event/design columns plus the six actual SPM motion regressors.

- Designs evaluated: **8/8**
- Rank failures: **0**
- Condition number: minimum **161.13**, median **210.56**, maximum **330.04**
- Errors: **none**
- Status: **PASS_SCREEN**

This establishes one-subject design feasibility with actual motion regressors. It does not establish that the condition numbers are negligible, that the final model is stable under every planned contrast, or that cohort-wide designs will pass.

## 5. Motion-handling decision for the next protocol revision

The two completed pilots (sub-01 and sub-03) are feasibility evidence, not a valid basis for tuning thresholds to observed participant outcomes. The following transparent policy is the recommended operational default to carry into the cohort protocol; it must be versioned and frozen before any neural outcome inspection:

1. **Primary model:** include the six SPM realignment parameters as nuisance regressors in every run; retain all otherwise eligible volumes. Do not exclude a participant solely because of the pilot FD counts.
2. **Prespecified sensitivity:** create a separate motion-censored sensitivity model using Power FD >0.5 mm as the flag threshold, expanding each flagged time point by one adjacent volume before and one after where available. Represent flagged volumes with run-specific censor/spike regressors rather than silently deleting rows. Recompute design rank and conditioning after adding these regressors.
3. **Descriptive high-motion reporting:** report counts at >0.5 mm and >1.0 mm per run and participant. The >1.0-mm count is descriptive, not an independently validated exclusion rule.
4. **No outcome-guided tuning:** do not change the thresholds, expansion window, or participant eligibility after inspecting betas, decoding, RSA, or group effects. Report primary and sensitivity results together, including the number of censored volumes and any resulting loss of estimability.
5. **No participant-level FD exclusion threshold is established here.** Any participant-level exclusion rule must be justified from the source paper/protocol and applied outcome-blind across the full eligible cohort.

**Important:** this is a proposed operational policy, not a claim that the full IR1.2 preregistration is frozen. G6 remains open until the paper's motion-based exclusion rule is reconciled, the policy is incorporated into a versioned protocol, and the same QC/design screen is run for every participant in the primary cohort.

## 6. Scope and next gate

The second-subject pilot is successful. Together with the sub-01 pilot, it supports the feasibility of the SPM12/Octave pipeline and the actual-motion design-screen implementation. It does **not** authorize cohort neural analysis. The next valid gate is to execute the same outcome-blind preprocessing/QC/design screen for the remaining geometry-eligible primary participants (subject to the four already documented geometry exclusions), reconcile the source-paper motion exclusion rule, and freeze the complete protocol before outcome analysis.

**Permitted conclusion:** sub-03 passed preprocessing integrity QC and an eight-design screen with actual SPM motion regressors.  
**Not permitted:** claiming cohort-wide preprocessing validation, confirmatory neural evidence, independent replication, or evidence for/against any consciousness hypothesis.
