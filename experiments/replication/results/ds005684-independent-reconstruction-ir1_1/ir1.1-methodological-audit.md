# IR1.1 Methodological Audit

**Audit ID:** AUDIT-IR1.1-001
**Audited commit:** `3db2bb50412408e89599b4349e342a25cc28299e` (branch `research/ds005684-full-neural-validation`)
**Audit date:** 2026-12-18
**Trigger:** external reviewer identified a contradiction between the IR1.1 protocol ("per-run mask"), the implementation (common intersection mask), and the metadata claims in `group-results.json`.
**Audit scope:** line-by-line consistency of implementation, protocol, JSON outputs, CSV, log, and final report; executed-method determination from code and log (not descriptions); geometric validity of voxel-index correspondence; permutation and GLM method review; test-suite decomposition; metadata corrections.
**Audit status labels used below:** VERIFIED = independently confirmed from code/log/source data in this audit; COMPUTED = derived by audit scripts; CONDITIONAL = scientifically limited as stated.

---

## 1. Definitive findings

### F-1. Mask metadata misdescribed the executed method — CONFIRMED, metadata-level, CORRECTED

**Status: VERIFIED (finding) / CORRECTED (metadata)**

The reviewer's finding is confirmed in all three claimed locations:

| Location | Pre-audit claim | Reality |
|---|---|---|
| `group-results.json.mask` | `"per-run 40th percentile threshold"` | see below |
| `group-results.json.mask_reuse` | `False` | ambiguous and misleading in context |
| `group-results.json.preprocessing` | `"...per-run mask..."` | false as written |

**Executed method (determined from code and log, not descriptions):**

- Implementation `ds005684_independent_reconstruction_ir1_1.py`:
  - line 359: `common_mask, affines, n_common, n_individual = compute_common_mask(bold_paths)` — computed ONCE per participant as the **element-wise intersection of the four per-run 40th-percentile masks** (`compute_common_mask`, lines 97–129);
  - line 372: `run_glm_one_run(bold_path, events, mask_flat=common_mask)` — the SAME `common_mask` object is passed for every run 1–4.
- Log `analysis-log.txt`: exactly **35** `Common mask: N voxels (individual: [...])` lines (one per participant, all four individual counts shown) and **0** lines evidencing per-run mask application.
- Therefore: for **all 35 participants**, one common intersection mask per participant was applied to all four runs. Per-run masks were computed and then intersected, never applied individually.
- The protocol's frozen text (Section 4: "IR1.1 uses per-run masks for ALL participants") was therefore NOT implemented as written; the deviation is what protocol addendum D3 documents. The addendum and the final report (Sections 5, 8) described this correctly; `group-results.json` did not. That is the inconsistency the reviewer found.

**Impact on results: none demonstrated and none plausible in direction** — the intersection mask contains ≥ 92% of the individual masks (log: e.g., 120,110 common vs 130,406–130,410 individual); the same mask was applied consistently to train and test folds. This is a metadata error, not a results error. All numeric values are unchanged by the correction.

### F-2. Cross-run geometry is INVALID for 4/35 participants — their results are CONDITIONAL

**Status: VERIFIED (from source NIfTI headers) / CONDITIONAL (results)**

For sub-02, sub-06, sub-13, sub-19 the audit loaded the actual run affines from `/tmp/my-project/ds005684` (cross-checked against the run-1 affines recorded in `spatial-validation.json`, atol 1e-4) and computed the voxel-index displacement field `d(v) = A1[v] − Ak[v]` between run 1 and each mismatched run (script `ir1_1_audit_c_geometry.py`):

| Participant | Run pair | Brain-region mean displacement | Brain-region max | FOV max | % brain locations > 1 voxel (3.2 mm) |
|---|---|---|---|---|---|
| sub-02 | 1 vs 3 | 6.92 mm (2.16 vox) | 13.53 mm | 14.48 mm | 88.8% |
| sub-02 | 1 vs 4 | 11.81 mm (3.69 vox) | 17.33 mm | 18.01 mm | 100% |
| sub-06 | 1 vs 3 | 5.26 mm (1.64 vox) | 10.30 mm | 11.16 mm | 82.3% |
| sub-06 | 1 vs 4 | 5.26 mm (1.64 vox) | 10.30 mm | 11.16 mm | 82.3% |
| sub-13 | 1 vs 4 | 9.74 mm (3.04 vox) | 18.90 mm | 20.13 mm | 96.9% |
| sub-19 | 1 vs 3 | 7.05 mm (2.20 vox) | 13.62 mm | 14.50 mm | 100% |
| sub-19 | 1 vs 4 | 7.05 mm (2.20 vox) | 13.62 mm | 14.50 mm | 100% |

