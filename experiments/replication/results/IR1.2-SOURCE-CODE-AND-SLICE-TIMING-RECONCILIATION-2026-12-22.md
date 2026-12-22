# IR1.2 source-code and slice-timing reconciliation

**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned dataset commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**SPM behavior checked against:** SPM12 r7771  
**Date:** 2026-12-22

## Retrieved author files

The exact `code/fmri_analysis` directory was retrieved from the pinned OpenNeuro snapshot via Git-annex's public `s3-PUBLIC` remote. GitHub Actions run [51044386917](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51044386917) preserved the dereferenced source files in artifact `ds005684-v1.0.1-original-fmri-analysis-code` (artifact SHA-256 `f977f5253a8332bb0b1097c89329df4420f0ea79890dbe5fedffd979cfec4558`).

| File | SHA-256 |
|---|---|
| `job_preprocess_ColSim_verXXXX.m` | `a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c` |
| `set_general_info_ColSim.m` | `79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c` |

## Preprocessing settings recovered

The source config/script specifies:

- TR 1.0 s; 45 slices; 862 volumes; discard volumes 1–30.
- Realignment quality 0.9, separation 4 mm, estimation FWHM 5 mm, register-to-mean enabled; reslice interpolation 4.
- Slice timing correction after realignment.
- T1-to-mean-EPI coregistration by NMI, separation [4 2].
- Six-tissue SPM segmentation, MNI normalization.
- EPI output grid 2 mm; T1 output grid 1 mm.
- Gaussian smoothing FWHM [4 4 4] mm.
- Reference slice setting `referenceSlice=1`.

The current IR1.2 preprocessing implementation matches the recovered realignment, coregistration, segmentation, normalization, and smoothing parameters. The slice-timing reference handling required correction as described below.

## Critical slice-timing discrepancy

The source config contains:

`sliceOrder = [1 9 2 10 3 11 4 12 5 13 6 14 7 15 8]`

repeated three times for 45 slices, and `referenceSlice=1`.

The SPM12 r7771 implementation of `spm_slice_timing` chooses between two modes:

1. Slice-index mode only when the sorted input equals the complete permutation 1:45.
2. Otherwise, it treats the input vector as acquisition times in milliseconds, provided values lie within the TR.

The deposited 45-element vector has repeated values 1–15 and is not a permutation of 1:45. Under SPM12 r7771, it therefore enters time-vector mode and is interpreted as 1–15 ms, with reference time 1 ms. That is not the physical timing in the pinned BIDS sidecars.

The BIDS `SliceTiming` values for sub-01 runs 1–4 have 15 unique times spanning 0–915 ms (run 2 max 912.5 ms). Their rank order exactly equals the source's repeated rank pattern:

`[1,9,2,10,3,11,4,12,5,13,6,14,7,15,8] × 3`.

The first image slice is acquired at 0 ms in all four inspected runs. This demonstrates that the source vector is the correct rank pattern but is encoded in the wrong units for SPM12's API.

## IR1.2 corrective decision

IR1.2 will use the true BIDS per-slice acquisition times in milliseconds and use the actual BIDS time of slice 1 as the reference time. For the inspected runs this is 0 ms. This preserves the deposited source's intended `referenceSlice=1` while correcting its rank-as-millisecond ambiguity.

This is **source-informed, BIDS-corrected preprocessing**, not literal reproduction of the deposited source's slice-timing input. The source-literal vector (1–15 ms, reference 1 ms) should be retained only as a forensic sensitivity variant if needed; it must not replace the physical BIDS timing without a clear rationale.

The previous 31-subject cohort run and the in-progress sub-01 rerun used the median slice time (457.5 ms in sub-01 run 1). Those runs remain historical evidence for file integrity and realignment-derived motion summaries, but their derivatives are superseded for downstream neural analysis. A fresh 31-subject run is required with the corrected reference.

## Retrieved task code and BIDS event reconciliation

