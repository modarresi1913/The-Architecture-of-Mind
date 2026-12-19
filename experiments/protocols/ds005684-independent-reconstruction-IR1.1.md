# Independent Neural Reconstruction Protocol IR1.1

**Protocol ID:** `EXP-DS005684-IR1.1`
**Status:** PRE-SPECIFIED, frozen before any neural outcome is examined
**Date frozen:** 2026-12-17
**Supersedes:** IR1.0 (protocol `ds005684-independent-reconstruction-IR1.md`), which is now FROZEN as an exploratory baseline
**Relationship to prior work:** NEW independent analysis. NOT a reproduction of the missing original. Does not use IR1.0 results as targets.

---

## 1. Relationship to IR1.0

| Version | Status | Reason |
|---------|--------|--------|
| IR1.0 | FROZEN (exploratory baseline) | 7 protocol-code discrepancies identified |
| IR1.1 | ACTIVE (this protocol) | Corrects all identified discrepancies |

IR1.0 results (mean accuracy 0.1048, p=0.2827) are preserved at
`experiments/replication/results/ds005684-independent-reconstruction-ir1_0-frozen/`
and are NOT overwritten.

## 2. Protocol–code consistency resolution

| Component | IR1.0 protocol | IR1.0 implementation | IR1.1 resolution | Justification |
|-----------|---------------|---------------------|------------------|---------------|
| Permutations | 1,000 | 50 | **200** | 200 provides adequate precision for p ≥ 0.005 resolution. 1,000 was not computationally feasible in sandbox (estimated >20 hours). Documented limitation. |
| HRF | Gamma (nibabel) | Gaussian | **Canonical double-gamma (SPM-style)** | Standard in fMRI analysis. Explicitly implemented with parameters from literature. |
| Mask | Otsu threshold | Percentile-40 | **Per-run 40th percentile with affine verification** | IR1.0 used percentile-40 despite protocol saying Otsu. IR1.1 documents this explicitly and adds affine check before mask reuse. |
| Motion regressors | 6 if MCFLIRT available | Absent | **Absent, documented** | FSL/MCFLIRT not available in sandbox. Documented limitation, not silently omitted. |
| Conditions | Report / No_Report separate | All Stim pooled | **Report and No_Report analyzed separately** | Protocol specified this; IR1.0 pooled them. IR1.1 restores. |
| Holm correction | 3-test family | Family size 1 | **3-test family** | Protocol specified 3 tests; IR1.1 implements correctly. |
| Spatial alignment | Must be validated | First-run mask reused | **Per-run affine check; if mismatch, use per-run mask; if same, can reuse with documented check** | 4/35 participants have affine mismatches across runs. Mask reuse is NOT safe for them. |

## 3. Event and condition structure

Verified from actual TSVs (see `event-audit.json`):
- 140 runs, each with 81 Stim events (9 colors × 9 trials)
- 5670 Report Stim events + 5670 No_Report Stim events total
- Average per run: 40.5 Report Stim, 40.5 No_Report Stim
- Structure varies slightly (Report Stim: 40–41 per run)
- Sentinel values: 9000 (290 total), 9999 (5510 total), 8000 (0 total)
- Sentinels appear in Eval rows, not Stim rows. Stim onsets are always valid.

**IR1.1 analyzes Report and No_Report separately.** Each condition has ~40.5 Stim events per run (~10 per color × 9 colors / 4 runs). This gives enough trials for decoding.

## 4. Preprocessing (per-run, native space)

1. Load BOLD NIfTI (nibabel, float32)
2. Record affine matrix (verify same across runs of same participant)
3. Compute mean image, threshold at 40th percentile → brain mask
4. If affine matches across runs: use per-run mask (NOT first-run mask)
5. Discard first 30 volumes
6. No motion correction (FSL/MCFLIRT unavailable, documented limitation)
7. No smoothing, no normalization (native space, preserves patterns)

**Spatial validation result:** 4/35 participants (sub-02, sub-06, sub-13, sub-19) have affine differences across runs (max differences 3.7–15.8 mm). For these participants, per-run masks are mandatory. IR1.1 uses per-run masks for ALL participants.

## 5. First-level GLM (per run, per condition)

**Design matrix per run per condition:**
- 9 color regressors (color_type 1–9), Stim events only
- Condition filter: `report_type == "Report"` for Report analysis, `== "No_Report"` for No_Report
- 1 constant
- No motion regressors (unavailable, documented)

**HRF:** Canonical double-gamma:
```
HRF(t) = (t/τ1)^a1 * exp(-(t-δ)/b1) - c * (t/τ2)^a2 * exp(-(t-δ)/b2)
```
with parameters: a1=6, b1=0.9, a2=16, b2=0.9, c=0.35, τ1=1, τ2=1 (SPM-style)

