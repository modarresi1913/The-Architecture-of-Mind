# Independent Neural Reconstruction IR1.1 — Final Report

**Experiment ID:** EXP-DS005684-IR1.1

**Status:** COMPUTED — NULL RESULT. Statistical procedures executed as prespecified (with the documented deviations below). This is NOT an independent replication: one analyst, one environment (see Section 9). No claim of reproduction of the missing original analysis is made.

**Execution:** started 2026-12-18T07:02:25Z, completed 2026-12-18T14:51:36Z (7h49m wall time; single process, PID 1581). 35/35 participants, 140/140 BOLD files, 0 failures, 0 exclusions.

**Protocol:** `experiments/protocols/ds005684-independent-reconstruction-IR1.1.md` (prespecified 2026-12-17, frozen before any neural outcome was examined). Protocol addendum documenting execution-time deviations D1–D3 was appended AFTER the run completed (see Section 8).

## 1. Primary results — decoding (A2)

Chance level 1/9 = 0.1111. One-sample t-tests across n=35 participants; Holm-Bonferroni over the prespecified 3-test family {A2_Report, A2_No_Report, A2_Report_minus_No_Report}.

| Test | n | Mean acc | SD | 95% CI of mean | t | p raw (t) | p Wilcoxon | Cohen's d | p Holm | Significant (Holm α=.05) |
|---|---|---|---|---|---|---|---|---|---|---|
| Report vs chance | 35 | 0.1024 | 0.0342 | [0.0906, 0.1141] | -1.510 | 0.1402 | 0.4659 | -0.255 | 0.3127 | **no** |
| No_Report vs chance | 35 | 0.0976 | 0.0478 | [0.0812, 0.1140] | -1.669 | 0.1042 | 0.1361 | -0.282 | 0.3127 | **no** |
| Report − No_Report vs 0 | 35 | 0.0048 | 0.0658 | [-0.0179, 0.0274] | 0.428 | 0.6714 | 0.4029 | 0.072 | 0.6714 | **no** |

**Outcome: NULL RESULT on all three tests.** Mean accuracies sit at or slightly below chance for both conditions; the 95 percent CIs include chance; the Report vs No_Report difference is near zero (d = 0.072).

Per-participant above-chance counts: Report 7/35, No_Report 6/35. Individual permutation p<0.05: Report 1/35 (sub-20, p=0.00 floor), No_Report 2/35 (sub-18 p=0.02, sub-19 p=0.04). Expected false positives at α=.05 across 70 tests ≈ 3.5 — observed count is consistent with chance. No participant-level signal claim is made.

**Permutation p resolution:** N_PERM=50 (deviation D1) — p values are multiples of 1/50 = 0.02; a p of exactly 0 must be read as p < 0.02. This resolution floor is itself a limitation: genuinely strong single-participant effects could not be resolved below 0.02.

## 2. Report vs No_Report (separate reporting, as required)

- **Report:** mean 0.1024 (CI 0.0906–0.1141), p_holm 0.3127 — null.
- **No_Report:** mean 0.0976 (CI 0.0812–0.1140), p_holm 0.3127 — null.
- **Difference:** mean 0.0048 (CI -0.0179–0.0274), p_holm 0.6714 — null.

The data provide no evidence that reported and unreported color-stimulus trials differ in decodable color information under this pipeline. This does NOT establish that they are identical, nor anything about access/report dissociation (Section 6).

## 3. RSA (A3) — EXPLORATORY

Protocol section 7 prescribes Spearman ρ between neural and behavioral DSMs (36 off-diagonal pairs), group-tested via one-sample t on Fisher-z values. **Deviation D2 applies:** the behavioral DSM is a circular hue-distance proxy, not the candidate behavioral reconstruction. Results are therefore doubly exploratory and carry no confirmatory weight.