Decomposition: the differences are dominated by **translation** (dt up to 15.8 mm) with small rotation/scale components (|dM|max ≤ 0.2) — i.e., between-session head-position shifts.

**Verdict:** voxel-index correspondence across runs is **geometrically invalid** for these participants (mean displacement 1.6–3.7 voxels). Cross-run decoding folds (train runs 1–2 / test 3–4 and reverse) therefore compare spatially misaligned features for these four participants. Within-run beta estimation is unaffected; the corruption is specific to cross-run generalization — exactly what the decoding design uses.

**Consequence applied:** the four participants' per-participant decoding accuracies (retained in the prespecified n=35 analysis, 0 exclusions, as prespecified) are declared **CONDITIONAL** — they must not be quoted as clean per-participant estimates. The robustness check is the labeled sensitivity analysis excluding them (ir1.1-report.md Section 4): Report 0.1039 (p=0.199), No_Report 0.0932 (p=0.035, below chance), Report−No_Report 0.0108 (p=0.315) — **conclusion unchanged: null on all three tests**. The primary group statistics are NOT modified (audit instruction I).

### F-3. "21/21 tests pass" decomposed — the suite is weaker than the number suggests

**Status: VERIFIED (fresh run in this audit: 21 passed in 3.23 s; evidence `audit-test-evidence.txt`)**

| Category | Count | Tests |
|---|---|---|
| Scientifically substantive (algorithm properties on synthetic data) | 9 | HRF peak/undershoot; design rank; design condition number; perfect-separation recovery; null-data-at-chance; Holm family/monotonic/not-below-raw; permutation calibration |
| Weak-scientific | 2 | `test_same_seed_same_result` (tests NumPy RNG determinism, not the pipeline); `test_hrf_normalized` (implementation property) |
| Tautological (pass by construction, do not inspect the pipeline) | 2 | `test_fold_separation` (asserts two hardcoded lists in the TEST are disjoint — never touches pipeline code or outputs); `test_no_participant_overlap` (literally `assert True` — a no-op) |
| Structural / presence / data-integrity | 8 | event-audit exists + 140 conditions; spatial-validation exists + `mask_reuse_safe=False` flag; manifest exists + 140 rows + all verified |

Missing test categories (requested in the IR1.1 master specification but absent): injected sub-chance/small-effect recovery; invalid-events handling; missing-volume handling; affine-mismatch handling; an assertion of WHICH mask strategy the code uses (its absence is precisely why F-1 went undetected); stick-truncation behavior; end-to-end reproducibility of a full participant result from a fixed seed.

### F-4. STIM_DURATION = 3.5 s is an undocumented modeling assumption

**Status: VERIFIED (from all 140 events.tsv + sidecars)**

- All **11,340** Stim events carry `duration = 0.000` in the dataset (min=max=mean=0.000).
- The implementation hardcodes `STIM_DURATION = 3.5` and ignores the duration column.
- No dataset metadata documents the actual stimulus display duration (checked `events.json` sidecar — standard BIDS description only; `bold.json`; `README`; `CHANGES`; `dataset_description.json`).
- Effect: a uniform modeling choice applied identically to every color and both conditions — it cannot differentially bias Report vs No_Report or one color vs another; it changes the absolute modeled HRF shape (a 3.5-s box vs an instantaneous event) and hence beta scale/smoothing. Recorded as an assumption, not derivable from data.

### F-5. Latent stick-truncation defect in design construction — ZERO events affected on this dataset

**Status: VERIFIED (code defect present; data shows zero impact)**

`build_design` builds the stimulus stick on the truncated timeline (`time_axis = np.arange(30, n_volumes) * TR`), so any event with onset < 30 s would receive zero design weight and any onset in [30, 33.5) a partial box. Audit of all 140 real events.tsv files: **0 Stim events with onset < 30 s; 0 with onset < 33.5 s; earliest first-Stim onset across all runs = 35.02 s** (sub-14 run 1). No event was dropped or truncated in the executed analysis. The defect is latent (matters only if the code is reused on data with early events) and is registered here rather than patched silently (see Section 8).

### F-6. Report-condition RSA negative finding — registered as exploratory proxy finding

**Status: COMPUTED (in main run) / INTERPRETATION BOUNDED (this audit)**