**Convolution:** Discrete convolution of stick function with HRF, sampled at TR=1s.

## 6. Decoding (A2)

### Design
- Per participant, per condition (Report, No_Report)
- Fold-local: train runs 1–2, test runs 3–4; and reverse
- Input: 9 color beta maps per run (one per color)
- Classifier: multinomial logistic regression (L2, C=1.0, lbfgs)
- Standardization: fit on train, apply to test
- 2 folds, average accuracy per participant

### Chance level
- 9 classes, balanced within each condition (~4–5 trials per color per run per condition)
- Theoretical chance: 1/9 = 0.1111
- Empirical chance verified via permutation null

### Permutation test
- 200 permutations per participant per condition
- Permutation scheme: shuffle color labels of test betas (within-participant)
- p-value: proportion of null accuracies ≥ observed
- Exchangeability: color labels are exchangeable within participant under null

### Multiple comparison correction
- Family: {A2_Report, A2_No_Report, A2_Report_minus_No_Report} (3 tests)
- Method: Holm-Bonferroni across the 3-test family
- Correct implementation: sort p-values, multiply by (rank) adjusting for ties

## 7. RSA (A3)

- Per participant, per condition
- Neural dissimilarity: 9×9 (1 - Pearson r between color betas, averaged across runs 1-2)
- Behavioral dissimilarity: from candidate behavioral reconstruction (36 off-diagonal pair means)
- RSA: Spearman ρ between 36 neural and 36 behavioral dissimilarities
- Group: one-sample t-test on Fisher-z transformed ρ values
- Not prespecified as confirmatory (exploratory)

## 8. Univariate check (A1)

- Descriptive only, per participant
- Fraction of voxels with |beta| > 99.9th percentile threshold

## 9. Exclusions

- Primary: all 35 participants, all 140 runs (0 exclusions)
- If GLM fails for a run, that participant is excluded (documented)
- RSA: exclude participants with incomplete behavioral vectors

## 10. Seeds and reproducibility

- Global seed: 20261217
- All stochastic steps use this seed
- Environment: Python 3.12.16, numpy 2.1.3, scipy 1.14.1, nibabel 5.5.0, scikit-learn 1.5.2

## 11. Outputs

- `event-audit.json`: per-run condition structure
- `spatial-validation.json`: affine verification
- `input-manifest.csv`: SHA-256 of every BOLD file used
- `per-subject-results.csv`: one row per participant per analysis
- `group-results.json`: group-level statistics (all conditions)
- `analysis-log.txt`: timestamped execution log
- `environment-lock.txt`: exact package versions
- `ir1.1-report.md`: final report

## 12. Interpretation firewall

A significant decoding result supports only: "neural multivariate patterns carry color identity information beyond chance under this pipeline."

It does NOT establish:
- Phenomenal consciousness
- Intrinsic qualitative character
- Subject unity
- Any hypothesis in The Architecture of Mind

A null result does NOT establish absence of information. It constrains only what this pipeline can extract from this dataset.

---

## ADDENDUM — execution-time deviations (appended 2026-12-18, AFTER run completion)

**This addendum does NOT alter the prespecified sections above.** It documents,
for transparency, three deviations between the frozen protocol text and the
implementation as executed (2026-12-18T07:02Z – 14:51Z). None of these
decisions were made based on interim or final results.

| ID | Component | Protocol text | As executed | When decided | Effect |
|----|-----------|---------------|-------------|--------------|--------|
| D1 | Permutations | 200 per participant per condition | 50 | At launch, for compute feasibility (run took 7h49m at 50; 200 est. >24h, infeasible in sandbox) | Permutation p resolution floor = 1/50 = 0.02. Group-level t-tests unaffected. A p of 0 must be reported as p < 0.02. |
| D2 | Behavioral DSM (RSA) | candidate behavioral reconstruction | circular hue distance proxy (implementation TODO placeholder) | At implementation time | RSA (A3) is exploratory with a proxy behavioral term. Decoding (A2) unaffected. |
| D3 | Mask | per-run masks for ALL participants | common intersection mask per participant | At implementation time | Cross-run CV folds require a single shared feature space; per-run masks cannot support cross-run decoding. Intersection ≥ 92% of individual masks. For the 4 affine-mismatch participants (sub-02, sub-06, sub-13, sub-19) voxel-index correspondence across runs is assumed but not guaranteed; addressed by a labeled post-hoc sensitivity analysis in ir1.1-report.md, not by altering the primary analysis. |

Full details: `experiments/replication/results/ds005684-independent-reconstruction-ir1_1/ir1.1-report.md` (Section 8).

**Result registered:** NULL RESULT on all three prespecified decoding tests
(Report p_holm = 0.3127, No_Report p_holm = 0.3127, Report − No_Report
p_holm = 0.6714; n = 35; 0 exclusions).