| Condition | n | mean ρ (Fisher-z back-transformed) | t (Fisher-z) | p raw |
|---|---|---|---|---|
| Report | 35 | -0.1048 | -6.996 | 4.52e-08 |
| No_Report | 35 | 0.0076 | 0.462 | 6.47e-01 |

The Report RSA is significantly **negative** (mean ρ = -0.105): neural dissimilarity slightly *decreases* with hue distance under this proxy. This is the opposite of the classical representation-similarity prediction. Candidate explanations include low-level pipeline properties (e.g., overlapping HRF responses of temporally adjacent trials of nearby hues), properties of the hue-distance proxy DSM itself (deviation D2), and genuine low-level stimulus structure; the present evidence does not distinguish between these candidates, and none is established. It must NOT be read as evidence for or against structured color representation, phenomenal or otherwise.

## 4. Sensitivity analysis — affine-mismatch participants (EXPLORATORY)

4/35 participants (sub-02, sub-06, sub-13, sub-19) have cross-run affine differences (max element differences 3.7–15.8, i.e. up to several voxels of possible misalignment). Because cross-run folds share voxel indices, their decoding is potentially degraded. The prespecified analysis includes them (0 exclusions, as prespecified). The following descriptive recomputation excluding them is post-hoc and carries no confirmatory weight:

| Test (excluding 4 mismatch participants) | n | Mean | t | p raw | Cohen's d | 95% CI |
|---|---|---|---|---|---|---|
| Report vs chance | 31 | 0.1039 | -1.313 | 0.1992 | -0.236 | [0.0928, 0.1151] |
| No_Report vs chance | 31 | 0.0932 | -2.212 | 0.0347 | -0.397 | [0.0766, 0.1097] |
| Report − No_Report vs 0 | 31 | 0.0108 | 1.022 | 0.3148 | 0.184 | [-0.0107, 0.0322] |

Excluding the mismatch participants does not change the conclusion: still null on all three tests (No_Report t is nominally negative, p=0.035 — below-chance, not evidence of absence of information).

## 5. IR1.0 vs IR1.1 comparison

| | IR1.0 (frozen exploratory baseline) | IR1.1 (this run) |
|---|---|---|
| n participants | 35 | 35 |
| Conditions | all Stim POOLED | Report / No_Report SEPARATE |
| Mean accuracy | 0.1048 (pooled) | Report 0.1024 / No_Report 0.0976 |
| t-test p | 0.2827 | 0.1402 / 0.1042 (Holm 0.3127) |
| Wilcoxon p | 0.8869 | 0.4659 / 0.1361 |
| HRF | Gaussian kernel (deviation from protocol) | canonical double-gamma |
| Mask | first-run mask reused | common intersection mask, affines checked |
| Holm | family size 1 (incorrect) | family size 3 (correct) |
| Conclusion | NULL | NULL |

Both are independent reconstructions by the same analyst with different pipelines. Their convergent null outcomes are consistent but do not constitute independent replication. The missing original analysis remains **NOT REPRODUCED**.

## 6. Interpretation — what this result permits and forbids

**Permitted claims (and only these):**

- Under this specific pipeline (double-gamma HRF, native space, no motion regressors, no smoothing, fold-local CV, multinomial logistic regression, L2 C=1.0), BOLD multivariate patterns during Report and No_Report color-stimulus trials in ds005684 do not decode color identity above the 1/9 chance level (Holm-corrected α=.05, n=35).
- The Report vs No_Report decoding difference is not distinguishable from zero.

**Not permitted:**

- "Color information is absent from the brain" — a null result constrains only what THIS pipeline can extract; absence of evidence is not evidence of absence.
- Any claim about phenomenal consciousness, qualitative character, subject unity, or the hypotheses of The Architecture of Mind (protocol section 12 interpretation firewall).
- "Access without phenomenal consciousness" or "phenomenal consciousness without report" inferences from this null — the null cannot adjudicate E1/E2/E3, which remain OPEN.
- Any reproduction claim regarding the missing original neural analysis (BZ-248 remains PROVISIONAL / NOT REPRODUCED).

