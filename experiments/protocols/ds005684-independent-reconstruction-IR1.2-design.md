# IR1.2 — Independent Neural Reconstruction: Design and Preflight Protocol

**Protocol ID:** `EXP-DS005684-IR1.2`  
**Status:** DESIGN DRAFT — NOT PREREGISTERED; NO OUTCOME ANALYSIS AUTHORIZED  
**Created:** 2026-12-19  
**Dataset target:** OpenNeuro ds005684, snapshot v1.0.1, pinned source commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Supersedes:** Nothing. IR1.0 and IR1.1 remain immutable historical analyses.  
**Book changes:** None.

> **Critical status:** This document is a design proposal. It is not a frozen preregistration, not evidence that preflight passed, and not authorization to run the primary analysis. No neural outcomes may be inspected to choose among the unresolved alternatives below.

## 1. Purpose and inferential boundary

IR1.2 is intended to test whether multivariate BOLD patterns in ds005684 carry information about the presented color category under a prespecified, cross-run decoding pipeline, separately for Report and No_Report trials.

It is an independent reconstruction, not a reproduction of the paper's original neural pipeline. It cannot by itself establish phenomenal consciousness, the presence or absence of experience, qualitative character, subject unity, or any E1/E2/E3 claim in *The Architecture of Mind*.

A null result means only that this specified pipeline did not detect the prespecified signal at its stated sensitivity. It does not show that the brain contains no color information.

## 2. Primary estimands (proposed)

For each participant and condition:

- **A2-R:** balanced accuracy for decoding the 9 presented color categories from run-level condition beta patterns on held-out runs, training on runs 1–2 and testing on runs 3–4, then reversing the split.
- **A2-NR:** same estimand for No_Report trials.
- **A2-Δ:** within-participant difference A2-R minus A2-NR.

Group estimands are the mean participant-level balanced accuracies and mean paired difference. The participant, not the trial or voxel, is the unit of group inference.

**Primary cohort confirmed by the real-payload audit:** n=31 participants pass within-participant run-grid consistency. Four participants (sub-02, sub-06, sub-13, sub-19) are excluded from direct voxelwise cross-run analysis unless a separately validated spatial resampling procedure is demonstrated before outcome analysis. They may enter a clearly labelled secondary, resampled cohort only if every spatial gate passes. No participant may be excluded based on decoding accuracy. The audit uses a 0.01-mm affine tolerance; the earlier 0.0001-mm threshold falsely flagged sub-12 and sub-35 for sub-micrometre qform/sform rounding differences.

**Chance reference:** 1/9 only if the final test set is class-balanced and the metric is ordinary accuracy. Otherwise use balanced accuracy and derive its null distribution from the prespecified permutation procedure; do not casually label 1/9 as an exact chance threshold.

## 3. Primary model specification — corrected condition-level GLM

IR1.2 now proposes an independent, run-wise condition-level GLM rather than trial-level LSS. The model estimates one target-color beta pattern per color and report condition in each run (18 target regressors per run). This directly supports the prespecified cross-run 9-color decoding estimands and can also support a separately preregistered representational-similarity analysis.

The candidate event model has 56 columns:

- 18 target-color impulses: 9 colors × Report/No_Report;
- 18 post-evaluation reminder-color impulses: 9 colors × Report/No_Report;
- 2 condition-specific rating-window boxcars;
- 2 condition-specific pre-stimulus cue boxcars;
- 1 common post-color fixation boxcar;
- 1 initial reference-color nuisance event;
- 1 intercept and 13 high-pass DCT drift columns (128-s cutoff).

Timing rules:
- target color: BIDS Stim onset, duration 0, matching the published GLM impulse convention;
- reminder color: observed BIDS Eval onset, duration 0;
- rating window: inferred onset Stim + 1.3 s; inferred end Eval − 2.0 s; duration therefore Eval − Stim − 3.3 s;
- Report/No_Report cue: 1-s boxcar from Stim − 1.0 s;
- post-color fixation: 1-s boxcar from Stim + 0.3 s;
- initial reference color: inferred color-9 event 3 s before the first BIDS Stim in each run.

The exact response-selection onset is absent from BIDS. Its screen/decision/motor activity is absorbed into the condition-specific rating-window boxcar; IR1.2 must not claim to reconstruct the original separate Selected impulse regressor. The one delayed reminder event retains its observed timestamp and produces a longer inferred rating window.

