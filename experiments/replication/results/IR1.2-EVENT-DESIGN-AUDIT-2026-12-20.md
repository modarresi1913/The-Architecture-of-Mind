# IR1.2 Outcome-Blind Event and Candidate LSS Design Audit

**Audit ID:** `IR12-EVENT-DESIGN-001`  
**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned source commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Executed:** 2026-12-20 in GitHub Actions  
**Workflow:** [run 50623107673](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50623107673)  
**Status:** COMPLETED — outcome-blind event-file and candidate design screen only.

## 1. Scope and data boundary

The workflow fetched the exact pinned public OpenNeuro Git snapshot and read only the 140 BIDS `events.tsv` files. It did not download or read BOLD NIfTI payloads, participant-level neural measurements, decoding results, or behavioral outcomes. It did not fit a model to brain data.

The workflow preserved:
- one SHA-256 for each of the 140 event files;
- one row of per-run counts and design diagnostics;
- an aggregate JSON summary.

The detailed CSV and SHA-256 manifest are attached to the workflow as artifact `ds005684-ir1-2-event-design-audit` (artifact ID `17365030832`).

## 2. Dataset-wide event findings

| Measure | Result |
|---|---:|
| Event files | 140/140 |
| Rows | 22,680 |
| Stim events | 11,340 |
| Eval events | 11,340 |
| Report Stim | 5,670 |
| No_Report Stim | 5,670 |
| Stim duration values across all files | `0` only |
| TR in upstream task configuration | 1 second |
| Volumes per run in upstream task configuration | 862 |
| Initial volumes specified for discard | 30 |
| Retained volumes after one discard | 832 |

Every file contained 162 rows: 81 Stim and 81 Eval events. All Stim events in the BIDS TSV files have `duration=0`. The first Stim onset is approximately 35 seconds and the last approximately 835 seconds in each run.

**Critical distinction:** `duration=0` is the event-file representation. It does not, by itself, establish the physical display duration of the stimulus or prove that the original fMRI GLM used an impulse regressor. The task display duration, BIDS event duration, and upstream GLM model duration remain distinct quantities. Therefore G2 (timing provenance) is now PASS for the primary event-duration and clock convention until the task source and original analysis specification are reconciled.

## 3. Candidate LSS design screen

To test basic design feasibility without looking at outcomes, the audit evaluated 11,340 candidate single-trial design matrices (one per Stim event). For each target trial, the candidate matrix contained:

1. target Stim event;
2. all other Stim events from the same condition, pooled;
3. all Stim events from the opposite condition, pooled;
4. intercept;
5. linear drift.

Candidate event regressors used an SPM-like double-gamma HRF sampled at TR=1 s, with the BIDS onset rounded to the nearest TR. The HRF convolution was performed on the original run clock and the first 30 volumes were removed once after convolution.

| Diagnostic | Result |
|---|---:|
| Candidate target-trial fits | 11,340 |
| Rank-deficient candidate matrices | 0 |
| Maximum column-normalized condition number | 3.34677 |
| Median of per-run maximum condition numbers | 3.34068 |

This is encouraging as a *limited numerical feasibility screen*: under this one candidate impulse-HRF model and this five-column LSS parameterization, no rank failure appeared in the event designs.

It is **not** a validation of the final IR1.2 LSS model. The exact original GLM event duration is not established; fractional-TR microtime modelling was not used; the final nuisance model, motion regressors, high-pass filtering, censoring, and participant-specific design details are not yet locked. The pooled-other-event parameterization must be reviewed against the intended estimand. No BOLD data were used, so no neural effect, decoding performance, or power conclusion follows.

## 4. Timing implication

The first Stim event occurs around 35 seconds, while the upstream task configuration specifies 30 initial volumes at TR=1 s for discard. The event onsets in the BIDS files remain on the original run clock. The correct bookkeeping for this screen was:
- construct event regressors on the original 0–861 s clock;
- convolve on that clock;
- discard the first 30 samples exactly once.

Subtracting 30 seconds from the event onsets *and* discarding the first 30 volumes would double-shift the design and is prohibited. This bookkeeping result does not resolve the physical stimulus duration or original GLM regressor specification.

## 5. Gate disposition

| Gate | Updated disposition | Reason |
|---|---|---|
| G1 — Estimand | OPEN | Primary estimand and group decision rule not frozen. |
| G2 — Timing provenance | **PASS FOR IR1.2 TIMING (BOUNDED)** | The published task source specifies a 300-ms physical display and a 0-s fMRI GLM event regressor; all BIDS Stim rows encode duration 0; TR=1 s, 862 volumes, and one 30-volume discard on the original clock are reconciled. The original contrast workbook remains unavailable, so its exact contrasts are not reproduced. |
| G3 — Geometry | BLOCKED | Current-snapshot affine/qform/sform and reference-space/resampling audit remains incomplete. |
| G4 — Fold-local construction | PARTIAL TEST ONLY | Synthetic train-only primitives exist; full pipeline is not implemented. |
| G5 — GLM design | PARTIAL, PROMISING SCREEN | 11,340 candidate matrices were full rank under the specified five-column approximation; final LSS/nuisance model is not frozen. |
| G6 — Preprocessing | OPEN | Full preprocessing and QC specification remains unresolved. |
| G7 — Inference | OPEN | Exchangeability and calibration remain unresolved. |
| G8 — End-to-end tests | PARTIAL TEST ONLY | Helper tests and design screen are not full end-to-end BOLD tests. |
| G9 — Freeze/provenance | OPEN | No preregistration freeze. |
| G10 — Independent check | OPEN | No independent implementation or clean external rerun. |

## 6. Decision

**IR1.2 remains BLOCKED overall. G2 is PASS FOR IR1.2 TIMING (bounded); all other required gates remain open or blocked. No primary neural outcome analysis is authorized.**

The next highest-value task is to recover and verify the exact task timing and original GLM specification, then run the full participant/run design audit with the final prespecified nuisance model. Only after G2 and G5 are closed should the project proceed to spatial alignment and inference calibration. The current numerical result must not be used to select a duration or pipeline by outcome.