## 7. Data integrity and execution audit

- Input manifest: 140/140 BOLD files SHA-256-verified against the frozen event-audit verification manifest before analysis (input-manifest.csv, all match=True).
- Event audit: 5670 Report + 5670 No_Report Stim events across 140 runs; sentinels (9000/9999) confined to Eval rows; 0 invalid Stim onsets (event-audit.json).
- Spatial validation: 31/35 participants fully consistent affines; 4 with documented mismatches (spatial-validation.json).
- All 35 participants completed with status OK; 0 data loss, 0 exclusions; affine-mismatch warnings logged for sub-02/06/13/19 as pre-documented.
- Design matrices: full column rank (rank 10/10) recorded per participant (per-subject-results.csv, design_rank=10).
- Total per-participant compute: 422–1431 s (mean 786 s).

## 8. Deviations from the frozen protocol (transparency register)

| ID | Component | Protocol text | As executed | Status | Justification / effect |
|---|---|---|---|---|---|
| D1 | Permutations | 200 per participant per condition | 50 | DEVIATION, documented at launch (not an interim decision) | Compute feasibility (est. >24h at 200; run already took ~7.8h at 50). p-resolution floor 0.02. Recorded in implementation at line 37 and environment-lock before any outcome was known. |
| D2 | Behavioral DSM | candidate behavioral reconstruction | circular hue distance proxy | DEVIATION, implementation placeholder (TODO) | RSA becomes exploratory-proxy; decoding (A2) unaffected. |
| D3 | Mask | per-run masks for ALL participants | common intersection mask per participant | DEVIATION, engineering necessity | Cross-run CV folds require one shared feature space; per-run masks cannot support cross-run decoding. Intersection is ≥92% of individual masks (log: e.g. 120110 common vs 130406–130410 individual). For the 4 affine-mismatch participants the intersection still assumes voxel-index correspondence — addressed by sensitivity analysis (Section 4), not corrected. |

These deviations were appended to the protocol as a dated addendum AFTER run completion. No parameter, threshold, statistical method, or selection criterion was changed at any point during or after execution based on results.

## 9. Independent reproduction status

**NOT COMPLETED.** The second execution was performed by the same analyst in the same sandbox environment. Per the honesty requirements, a same-analyst rerun is NOT claimed as independent replication. What exists: (a) frozen IR1.0 baseline (different pipeline, same analyst); (b) IR1.1 prespecified corrected analysis; (c) 21-passing scientific test suite including seed-reproducibility checks. A genuinely independent replication requires an independent analyst or at minimum an independent environment executing the frozen protocol from a clean checkout — flagged as an unresolved gate.

## 10. Canonical BIDS validation status

Unchanged from prior audit: structural checks and BIDS path-pattern checks PASS; canonical BIDS validator was NOT RUN (BLOCKED in sandbox). Python path-pattern checking is NOT equivalent to canonical BIDS validation.

## 11. Remaining limitations

1. No motion regressors (FSL/MCFLIRT unavailable) — motion-confounded signal cannot be excluded.
2. No slice-timing correction; TR=1s makes this modest but nonzero.
3. Native space without normalization — no cross-participant anatomical alignment beyond voxel-grid assumption.
4. Permutation count 50 (D1) — group-level inference relies on the t-test; per-participant p floors at 0.02.
5. RSA behavioral term is a hue-distance proxy (D2).
6. 4/35 participants with affine mismatches analyzed under the intersection mask (D3); sensitivity analysis indicates no conclusion change but misalignment cannot be fully excluded.
7. Single analyst, single environment (Section 9).
8. The original paper's neural analysis remains missing/unreproducible; nothing here rehabilitates or refutes it.

## 12. Per-participant results (all 35, status OK)