**Outcome-blind design screen:** all 140 runs were screened at microtime bins 1 and 8 (16× oversampling), for 280 design matrices. All 280 were full rank; no rank failures occurred. The 56-column normalized condition number ranged from 114.32 to 116.35 (median 115.15). This is a feasibility screen only: six realignment motion regressors were not included and must be added after preprocessing, after which rank and conditioning must be rerun. See [IR1.2 Corrected Event-Design Screen](../replication/results/IR1.2-CORRECTED-EVENT-DESIGN-SCREEN-2026-12-20.md).

The earlier five-column Stim-only LSS screen remains a preliminary diagnostic, not the final model. Do not silently use it as the confirmatory model. The external `regressors.xlsm` contrast workbook remains unavailable, so exact reproduction of the original contrast matrix is not claimed.

## 4. Event timing and duration — primary convention resolved

IR1.1's hard-coded `STIM_DURATION=3.5` seconds is RETIRED and must not be reused. The primary source paper resolves the distinction that was previously ambiguous:

- **Physical target-color display:** 300 ms (Hirao et al., 2025, *Scientific Data* 12:389, Methods, “One-back color similarity judgment task”; [DOI: 10.1038/s41597-025-04511-0](https://doi.org/10.1038/s41597-025-04511-0)).
- **Original fMRI GLM regressor duration:** 0 seconds. The paper states that the 40 time-locked regressors in each run (target colors, evaluation, reminder colors, and responses) each had duration 0; six head-motion parameters were nuisance covariates (Hirao et al., 2025, “Statistical analyses”; [DOI: 10.1038/s41597-025-04511-0](https://doi.org/10.1038/s41597-025-04511-0)).
- **BIDS event duration:** all 11,340 Stim rows across all 140 event TSVs have `duration=0`, confirmed in the pinned v1.0.1 event/design audit.
- **Acquisition clock:** upstream task configuration records TR=1 s, 862 volumes and 30 initial volumes discarded. The first Stim onset in the event TSVs is approximately 35 s. Onsets remain on the original run clock.

These are not contradictory: a 300-ms physical display can be represented by an impulse (duration 0) in the published fMRI GLM. Therefore the IR1.2 primary event model uses **duration 0**, matching the published GLM and BIDS event records. Do not substitute 0.3 s or 3.5 s based on outcome performance. Any alternative duration is exploratory only and must be justified independently.

**Clock rule:** construct regressors on the original run clock, convolve on that clock, then remove the first 30 BOLD samples exactly once. Do not subtract 30 seconds from event onsets and also discard 30 volumes. The pinned event/design audit implements this convention and confirms that the first Stim onsets occur after the discard boundary.

The original external `regressors.xlsm` contrast workbook is not deposited with the dataset. Its absence prevents exact reconstruction of the original contrast matrix, but does not leave the event duration ambiguous and does not prevent a transparently labelled independent LSS reconstruction. Do not claim exact reproduction of the original GLM contrasts.

### 4.1 Outcome-blind 140-run event/design screen (2026-12-20)

The pinned v1.0.1 event-file audit inspected all 140 `events.tsv` files: 22,680 rows, 11,340 Stim, 11,340 Eval, 5,670 Report Stim and 5,670 No_Report Stim. Every Stim row has BIDS `duration=0`. The first Stim onset is approximately 35 s and the last approximately 835 s. Together with the published paper's 300-ms display and 0-s GLM regressor specification, this resolves G2's primary timing convention.

A preliminary five-column candidate LSS screen (target event, pooled other same-condition events, pooled opposite-condition events, intercept, linear drift) used an SPM-like double-gamma impulse HRF at TR=1 s, nearest-TR onset rounding, convolution on the original clock and one 30-volume discard. It evaluated 11,340 candidate target-trial designs: zero rank failures; maximum normalized condition number 3.34677. This is a design-only feasibility screen, not validation of the final LSS/nuisance model. Full details and provenance are in [IR1.2 Event Design Audit](../replication/results/IR1.2-EVENT-DESIGN-AUDIT-2026-12-20.md); the machine-readable summary is [event-design-summary.json](../replication/results/ir1_2_event_design_audit/event-design-summary.json).

### 4.2 Task-event semantic correction (2026-12-20)

**Mandatory correction before any outcome analysis:** the BIDS `timing_type=Eval` timestamp is the post-evaluation reminder-color event, not the onset of the rating screen. The task source and the dataset-wide 140-run reconciliation establish this mapping. The actual rating-screen onset is inferred at `Stim + 1.3 s`; exact response-selection onset is absent from the deposited BIDS events.tsv files. One reminder event (sub-15, run-03, pair 28) is delayed by approximately 1.02 s relative to the nominal offset and must retain its observed timestamp.

The original five-column Stim-only LSS feasibility screen is not a sufficient final nuisance model. The final model must include the reminder events, explicitly specify the inferred rating-screen regressor and its duration convention, and state how the unavailable response-selection onset is handled. See the [IR1.2 Task-Timing Reconciliation addendum](ds005684-IR1.2-task-timing-reconciliation-2026-12-20.md) for source hashes, dataset-wide statistics, and the anomaly record.

## 5. Spatial geometry and masking

### 5.1 Primary cohort
For the 31 participants with matching run geometry:
- verify dimensions, voxel sizes, qform/sform codes and matrices, affine matrices, orientation, and coverage across all four runs;
- reject silent array-index comparisons when voxel-to-world mappings differ;
- retain per-run geometry and mask provenance in machine-readable outputs.

### 5.2 Four geometry-affected participants
For sub-02, sub-06, sub-13, sub-19:
- primary analysis excludes them under the prespecified geometry rule;
- secondary inclusion is permitted only after registration/resampling to a common reference grid;
- record transform estimation, interpolation, reference image, coverage, mask overlap, QC thresholds, and failure criteria;
- validate the full transform/resampling procedure using synthetic images with known translations and rotations;
- report the four-participant sensitivity cohort separately, never pooled silently with the primary cohort.

### 5.3 Mask leakage
The mask must be independent of held-out test data. Preferred options, in order:
1. independent anatomical mask defined without functional outcomes; or
2. training-fold-only functional mask estimated using training runs only and then applied unchanged to held-out runs after verified spatial correspondence.

A mask formed from all four runs is prohibited for the primary cross-validation analysis. Add adversarial tests in which test-run-only voxels carry artificial signal; the pipeline must not select them through mask construction.

### 5.4 Outcome-blind header audit implementation (2026-12-20)

An executable header-only audit is now available at [`ds005684_ir1_2_geometry_audit.py`](../replication/ds005684_ir1_2_geometry_audit.py), with synthetic adversarial tests and a GitHub Actions workflow. It records per-run shape, voxel sizes, datatype, selected affine, orientation, qform/sform matrices and codes, qform–sform disagreement, spatial world-coordinate bounds, TR (with explicit temporal-unit conversion), file size, and SHA-256. It also checks within-participant run-grid consistency and complete 140-run / 35-subject inventory.

**Important correction:** equality of affine matrices *across participants* is not required for the proposed participant-level decoding followed by group inference on scalar metrics. The necessary condition for direct voxelwise comparisons is consistency of the run grids *within each participant*, unless a separately validated within-participant transform is applied. Therefore, the earlier statement that four participants should be excluded merely because their affines differ from the other participants is not a valid exclusion rule. The historical IR1.1 summary reports four within-participant inconsistencies, but the current-snapshot all-run qform/sform audit must be rerun before the IR1.2 cohort is frozen.

The synthetic suite tests cross-participant affine differences, within-participant mismatch, coded qform/sform disagreement, exact session/run inventory, TR consistency, and pinned dataset identity. The real-payload workflow [50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010) audited all 140 BOLD headers from the pinned snapshot. At the 0.01-mm tolerance, 31/35 participants pass and four (sub-02, sub-06, sub-13, sub-19) are blocked by multi-millimetre within-participant grid mismatches. G3 is therefore PASS for the declared primary cohort n=31; the four secondary cases remain blocked pending validated resampling. See the [full-cohort geometry evidence](../replication/results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md).

## 6. Preprocessing specification

Before freeze, specify and lock:
- motion correction and six motion parameters (or an explicit, justified alternative);
- slice-timing correction status and source;
- susceptibility distortion correction status and availability;
- coregistration/normalization decision;
- smoothing kernel (or explicit no-smoothing rationale);
- high-pass filtering and nuisance regressors;
- censoring/scrubbing criteria;
- scaling/standardization fitted on training data only;
- software versions, exact commands, container/environment digest, and deterministic seeds.

The original pipeline's six nuisance regressors and preprocessing steps must be checked against the verified source files and paper. If required source assets (for example, external contrast workbook) are unavailable, record the missing dependency and do not claim a reproduction of the original pipeline.

### 6.1 Source-parameter preprocessing implementation (two-subject pilots)

An outcome-blind SPM12/Octave implementation has now completed two real-subject feasibility pilots:

- [sub-01 execution and QC report](../replication/results/IR1.2-SUB01-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-20.md)
- [sub-03 execution and QC report](../replication/results/IR1.2-SUB03-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-22.md)
- [Volume split and multiband timing validation](../replication/split_ds005684_sub01_for_spm.py)
- [SPM12 preprocessing batch](../replication/spm_preprocess_subject_octave.m)
- [Preprocessing/motion QC](../replication/qc_spm_preprocess_sub01.py)
- [Outcome-blind design-with-motion screen](../replication/audit_ds005684_design_with_motion_sub01.py)
- [GitHub Actions workflow](../../.github/workflows/ds005684-spm12-octave-preprocessing-pilot.yml)
- [sub-01 workflow run](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50652352020)
- [sub-03 workflow run](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50866244783)

Both runs completed successfully using SPM12 r7771 with the official Octave compatibility patch and the pinned ds005684 v1.0.1 source snapshot. Each processed four runs and retained volumes 31–862 (832 volumes/run). The sub-01 and sub-03 QC reports document output integrity, motion estimates, and design-with-motion screens. For sub-03, all 3,328 smoothed-volume payloads were checked, all four six-column motion files passed, and all eight 62-column event-plus-motion designs were full rank (condition number 161.13–330.04; zero rank failures). The sub-01 artifact ID is `17378146776` (ZIP SHA-256 `14a83b50c2f0439682f0e26c0a2d58d649205ec1a88a6b97708150937842a51d`). The sub-03 artifact ID is `17469808800` (ZIP SHA-256 `98b0ca6d62f480394a0defd5695827522c373cdd1a3b9bb5914a7704d09c8a66`).

These are two-subject feasibility pilots only. They do not establish cohort-wide preprocessing validity and do not authorize neural outcome analysis.

#### 6.1.1 Motion handling — proposed operational policy, not yet frozen

The two pilot subjects must not be used to tune a threshold against neural outcomes. Carry the following policy into a dated protocol amendment and freeze it before any outcome inspection:

1. **Primary model:** include the six SPM realignment parameters as nuisance regressors in every run; retain all otherwise eligible volumes. Do not exclude a participant solely because of pilot FD counts.
2. **Sensitivity model:** flag Power FD >0.5 mm and expand each flagged time point by one adjacent volume before and after where available. Represent flagged volumes with run-specific censor/spike regressors rather than silently deleting rows. Recompute design rank and conditioning after adding these regressors.
3. **Reporting:** report per-run and per-participant counts above 0.5 mm and 1.0 mm. The >1.0-mm count is descriptive, not an independently validated exclusion rule.
4. **No outcome-guided tuning:** do not change thresholds, expansion window, or eligibility after inspecting betas, decoding, RSA, or group effects.
5. **Participant exclusion:** no participant-level FD exclusion threshold is established by these pilots. Reconcile the paper's motion-based exclusions with the dataset and target estimand before freezing any such rule.

**G6 remains BLOCKED** until the source-paper motion exclusion rule is reconciled, the policy is frozen in a versioned protocol, and the same preprocessing/QC/design screen is completed for every participant in the primary cohort. See the [sub-03 pilot report](../replication/results/IR1.2-SUB03-SPM12-PREPROCESSING-PILOT-EXECUTION-AND-QC-2026-12-22.md) for run-level evidence and limitations.


### 6.1.2 Retrieved source-code audit and multiband timing correction (2026-12-22)

The exact pinned OpenNeuro v1.0.1 snapshot was queried through Git-annex and both deposited MATLAB files were retrieved from the public `s3-PUBLIC` remote:

- `code/fmri_analysis/job_preprocess_ColSim_verXXXX.m` — SHA-256 `a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c`.
- `code/fmri_analysis/set_general_info_ColSim.m` — SHA-256 `79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c`.
- Retrieval and immutable artifact: [GitHub Actions run 51044386917](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51044386917), artifact `ds005684-v1.0.1-original-fmri-analysis-code`.

The preprocessing script defines realignment, slice timing, T1 coregistration, six-tissue segmentation, normalization, and 4-mm smoothing. The companion configuration sets TR=1 s, 45 slices, 30 discarded volumes, EPI resampling at 2 mm, T1 resampling at 1 mm, and a reference slice index of 1.

**Material source-code issue:** the deposited `sliceOrder` vector is `[1 9 2 10 3 11 4 12 5 13 6 14 7 15 8]` repeated three times. This is the multiband rank pattern, not a permutation of slice indices 1–45. In the pinned SPM12 r7771 implementation, `spm_slice_timing` treats any non-permutation vector as acquisition times in milliseconds. Thus the deposited vector is interpreted as values of only 1–15 ms, with `referenceSlice=1` interpreted as 1 ms. That is inconsistent with the pinned BIDS `SliceTiming` values, which span 0–915 ms.

The BIDS timing arrays' rank order exactly matches the deposited rank pattern for all four sub-01 runs; the first slice is acquired at 0 ms. IR1.2 therefore uses the actual BIDS per-slice acquisition times in milliseconds and references slice 1 at its actual BIDS time (0 ms for the inspected runs). This preserves the source configuration's intended reference slice while correcting the deposited rank-as-time ambiguity. It is **source-informed and BIDS-corrected preprocessing, not literal reproduction of the deposited slice-timing input**. The original source-literal timing should remain documented as a sensitivity/forensic variant, not silently substituted for the physically documented BIDS timing.

The earlier 31-participant cohort run used the median slice acquisition time (457.5 ms for sub-01 run 1) as reference. Its preprocessing-integrity checks and realignment-derived motion summaries remain historical evidence, but it is superseded for source-intent/BIDS-corrected preprocessing and must not feed downstream neural analysis. The currently running sub-01 rerun also uses the previous median-reference implementation and is likewise superseded; its eventual output is not eligible for the corrected cohort.

**First-level source limitation:** `set_general_info_ColSim.m` defines 20 event types per evaluation condition (9 target colors, Judge, Selected, 9 reminder colors), yielding 40 condition names across Report/No_Report, and sets `Nnuisance=6`. It loads contrast names and weights from an external `regressors.xlsm` workbook (sheet `reg 20220126`, ranges C3:AP75 and B3:B75). That workbook and a separate first-level GLM estimation script are not present in the pinned dataset's `code/fmri_analysis` directory. Consequently, the exact original contrast matrix and exact first-level model cannot currently be reconstructed from deposited code alone. IR1.2's 56-column condition-level design remains an independent, explicitly different model; it must not be described as the authors' original GLM.

The corrected preprocessing pipeline now uses the BIDS time for slice 1 as the SPM reference and includes regression tests for that behavior. A fresh 31-participant outcome-blind cohort run is required before any downstream model can use the corrected derivatives.


### 6.1.3 Task-source and BIDS event reconciliation (2026-12-22)

The pinned source dataset contains two task scenarios in addition to the two MATLAB preprocessing/configuration files. Both scenarios define 82 trials per run; trial 1 is an unscored reference-color trial (color 9), followed by 81 scored trials (41 Report, 40 No_Report in CB1). CB1/CB2 counterbalance the circle/square mapping but share the same trial timing.

The task sequence defines a 300-ms target color, 1-s post-color fixation, an evaluation/decision period capped at 4 s, a 2-s ISI, and a 300-ms reminder. The task code separately records the evaluation-screen onset (`ep_eval`), first cursor movement (`ep_sel_s`), final selection (`ep_sel_sr`), and reminder onset (`ep_afeval`).

BIDS `events.tsv` contains 81 `Stim` and 81 `Eval` rows per run. For sub-01/run-01, `Eval-Stim` has median 7.340678 s (range 7.323949–7.400098 s), consistent with the post-evaluation reminder after the 4-s decision window and 2-s ISI. Therefore IR1.2 interprets BIDS `Eval` as the reminder, not the evaluation-screen onset. The separate `ep_eval`, `ep_sel_s`, and `ep_sel_sr` timing values are not present in the BIDS event file.

The independent IR1.2 design uses a per-trial decision-window boxcar from `Stim+1.3 s` to `Eval-2.0 s`. This is transparent and task-informed, but it merges the source configuration's separate `s_Judge` and `r_Slected` regressors because the participant-specific selection onset is unavailable. The exact source GLM remains unreconstructable without the missing `Behavior.mat`, `Cond.mat`, and external `regressors.xlsm` workbook.

## 7. Decoding and validation

- Run-level condition beta patterns are labelled from the verified BIDS Stim color/report mapping, not inferred from filenames.
- Train and test splits are by complete runs; no trial from a held-out run may influence feature selection, scaling, hyperparameter tuning, or model selection.
- Hyperparameters are fixed in advance or tuned only within training data using nested run-aware validation.
- Primary metric: balanced accuracy, with confusion matrix and per-class recall reported.
- Include a simple baseline and a leakage-sensitive negative control.
- Run end-to-end synthetic tests with known signal, pure null, class imbalance, run drift, spatial misalignment, and temporal overlap.
- Test the full analysis pipeline, not merely output shape or file presence.

## 8. Permutation inference

IR1.1's test-label shuffle does not adequately establish exchangeability for the full trial/run design. IR1.2 must not reuse it without a new justification.

Before freeze, specify a null-generating permutation that:
- preserves participant, condition, run, and the relevant class counts;
- respects the trial structure and any temporal/block dependencies;
- reruns all data-dependent pipeline steps that would otherwise leak label information;
- uses the same cross-validation and scoring pipeline as the observed statistic.

**Proposed minimum:** 2,000 valid permutations per participant/condition, using a fixed seed schedule and the plus-one estimator (p=(1+#{T_b\geq T_{obs}})/(B+1)). This is a proposal, not yet validated. The exact exchangeability unit must be justified from the task randomization and design. If valid permutations cannot be defined, use a defensible alternative inferential method and revise this protocol before outcome analysis.

Group inference:
- primary tests: A2-R vs null, A2-NR vs null, and A2-Δ;
- Holm-Bonferroni across exactly this three-test family;
- report unadjusted and adjusted p-values, effect sizes, confidence intervals, participant-level distributions, and all exclusions;
- use paired participant-level inference for A2-Δ;
- prespecify missing-data and failed-run handling;
- assess type-I error and power in simulations before running the real data.

Do not infer a difference between conditions merely because one p-value is significant and the other is not.

## 9. RSA and exploratory analyses

RSA is **exploratory only** in IR1.2 unless the behavioral dissimilarity matrix is independently reconstructed and frozen before neural outcomes are accessed.

The current circular-hue proxy is not a substitute for participant-derived behavioral dissimilarity. If the original behavioral DSM remains unresolved, report no confirmatory RSA. Do not describe a proxy correlation as evidence that the brain represents phenomenal similarity.

Any other analyses (univariate contrasts, alternative classifiers, alternative masks, alternative durations, alternative smoothing) must be labelled exploratory or sensitivity analyses and separated from primary outcomes.

## 10. Exclusions, missingness, and QC

- Participant-level exclusions must be based on prespecified acquisition/QC criteria, not outcome values.
- The four geometry-affected participants are excluded from primary voxel-index analysis unless spatial validation passes.
- The paper's motion-based exclusions must be reconciled with the 35-person dataset and the target estimand; do not assume all 35 are valid for confirmatory inference.
- Report all 35 participants in the flow diagram: included, excluded, reason, and analysis-specific availability.
- Preserve failed runs and QC failures in the output manifest.
- Never replace missing or failed data silently.

## 11. Preflight gates — all required before primary execution

| Gate | Required evidence | Failure action |
|---|---|---|
| G1 Dataset identity | Pinned v1.0.1 snapshot, immutable manifest, all input hashes reverified in clean environment | BLOCK |
| G2 Source/timing | Published display duration (300 ms), GLM regressor duration (0 s), BIDS duration (0 s), TR, and single 30-volume discard convention reconciled; original contrast workbook absence explicitly scoped | PASS FOR IR1.2 TIMING; exact original contrast reproduction remains unavailable |
| G3 Geometry | Full affine/qform/sform audit; primary cohort n=31 defined; four secondary participants excluded pending validated resampling | PASS FOR PRIMARY n=31; SECONDARY FOUR BLOCKED |
| G4 Leakage | Train-only or independent mask; no test-run influence on feature selection/scaling/tuning | BLOCK |
| G5 GLM design | Trial-level design rank/conditioning, event overlap and timing validated; no silent hard-coded assumptions | BLOCK |
| G6 Confounds/preprocessing | Source-paper motion exclusions reconciled; motion policy frozen; preprocessing/QC and actual-motion design screen pass for every primary-cohort participant | BLOCK |
| G7 Statistics | Exchangeability justified; permutation calibration and type-I simulations pass; Holm family locked | BLOCK |
| G8 Software/tests | Reproducible environment; meaningful end-to-end tests pass; no tautological tests; independent code review | BLOCK |
| G9 Preregistration freeze | Protocol, code, config, seeds, environment, manifest, and checksums committed before outcomes | BLOCK |
| G10 Independent rerun plan | Clean-checkout reproduction procedure and independent reviewer identified | Required before REPLICATED status |

**No primary neural run until G1–G9 pass.** G1 now passes for the pinned BOLD/event/source/T1w inputs, and G3 passes for the declared primary cohort n=31 only. The successful sub-01 and sub-03 pilots are feasibility evidence, not cohort clearance; G4–G9 remain open, including G6 pending cohort-wide QC and source-paper motion-rule reconciliation. G10 is required before any claim of independent replication.

## 12. Required test suite

At minimum:
1. synthetic event timing with known onsets/durations and 30-volume discard;
2. HRF convolution and boundary handling;
3. Corrected 56-column condition-level design rank/conditioning and beta recovery, including actual motion regressors;
4. affine mismatch detection, synthetic rigid transform and resampling;
5. mask independence from held-out runs;
6. train-only standardization and feature selection;
7. run-wise class balance and label mapping;
8. permutation exchangeability and plus-one p-value calculation;
9. null type-I error calibration and known-signal power;
10. multiple-comparison correction against hand-calculated examples;
11. missing/corrupt input behavior and manifest verification;
12. full end-to-end synthetic pipeline with deliberately injected leakage.

Tests must fail when the corresponding scientific property is deliberately violated. A test that only checks that a file exists, that output is nonempty, or that a literal assertion passes is not a scientific validity test.

## 13. Immutable outputs required

Before and after execution, preserve:
- pinned dataset version and complete input manifest with SHA-256;
- source-file hashes and line-specific timing evidence;
- protocol and preregistration timestamp;
- environment lock/container digest and exact command;
- preflight report and all test outputs;
- per-participant/run QC and exclusion ledger;
- design matrices or compact reproducible design diagnostics;
- per-trial beta manifest and cross-validation assignments;
- observed statistics, all permutation distributions/seeds, and group inference;
- complete logs, warnings, failures, and sensitivity analyses;
- SHA256SUMS for all outputs.

Raw dataset payloads must not be committed to Git. Store only manifests and permitted derived outputs.

## 14. Stop rules

Stop and do not inspect outcome results if:
- source timing is unresolved;
- geometry is not valid for the declared cohort;
- any held-out run influences masking or feature selection;
- design matrix is rank-deficient or numerically unstable under the prespecified criteria;
- permutation calibration fails;
- data manifest does not match the pinned dataset;
- any primary analysis choice is changed after outcome access.

Any post-freeze change requires a dated amendment, reason, and a new analysis version. If outcomes have already been inspected, the changed analysis is exploratory, not confirmatory.

## 15. What IR1.2 may conclude

A positive result may support only the narrow statement that the specified pipeline detects cross-run information about presented color category in BOLD patterns for the declared cohort and conditions.

A null result may support only the narrow statement that the specified pipeline did not detect such information at its measured sensitivity.

Neither result establishes phenomenal consciousness, the presence/absence of experience, qualitative character, subject unity, or a solution to the hard problem.

## 16. Required review before freeze

Independent reviewers must answer:
1. Is the trial-level estimand identifiable from the available event and BOLD data?
2. Is the primary cohort/exclusion rule defensible and outcome-independent?
3. Is the event-duration choice supported by source evidence?
4. Is the permutation null exchangeable under the actual task randomization?
5. Are all data-dependent operations isolated from held-out runs?
6. Do synthetic tests detect deliberately introduced leakage and spatial/timing errors?
7. Are claims restricted to the estimand and sensitivity of the pipeline?

Only after written review and all G1–G9 evidence exists may this draft be promoted to a frozen preregistration. Until then, status remains **DESIGN DRAFT — DO NOT RUN**.
