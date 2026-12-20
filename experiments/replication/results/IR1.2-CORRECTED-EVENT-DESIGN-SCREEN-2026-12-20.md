# IR1.2 Corrected Event-Design Screen — 2026-12-20

**Status:** PASS_SCREEN — OUTCOME-BLIND DESIGN FEASIBILITY ONLY  
**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned source commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Workflow:** [GitHub Actions run 50629824769](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50629824769)  
**Code:** [`ds005684_ir1_2_corrected_design_audit.py`](../ds005684_ir1_2_corrected_design_audit.py)  
**Tests:** [`test_ds005684_ir1_2_corrected_design_audit.py`](../test_ds005684_ir1_2_corrected_design_audit.py)  
**Permanent evidence:** [committed timing/design artifacts](ds005684_ir1_2_evidence_2026-12-20/timing/)

## 1. Result

The corrected event model was screened against all 140 BIDS event files, with two microtime sampling conventions per run:

| Metric | Result |
|---|---:|
| Participants / runs | 35 / 140 |
| Stim/Eval pairs | 11,340 |
| Design matrices evaluated | 280 |
| Scans per run after one 30-volume discard | 832 |
| Columns per design | 56 |
| Rank-deficient designs | **0** |
| Condition number, minimum | 114.3206 |
| Condition number, median | 115.1524 |
| Condition number, 95th percentile | 116.2260 |
| Condition number, maximum | 116.3475 |

Both microtime bins (1 and 8 at 16x oversampling) produced full-rank matrices in every run. The condition numbers are computed after column normalization. This is evidence that the specified event-only candidate design is numerically full rank under the screening assumptions; it is not proof of statistical power or stable beta estimates after adding actual motion regressors.

## 2. Corrected event semantics

The BIDS event JSON description of `timing_type=Eval` as the rating period is inconsistent with the pinned Presentation task script and observed timestamps. The 140-run timing reconciliation passed in the same workflow:

- 140/140 event files audited.
- 11,340/11,340 Stim/Eval pairs and paired metadata checks passed.
- 11,339 reminder events fall within the nominal 7.3 ± 0.25 s offset.
- One delayed reminder event is retained: sub-15, run-03, pair 28; offset 8.324514 s.
- Overall Stim-to-reminder median: 7.3328135 s; mean: 7.3370914 s; maximum: 8.324514 s.

BIDS `Stim` is the target color. BIDS `Eval` is the post-evaluation reminder color, not the rating-screen onset. The actual rating-screen onset is inferred at Stim + 1.3 s. The exact button-selection onset is absent from the BIDS events.tsv files.

## 3. Candidate 56-column event model

The screen uses an SPM-like double-gamma HRF at 16x microtime resolution (0.0625 s), 832 retained scans, and a 128-s high-pass DCT basis plus intercept.

| Regressor family | Columns | Definition |
|---|---:|---|
| Target color | 18 | BIDS Stim impulses; 9 colors × Report/No_Report |
| Reminder color | 18 | BIDS Eval impulses at observed reminder onsets; 9 colors × Report/No_Report |
| Rating window | 2 | Condition-specific boxcars from Stim + 1.3 s to Eval − 2.0 s |
| Pre-stimulus cue | 2 | Condition-specific 1-s boxcars from Stim − 1.0 s |
| Post-color fixation | 1 | Common 1-s boxcar from Stim + 0.3 s |
| Initial reference color | 1 | Inferred color-9 impulse 3 s before the first BIDS Stim |
| Intercept | 1 | Constant |
| High-pass drift | 13 | DCT basis, 128-s cutoff |
| **Total** | **56** | |

The rating-window duration is derived per trial as:

[
D_{rating}=t_{Eval}-t_{Stim}-3.3\text{ s}
]

The 3.3 s comprises the 300-ms target display, 1-s post-color fixation, and 2-s ISI. The one delayed reminder produces a 5.024514-s rating-window duration and is preserved with its observed onset rather than replaced by a fixed offset.

The exact response-selection event is not available in BIDS. This independent model therefore absorbs screen, decision, and response activity into the rating-window boxcar; it does not claim to reconstruct the original `r_Slected` impulse regressor.

## 4. Important boundaries

- Six realignment motion parameters are **not included** in this event-only screen. They must be added after preprocessing, and the rank/conditioning screen must be rerun with actual motion parameters.
- The SPM high-pass basis here is a screening approximation; exact SPM microtime, filtering, autocorrelation, and design construction must be frozen in the final implementation.
- The initial reference-color event is inferred from the pinned task schedule; its event time is not explicitly present in BIDS.
- The upstream source lists 40 original event-condition labels, but the external `regressors.xlsm` contrast workbook is not deposited. Exact original contrasts cannot be reproduced.
- This screen reads only event TSVs. It does not load NIfTI data, fit a BOLD GLM, inspect neural patterns, decode colors, or calculate an RSA result.
- Full rank does not establish identifiability of the intended neural estimand, sufficient power, or a consciousness claim.

## 5. Decision

The corrected event semantics and candidate event design are now supported by a dataset-wide, outcome-blind screen. The earlier five-column Stim-only LSS screen remains a preliminary diagnostic and is **not** a sufficient final nuisance model.

**IR1.2 remains DESIGN DRAFT — NOT PREREGISTERED.** Before any neural outcome analysis, the project must complete the real preprocessing pilot, append actual motion regressors, run end-to-end synthetic recovery/null/leakage tests, specify the final inferential procedure, and freeze the exact code/configuration before outcomes are inspected.