| Participant | Common-mask voxels | Report acc | Report p | No_Report acc | No_Report p | RSA ρ (Report) | RSA ρ (No_Report) | Elapsed s |
|---|---|---|---|---|---|---|---|---|
| sub-01 | 122592 | 0.1389 | 0.2600 | 0.0278 | 1.0000 | -0.0239 | -0.0359 | 851 |
| sub-02 | 119020 | 0.1111 | 0.6600 | 0.1111 | 0.5800 | 0.0311 | -0.1531 | 1131 |
| sub-03 | 123802 | 0.0833 | 0.9200 | 0.0833 | 0.7400 | -0.0335 | 0.0143 | 749 |
| sub-04 | 123905 | 0.1111 | 0.5200 | 0.1111 | 0.5600 | -0.0909 | 0.0550 | 1227 |
| sub-05 | 122939 | 0.0833 | 0.7800 | 0.0833 | 0.9000 | -0.0120 | -0.0789 | 866 |
| sub-06 | 121897 | 0.0556 | 0.9600 | 0.0833 | 0.7800 | -0.0598 | -0.0909 | 1238 |
| sub-07 | 123838 | 0.1111 | 0.5000 | 0.1111 | 0.5800 | -0.2057 | 0.0478 | 837 |
| sub-08 | 125426 | 0.0833 | 0.9000 | 0.1111 | 0.6400 | -0.1913 | -0.0861 | 694 |
| sub-09 | 123202 | 0.1389 | 0.4600 | 0.1111 | 0.6000 | -0.0717 | -0.0574 | 702 |
| sub-10 | 125796 | 0.0833 | 0.8000 | 0.1111 | 0.6000 | -0.1794 | 0.0120 | 824 |
| sub-11 | 122416 | 0.1111 | 0.6200 | 0.0833 | 0.9200 | -0.1196 | -0.0359 | 592 |
| sub-12 | 125366 | 0.0833 | 0.8400 | 0.0833 | 0.8200 | -0.1052 | 0.1148 | 521 |
| sub-13 | 118772 | 0.1667 | 0.2600 | 0.1111 | 0.5000 | 0.0957 | -0.0598 | 644 |
| sub-14 | 123977 | 0.0833 | 0.8400 | 0.0278 | 1.0000 | -0.2057 | 0.1291 | 490 |
| sub-15 | 124712 | 0.1111 | 0.7000 | 0.0833 | 0.7200 | -0.0981 | 0.0885 | 689 |
| sub-16 | 122279 | 0.0833 | 0.8400 | 0.0278 | 0.9600 | -0.1578 | 0.0143 | 1007 |
| sub-17 | 123105 | 0.1389 | 0.5600 | 0.1111 | 0.4400 | -0.1459 | 0.1004 | 450 |
| sub-18 | 123745 | 0.0833 | 0.8600 | 0.1944 | 0.0200 | -0.0526 | 0.0502 | 722 |
| sub-19 | 120110 | 0.0278 | 0.9600 | 0.2222 | 0.0400 | -0.1100 | 0.1028 | 1431 |
| sub-20 | 122379 | 0.1944 | 0.0000 | 0.0000 | 1.0000 | -0.2057 | -0.1244 | 959 |
| sub-21 | 123380 | 0.1111 | 0.7600 | 0.1111 | 0.5600 | -0.1076 | -0.0741 | 681 |
| sub-22 | 123847 | 0.1111 | 0.6000 | 0.0833 | 0.8800 | -0.1507 | 0.1196 | 998 |
| sub-23 | 124870 | 0.0833 | 0.8600 | 0.1667 | 0.1800 | -0.1291 | -0.0167 | 859 |
| sub-24 | 123599 | 0.0833 | 0.7400 | 0.1667 | 0.1400 | -0.1674 | 0.1148 | 655 |
| sub-25 | 123385 | 0.0833 | 0.7800 | 0.0556 | 0.9000 | 0.0407 | 0.0096 | 961 |
| sub-26 | 124556 | 0.1667 | 0.0800 | 0.1389 | 0.3200 | -0.2368 | -0.0191 | 942 |
| sub-27 | 123394 | 0.1111 | 0.5600 | 0.0833 | 0.7000 | 0.0765 | 0.0909 | 803 |
| sub-28 | 122544 | 0.0833 | 0.7800 | 0.1111 | 0.7000 | -0.1602 | -0.0120 | 423 |
| sub-29 | 125066 | 0.0556 | 0.9800 | 0.0833 | 0.8400 | -0.2033 | 0.1770 | 598 |
| sub-30 | 125181 | 0.1111 | 0.4800 | 0.0278 | 0.9800 | -0.1052 | -0.0215 | 549 |
| sub-31 | 121109 | 0.0833 | 0.9800 | 0.0833 | 0.9200 | -0.0957 | -0.0741 | 580 |
| sub-32 | 118420 | 0.1111 | 0.6400 | 0.1667 | 0.1800 | -0.2583 | 0.0646 | 570 |
| sub-33 | 122665 | 0.1111 | 0.6800 | 0.0556 | 0.9400 | -0.0024 | 0.2200 | 1089 |
| sub-34 | 122510 | 0.1389 | 0.3200 | 0.1111 | 0.6800 | -0.0598 | -0.1578 | 712 |
| sub-35 | 125521 | 0.0556 | 0.9800 | 0.0833 | 0.8200 | -0.1411 | -0.1650 | 454 |

