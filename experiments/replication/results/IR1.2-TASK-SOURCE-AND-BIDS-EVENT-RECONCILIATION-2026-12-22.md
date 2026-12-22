# IR1.2 task-source and BIDS event reconciliation

**Dataset snapshot:** OpenNeuro ds005684 v1.0.1  
**Pinned commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Source archive commit:** [cff5ba2](https://github.com/modarresi1913/The-Architecture-of-Mind/commit/cff5ba2)  
**Retrieval workflow:** [51045756707](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51045756707)

## Retrieved task scenarios

| File | SHA-256 |
|---|---|
| `task_0212_block1_CB1.sce` | `b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f` |
| `task_0212_block1_CB2.sce` | `e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0` |

Both are archived unmodified under `experiments/replication/reference/ds005684-v1.0.1/task/`. The GitHub Actions retrieval log confirms that all four source files (two MATLAB files and two task scenarios) passed their SHA-256 checks before archival.

CB1 and CB2 share the same trial timing and sequence arrays. Their meaningful difference is the counterbalanced mapping of circle/square fixation symbols to Report versus No_Report, plus scenario/block labels.

## Trial structure recovered

The task code sets `n_trial=82`. Trial 1 is an unscored reference-color trial: color 9, `report=9999`, onset pulse 31. The remaining 81 trials are scored. CB1 has 41 Report and 40 No_Report trials.

The task scenario defines:

- Target color: 300 ms.
- Post-color fixation: 1,000 ms.
- Evaluation/decision loop: up to 4,000 ms.
- ISI: 2,000 ms.
- After-evaluation reminder: 300 ms.

It records separate timing values for:
- evaluation screen onset: `ep_eval`;
- first cursor movement: `ep_sel_s`;
- final selection/response: `ep_sel_sr`;
- reminder onset: `ep_afeval`;
- ISI and ITI.

## BIDS event reconciliation

The pinned BIDS events file for sub-01, session/run 01 contains 81 `Stim` rows and 81 `Eval` rows. Each pair matches on color, report condition, and score.

For this run, the paired `Eval - Stim` interval is:

| Statistic | Seconds |
|---|---:|
| Minimum | 7.323949 |
| Median | 7.340678 |
| Maximum | 7.400098 |

The task's fixed-duration components sum to 0.3 + 1.0 + 4.0 + 2.0 = 7.3 s. The observed BIDS interval is therefore consistent with `Eval` marking the after-evaluation reminder (`trial_AfEval`), not the onset of the rating/judgment screen. The small excess and variability are consistent with actual task/pulse timing.

The task code tracks `ep_eval`, `ep_sel_s`, and `ep_sel_sr` separately, but these participant-specific timings are not included in the BIDS events.tsv. BIDS `Eval` includes the response score, but not the timing of the judgment screen or the participant's cursor movement/final selection.

## Implication for the independent event model

The current IR1.2 event builder treats:
- BIDS `Stim` as the target-color event;
- BIDS `Eval` as the after-evaluation reminder;
- the decision period as a per-trial boxcar from `Stim+1.3 s` to `Eval-2.0 s`.

This is supported by the task timing: the target lasts 0.3 s, post-color fixation lasts 1 s, the evaluation/decision window is capped at 4 s, and the ISI lasts 2 s. It is an independent approximation of the source model's separate `s_Judge` and `r_Slected` regressors. The exact selection onset cannot be reconstructed from BIDS alone.

The source configuration defines 40 conditions: 18 target-color, 18 reminder-color, 2 Judge, and 2 Selected conditions across Report/No_Report. It also loads contrast names and weights from the external `regressors.xlsm` workbook. The workbook, `Behavior.mat`, and `Cond.mat` are absent from the pinned public snapshot. The exact original GLM and contrast matrix are therefore not reproducible from the public dataset files currently available.

## Status

- Task scenarios retrieved and hash-verified: **PASS**.
- 82-trial structure and counterbalanced mapping reconciled: **PASS**.
- BIDS Stim/Eval event semantics: **SUPPORTED; Eval is the reminder**.
- Participant-specific Judge/selection onsets in BIDS: **UNAVAILABLE**.
- Exact original first-level GLM/contrasts: **UNRECONSTRUCTABLE without missing behavior/condition/workbook files**.
- No neural outcomes accessed.