Report RSA vs the hue-distance proxy: mean ρ = −0.105 (Fisher-z t = −7.00, p = 4.5e-08, n = 35). No_Report: ρ = 0.0076 (p = 0.647). Registered interpretation:

- This is an exploratory result against a PROXY behavioral DSM (deviation D2) — it carries no confirmatory weight under any reading.
- It is **not evidence of structured color representation** (the sign is opposite to the classical prediction).
- Its cause is **not established**. Candidate explanations — low-level pipeline properties (overlapping HRF responses of temporally adjacent trials of nearby hues), properties of the hue-distance proxy itself, and genuine low-level stimulus structure — are not distinguished by the present evidence. Describing it as "artifact" is itself an unestablished claim and is avoided.

### F-7. Permutation scheme review

**Status: VERIFIED (scheme read from code; properties analyzed)**

1. **Scheme as implemented** (`permute_condition`): per participant, per condition, 50 draws; each draw keeps the training data and training labels fixed, refits scaler+classifier (deterministic given fixed train set), and evaluates on the SAME test betas with `rng.permutation(y_test)` applied to the label vector. The protocol text itself prescribes this scheme ("shuffle color labels of test betas") — implementation matches protocol.
2. **Validity:** under H0 (no color information), the true test labels are exchangeable with permuted arrangements of the same multiset (each color exactly 2 of 18 test samples; permutation preserves the multiset). Conditional on the realized training set, observed and null accuracies are then draws from the same distribution — the test is exact **conditional on the realized training data**. Caveat (recorded): it conditions on one classifier realization and does not integrate over classifier variability under H0 (a full-pipeline permutation would also shuffle training labels); the two coincide in distribution under exact H0, but the conditional framing should be kept in mind when generalizing.
3. **Structure note:** permutation does not preserve run membership of labels (labels may cross runs). Under H0 run identity carries no label information, so this is acceptable; it is recorded because run-level confounds (e.g., mean-signal differences) are not modeled (no motion regressors).
4. **Is 50 enough for individual inference?** No. Resolution is 1/50 = 0.02; tail p-values are unstable. However, the group-level statistics (one-sample t-tests, Wilcoxon, Holm) operate on per-participant accuracy POINT ESTIMATES, not on per-participant permutation p-values — so N_PERM does not affect the primary group results at all. Per-participant p-values are descriptive only.
5. **p = 0 handling:** sub-20 Report accuracy exceeded all 50 nulls → raw p = 0.0 stored in `per-subject-results.csv` (raw compute record). Reporting documents it as **p < 0.02** in ir1.1-report.md (Sections 1, 14) and the resolution note is in `supplementary-stats.json`. The floor is consistently communicated; the raw 0.0 in the CSV is the unrounded compute value, and this audit registers the mapping.
6. **Reproducibility:** one seeded `default_rng(20261217)` stream consumed sequentially across participants and permutations — deterministic given fixed participant order; verified reproducible by test (weakly — see F-3).

### F-8. GLM review

**Status: VERIFIED (code + data)**

- **HRF:** canonical double-gamma, SPM-style parameters (a1=6, b1=0.9, a2=16, b2=0.9, c=0.35, τ=1, δ=0), normalized to peak 1, discrete convolution at TR=1 s, 32-s kernel. Γ-function normalization scales each regressor identically — decoding and RSA are invariant to per-regressor scaling. Matches the protocol formula.
- **Onsets:** absolute seconds from run start; retained window begins at 30 s; all 11,340 onsets ≥ 35.02 s → every event's full 3.5-s box lies inside the retained window (no truncation in practice — see F-5).
- **Duration:** see F-4 (assumption).
- **30-volume discard:** implemented as prespecified (data and design truncated consistently to 832 volumes).
- **Fold independence:** train and test run sets are disjoint ([1,2] vs [3,4] and reverse); standardization fit on train only, applied to test; no participant mixing. **One recorded channel of weak, unsupervised leakage:** the common intersection mask is computed from the mean images of ALL four runs, including test runs. The mask is label-independent and contains ≥92% of each individual mask, so the channel is weak, but it is real and is registered; a train-only or anatomical mask would remove it.
- **Rank/conditioning:** `design_rank = 10` (9 colors + intercept, full rank) recorded for all 35 participants; conditioning covered by a synthetic-data test. Latent defect: the run-1 design-rank check hardcodes n_vols=862 (harmless here — all 140 runs verified 862 volumes; a defect for reuse).
- **Motion regressors:** absent (FSL/MCFLIRT unavailable) — documented limitation; unmodeled motion-confounded signal cannot be excluded.
- **Slice timing:** not corrected although `SliceTiming` (45 slices) exists in the BOLD sidecars; TR=1 s makes this modest; recorded.
- **Dead code:** the affine re-verification block (lines 384–391) reloads the run-1 file each iteration and compares it to itself — a no-op. The REAL affine check is in `compute_common_mask` (atol 0.5, warnings logged for the 4 mismatch participants). No scientific impact; registered for reuse-safety.