## 13. Traceability

- Implementation: `experiments/replication/ds005684_independent_reconstruction_ir1_1.py`
- Tests: `experiments/replication/test_ds005684_ir1_1.py` (21/21 PASS)
- Outputs (this directory): event-audit.json, spatial-validation.json, input-manifest.csv, per-subject-results.csv, group-results.json, supplementary-stats.json/.md, analysis-log.txt, environment-lock.txt, interim-preliminary-18of35.md, SHA256SUMS
- Group statistics were independently recomputed from per-subject CSV and matched group-results.json (verification check V8).
- Execution command: `python3 experiments/replication/ds005684_independent_reconstruction_ir1_1.py` (single uninterrupted process, PID 1581, no manual editing of outputs).

## 14. Post-audit corrections (2026-12-18, audit of commit 3db2bb5)

An independent methodological audit of this commit found and corrected the following, with **zero changes to any numeric result**:

1. **Mask metadata corrected.** `group-results.json` previously described the executed strategy as "per-run 40th percentile threshold" / "per-run mask" with `mask_reuse=false`. The executed strategy was: per-run 40th-percentile masks computed, then INTERSECTED; ONE common intersection mask per participant applied to all 4 runs (protocol addendum D3). Metadata fields now state this explicitly; original values preserved in `post_audit_corrections.original_values`.
2. **Four participants' decoding results declared CONDITIONAL.** For sub-02, sub-06, sub-13, sub-19 the cross-run voxel-index correspondence is geometrically INVALID: measured displacement between run 1 and the mismatched runs averages 5.3–11.8 mm (1.6–3.7 voxels, voxel size 3.2 mm), with 82–100% of brain-region locations displaced by more than one voxel. Their per-participant accuracies are retained in the prespecified n=35 analysis but must be read as conditional; the prespecified sensitivity analysis excluding them is the robustness check (conclusion unchanged: null on all three tests).
3. **Test-suite claim decomposed.** "21/21 tests pass" is true as stated, but decomposes into ~9 scientifically substantive tests, 2 weak-scientific tests, 2 tautological tests (one hardcoded-list check, one literal `assert True`), and 8 structural/presence checks. See `ir1.1-methodological-audit.md` Section 5.
4. **STIM_DURATION finding.** All 11,340 Stim events carry duration=0 in the dataset; the implementation modeled stimuli as 3.5-s boxed events. This is an undocumented modeling assumption (uniform across colors and conditions; no documented source in dataset metadata).
5. **Permutation p=0 floor.** sub-20 Report p=0.00 is reported as p < 0.02 (resolution 1/50).

Full details: `ir1.1-methodological-audit.md` in this directory.