The two original task scenarios were also retrieved and permanently archived under `experiments/replication/reference/ds005684-v1.0.1/task/` in [commit cff5ba2](https://github.com/modarresi1913/The-Architecture-of-Mind/commit/cff5ba2). They were retrieved in [workflow run 51045756707](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51045756707); all four source-file SHA-256 checks passed.

| Task source | SHA-256 |
|---|---|
| `task_0212_block1_CB1.sce` | `b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f` |
| `task_0212_block1_CB2.sce` | `e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0` |

Both scenarios specify 82 trials per run. Trial 1 is the unscored reference-color trial (color 9, `report=9999`); the remaining 81 trials comprise 41 Report and 40 No_Report trials in CB1. CB1 and CB2 have the same trial timing and sequence arrays; the meaningful difference is the counterbalanced circle/square mapping for Report versus No_Report.

The task code defines a 300-ms target-color display, a 1-s post-color fixation, an evaluation/decision window capped at 4 s, a 2-s ISI, and a 300-ms after-evaluation reminder. It records distinct event timings for the evaluation screen (`ep_eval`), first cursor movement (`ep_sel_s`), final selection/response (`ep_sel_sr`), and reminder (`ep_afeval`).

The pinned BIDS events file for sub-01/run-01 contains 81 `Stim` and 81 `Eval` rows. The paired `Eval - Stim` interval has median 7.340678 s (range 7.323949–7.400098 s), consistent with the task sequence's 0.3-s target + 1.0-s fixation + 4.0-s decision window + 2.0-s ISI. Thus BIDS `Eval` is consistent with the post-evaluation reminder (`trial_AfEval`), not the onset of the rating/judgment screen. The task source tracks `ep_eval` and selection onsets separately, but those participant-specific events are not represented in the BIDS `events.tsv`.

IR1.2's current independent design correctly treats BIDS `Eval` as the reminder and models the rating period as a per-trial boxcar from `Stim+1.3 s` to `Eval-2.0 s`. This approximates the decision period but cannot separate the source model's `s_Judge` and `r_Slected` regressors because the exact selection onset is absent. The design is therefore a transparent independent approximation, not the original 40-condition model.

The original source repository commit for code (version 1.0.0) contains the same four source files (two MATLAB files and two task scenarios); the pinned v1.0.1 snapshot contains no `Behavior.mat`, `Cond.mat`, or `regressors.xlsm`.

## First-level GLM source availability

The recovered config constructs 20 event names per evaluation condition:

- 9 target-color conditions;
- Judge;
- Selected response;
- 9 reminder-color conditions.

With Report and No_Report, this yields 40 condition names. The config also sets `Nnuisance=6`.

Contrast names and weights are loaded from an external workbook:
`Scripts/XXXX/regressors.xlsm`, sheet `reg 20220126`, ranges C3:AP75 and B3:B75. This workbook is not in the pinned dataset's `code/fmri_analysis` directory. The directory contains only the two retrieved MATLAB files; no separate first-level GLM estimation script was found there.

Consequently, the exact original contrast matrix and exact first-level model cannot currently be reconstructed from deposited code alone. IR1.2's 56-column condition-level design is an independent proposal, not the authors' original 40-condition configuration. Any GLM implemented without the workbook must be labelled an independent reconstruction and must not claim exact reproduction of the authors' contrasts.

## Status

- Author preprocessing/config files: **RETRIEVED AND HASHED**.
- BIDS-vs-source slice-timing discrepancy: **IDENTIFIED**.
- Corrected BIDS reference-slice implementation: **COMMITTED WITH REGRESSION TESTS**.
- Full corrected 31-subject preprocessing: **PENDING NEW COHORT RUN**.
- Original contrast workbook / exact first-level contrasts: **UNAVAILABLE IN PINNED DATASET SNAPSHOT**.
- Neural outcomes: **NOT ACCESSED**.