### F-9. Holm correction — correct and independently reproduced

3-test family {A2_Report, A2_No_Report, A2_Report_minus_No_Report}; step-down multiplier (n−i) with running max; audit recomputed Holm from the per-subject CSV and matched `group-results.json` exactly (verification check V8; also audit-check below).

### F-10. environment-lock.txt ambiguity — CORRECTED by appended note

`mask_reuse=False` in the lock file referred to first-run-mask reuse but read as "no mask sharing". A dated post-audit correction block now states the executed strategy explicitly.

---

## 2. Inconsistencies table (summary)

| # | Artifact | Claim | Reality | Severity | Disposition |
|---|---|---|---|---|---|
| 1 | group-results.json `mask`/`preprocessing`/`mask_reuse` | per-run mask; no reuse | one intersection mask shared across runs per participant | metadata (no numeric impact) | CORRECTED (Section 8) |
| 2 | environment-lock.txt `mask_reuse=False` | reads as no mask sharing | intersection mask shared across runs | metadata | CORRECTED (appended note) |
| 3 | protocol frozen text Section 4 | per-run masks | intersection masks | prespecification vs implementation | ADDENDUM D3 (pre-existing; not edited) |
| 4 | ir1.1-report.md "21/21 tests" | implies 21 validity tests | 9 substantive / 2 weak / 2 tautological / 8 structural | overstatement risk | DECOMPOSED in report Section 14 + this audit |
| 5 | ir1.1-report.md RSA wording | "most plausibly a pipeline artifact" | cause undetermined | overclaim (in either direction) | REWORDED |
| 6 | per-participant results of sub-02/06/13/19 | implicitly clean | cross-run geometry invalid | scientific-validity qualifier | DECLARED CONDITIONAL |

## 3. Statistical limitations

1. 50 permutations → per-participant p floor 0.02; descriptive only; does not affect group tests.
2. Group inference = one-sample t on 35 accuracy point estimates (+ Wilcoxon, Holm over 3 tests); no cross-participant dependence modeling beyond that.
3. Exploratory analyses (RSA, sensitivity) are not Holm-corrected and must stay labeled exploratory.
4. No motion regressors → motion-confounded signal unmodeled; a motion artifact could mask or mimic weak decoding in either direction.
5. Mask-from-all-runs leakage channel (weak, unsupervised).
6. STIM_DURATION assumption (uniform; not differentially biasing conditions/colors).
7. Conditional status of 4/35 participants (F-2).
8. Single analyst, single environment; no independent replication (NOT COMPLETED).

## 4. Spatial limitations

1. 4/35 participants: cross-run voxel-index correspondence invalid (1.6–3.7 voxels mean displacement); results CONDITIONAL; robustness via exclusion sensitivity analysis (null unchanged).
2. No motion correction; no slice-timing correction (SliceTiming available but unused); no cross-participant normalization; native-space voxel-grid assumption.
3. Intersection mask from all runs incl. test runs (F-8).
4. 31/35 participants have consistent affines (elementwise atol 0.5) — voxel-index correspondence valid for them within tolerance; 40 unique affines across 140 runs overall.

## 5. Test-suite decomposition (G)

See F-3 for the full table: **9 scientifically substantive / 2 weak-scientific / 2 tautological / 8 structural**, 21/21 pass (fresh run in this audit, 3.23 s, evidence file `audit-test-evidence.txt`). The claim "21/21 tests pass" is accurate as a count and must not be read as "21 independent validity checks".

## 6. Permitted claims (post-audit)

1. Under THIS pipeline (double-gamma HRF, 3.5-s box assumption, native space, no motion regressors, common intersection mask, fold-local run CV, multinomial logistic regression L2 C=1.0, 50-permutation descriptive nulls), BOLD multivariate patterns during Report and No_Report color-stimulus trials in ds005684 do not decode 9-color identity above the 1/9 chance level (Holm α=.05, n=35): Report p_holm=0.3127, No_Report p_holm=0.3127, difference p_holm=0.6714 — **NULL RESULT, COMPUTED**.
2. The Report vs No_Report decoding difference is statistically indistinguishable from zero under this pipeline (mean 0.0048, CI [−0.0179, 0.0274]).
3. The null conclusion is robust to exclusion of the 4 geometrically compromised participants (sensitivity analysis, labeled exploratory).
4. An exploratory, proxy-based RSA shows a small negative Report-condition association (ρ=−0.105) whose cause is undetermined; it supports no representational claim in any direction.
5. The metadata defects F-1/F-10 existed and were corrected with zero numeric change; the corrected values are traceable via `post_audit_corrections`.

