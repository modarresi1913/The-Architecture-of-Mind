# IR1.2 Synthetic Preflight — First Adversarial Test Layer

**Record ID:** `IR12-SYNTH-PREFLIGHT-001`
**Date:** 2026-12-20
**Status:** Synthetic primitives implemented; CI result recorded separately. No participant-level data or neural outcomes were loaded.
**Scope:** Timing/discard behavior, LSS design construction, run-group separation, train-only feature selection/scaling, and synthetic signal/null controls.

## Why this is the next step

IR1.1 contains documented defects that invalidate a clean confirmatory interpretation: hard-coded 3.5 s event duration, all-run common masking, four participants with affine mismatch, and a permutation scheme whose exchangeability was not established. IR1.2 must not repeat these choices. Before any outcome analysis, the implementation needs tests that fail when timing, fold separation, or test-data leakage is deliberately mishandled.

## New executable files

- `experiments/replication/ds005684_ir1_2_preflight.py`
- `experiments/replication/test_ds005684_ir1_2_preflight.py`
- `.github/workflows/ds005684-ir1.2-synthetic-preflight.yml`

The tests use only synthetic arrays and do not read ds005684 participant data.

## Test coverage

1. Event regressors are placed on the original run clock; the 30-volume discard is applied once after convolution.
2. An event at 30 s maps to the first retained volume, while a pre-discard event can retain its HRF tail.
3. An event after the discard boundary is not shifted twice.
4. An LSS target/other-event design recovers known coefficients in a noiseless full-rank synthetic case.
5. Invalid LSS target indices are rejected.
6. Cross-validation train/test partitions are disjoint by complete run.
7. A feature carrying signal only in held-out data cannot enter a mask fit exclusively on training data.
8. Training standardization parameters are invariant to held-out distribution shifts.
9. A known synthetic multivariate signal is decoded at high accuracy.
10. A synthetic null does not create an implausibly large decoding score.

## Interpretation boundary

A passing run establishes only that these small helper primitives satisfy their synthetic acceptance tests. It does **not** validate a complete LSS neural pipeline, BOLD preprocessing, spatial registration, task timing provenance, permutation exchangeability, type-I error calibration, power, or the scientific estimand. It does not close IR1.2 G4 or G8 by itself, and it does not authorize outcome analysis.

## Gate disposition after this layer

| Gate | Disposition | Reason |
|---|---|---|
| G1 — Estimand | OPEN | Primary estimand and exclusions still need a signed frozen specification. |
| G2 — Timing provenance | **PASS FOR IR1.2 TIMING (BOUNDED)** | Published source: 300-ms physical display and 0-s fMRI GLM regressor; all BIDS Stim rows encode duration 0; TR=1 s, 862 volumes and one 30-volume discard on the original clock are reconciled. The external contrast workbook remains unavailable, so exact original contrasts are not reproduced. |
| G3 — Geometry | BLOCKED | Full current-snapshot affine/qform/sform and reference-space audit plus resampling validation are not complete. |
| G4 — Fold-local construction | PARTIAL TEST ONLY | Training-only mask/scaler primitives are tested; the full analysis pipeline does not yet exist. |
| G5 — GLM design | PARTIAL TEST ONLY | Synthetic LSS rank/recovery is tested; participant/run design matrices and event overlap are not audited. |
| G6 — Preprocessing | OPEN | Complete preprocessing/QC specification and tool availability remain unresolved. |
| G7 — Inference | OPEN | Exchangeability and permutation calibration have not been established. |
| G8 — End-to-end tests | PARTIAL TEST ONLY | Ten synthetic primitive tests; no complete end-to-end pipeline test. |
| G9 — Freeze/provenance | OPEN | No preregistration or outcome-blind analysis freeze. |
| G10 — Independent check | OPEN | No independent implementation or clean external rerun. |

## Next hard blockers

1. Complete the participant/run geometry audit: qform/sform, affine, orientation, voxel size, coverage, and a pre-outcome n=31 cohort decision; keep the four geometry-affected participants out of the primary voxelwise cohort unless resampling passes.
2. Extend the event/design screen to the final nuisance model, including event overlap, usable trials by participant/run/condition/color, and full design rank/conditioning.
3. Specify and synthetically validate the complete preprocessing pipeline, including motion handling, slice timing, distortion correction, smoothing, filtering, censoring, and nuisance regressors.
4. Derive a valid exchangeability unit from the actual task randomization; calibrate type-I error and power on synthetic null and known-signal data.
5. Implement the full pipeline only after these decisions are resolved, then freeze code/config/seeds/environment and obtain independent review.

**Decision:** IR1.2 remains BLOCKED. No primary neural outcome analysis is authorized.


## CI execution and defect correction

The first CI attempt ([run 50622410054](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622410054)) exposed an incorrect test expectation: the canonical HRF is zero at lag 0, so an event at the first retained volume correctly has a zero convolved value at that exact sample. The test was corrected to assert the zero-lag value and the positive post-onset response separately. This was a test-fixture defect, not a change to the timing implementation.

The corrected suite passed **10/10 tests** in [GitHub Actions run 50622503306](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622503306). Repository consistency [run 50622503243](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622503243) and ds005684 acquisition safety [run 50622503231](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622503231) also passed on the same code snapshot.

This is still synthetic helper-level evidence only. G2, G3, G5, G6, G7, G9 and G10 remain open/blocked; G4 and G8 are only partially tested. No participant-level outcome analysis was run.