## 7. Forbidden claims (post-audit)

1. "Color information is absent from the brain" — the null constrains only what this pipeline extracts; absence of evidence is not evidence of absence.
2. Any inference about phenomenal consciousness, qualitative character, subject unity, or the hypotheses of The Architecture of Mind; E1/E2/E3 remain OPEN; Theorem 8.9 remains OPEN/NOT PROVED.
3. Any reproduction claim regarding the missing original neural analysis (BZ-248 remains PROVISIONAL / NOT REPRODUCED).
4. "Independent replication performed" — the second execution remains same-analyst/same-environment (NOT COMPLETED).
5. Any causal or representational interpretation of the RSA finding (Section F-6).
6. Quoting the four CONDITIONAL participants' accuracies as clean per-participant estimates.
7. Reading "21/21 tests" as 21 independent algorithm-validity checks.

## 8. Corrections made

1. `group-results.json`: `mask`, `preprocessing` rewritten truthfully; `mask_reuse` removed and replaced by `mask_strategy` / `mask_shared_across_runs` / `first_run_mask_reuse`; `post_audit_corrections` block added preserving the original values, the reason, the audited commit, and a results-unchanged statement. **No numeric field touched.**
2. `environment-lock.txt`: dated post-audit correction block appended (original line preserved).
3. `ir1.1-report.md`: regenerated with (a) Section 14 "Post-audit corrections", (b) RSA wording bounded per F-6, (c) conditional-status statement for the 4 participants, (d) test-suite decomposition pointer.
4. This audit file created (`ir1.1-methodological-audit.md`) with audit scripts preserved outside the repo under `/home/z/my-project/scripts/` (`ir1_1_audit_c_geometry.py`, `ir1_1_audit_f_events_glm.py`, `ir1_1_audit_d_fix_metadata.py`) and fresh test evidence (`audit-test-evidence.txt`).
5. `SHA256SUMS` regenerated over the corrected file set.

## 9. Corrections NOT made (deliberate, with reasons)

1. **No numeric result changed anywhere** (audit instruction I; also scientific integrity — post-hoc numeric edits are forbidden).
2. **`per-subject-results.csv` not edited** — it is the frozen compute record; the CONDITIONAL status of sub-02/06/13/19 is declared here and in the report rather than rewritten into the frozen CSV.
3. **Implementation script not edited** — it is the exact code that produced the audited outputs; editing it would break code↔output traceability. The metadata defect is documented here; a future corrected version (IR1.2) should change the metadata strings, add the missing test categories, use a train-only mask, and fix the latent stick-truncation and n_vols-hardcoding defects — as a new prespecified version, not a silent patch.
4. **Protocol frozen text not edited** — the prespecified sections remain as frozen; the pre-existing addendum (D1–D3) governs deviations; retro-editing frozen text would corrupt the prespecification record.
5. **Primary group statistics unchanged** — Report/No_Report/difference results stand exactly as computed (NULL), including the 4 conditional participants, per instruction I.
6. **No pipeline re-run** — the audit is a documentation/metadata audit; a re-run is not required by any finding and would change nothing numeric.

## 10. Audit provenance

- Audited tree: commit `3db2bb50412408e89599b4349e342a25cc28299e`, checked out fresh from origin and verified (`git cat-file -t` = commit; working tree clean). Note: this audit was executed in a restored sandbox; the local clone initially sat on an unrelated branch (`review/sentinel-audit`) and was re-fetched — the audited commit is byte-identical to the pushed PR #15 head (verified via GitHub API after push).
- Source data available at `/tmp/my-project/ds005684` during the audit — all 140 events.tsv files read directly; run affines loaded from the actual NIfTI headers and cross-checked against `spatial-validation.json` (run 1, atol 1e-4: PASS for all 4).
- Audit scripts (external to repo): `ir1_1_audit_c_geometry.py`, `ir1_1_audit_f_events_glm.py`, `ir1_1_audit_d_fix_metadata.py`, `ir1_1_verify_outputs.py` (re-run post-correction), fresh pytest evidence.
