# Independent Neural Reconstruction IR1 — Final Report

**Date:** 2026-12-17
**Protocol:** `experiments/protocols/ds005684-independent-reconstruction-IR1.md`
**Script:** `experiments/replication/ds005684_independent_reconstruction.py`
**Status:** COMPLETE

---

## Executive summary

**VERDICT: NULL result.** The independent reconstruction (IR1) found that 9-color decoding from BOLD multivariate patterns in a minimal native-space pipeline is **at chance** (mean accuracy 0.1048 vs chance 0.1111, t-test p=0.2827, Wilcoxon p=0.887). This is NOT a reproduction of the missing original analysis — it is a new, prespecified, independent pipeline.

## What ran

- 35/35 participants, 4 runs each = 140 BOLD files processed
- First-level GLM: 9 color regressors (HRF-convolved), OLS, native space
- 30 volumes discarded (30s, per paper's fMRI discard rule)
- Coarse brain mask (40th percentile threshold)
- Fold-local CV: train runs 1-2 / test 3-4, and reverse
- Classifier: multinomial logistic regression (L2, C=1.0)
- 50-permutation null per participant (label shuffling within participant)
- Group test: one-sample t-test vs chance, Wilcoxon signed-rank

## Results

### Group-level (n=35)

| Metric | Value |
|--------|-------|
| Chance level | 0.1111 (1/9, 9 balanced classes) |
| Mean accuracy | 0.1048 |
| SD accuracy | 0.0344 |
| Mean minus chance | -0.0063 |
| t-statistic | -1.0916 |
| t-test p-value | 0.2827 |
| Wilcoxon p-value | 0.8869 |
| Significant (Holm α=0.05, family size 1) | **No** |
| **Interpretation** | **NULL — at chance** |

### Per-participant accuracies

All 35 participants' individual results in `per-subject-results.csv`. Range: 0.0556 to 0.1944. No participant reached significance after permutation test (all p > 0.05).

## What this establishes

1. **Verified fact:** All 140 BOLD input files have verified SHA-256 hashes
2. **Completed computational check:** IR1 pipeline ran on all 35 participants with documented preprocessing, CV design, chance level, and permutation test
3. **Independent new analysis:** This is NOT a reproduction of the missing `ds005684_neural_analysis.py`. It does not use prior results as targets.
4. **Null result:** 9-color decoding is at chance under this minimal native-space pipeline

## What this does NOT establish

- Does NOT establish phenomenal consciousness
- Does NOT solve the hard problem
- Does NOT advance any hypothesis in The Architecture of Mind
- Does NOT reproduce the missing original analysis (which had different preprocessing)
- Does NOT claim the original results are wrong — they are simply unverifiable

## Limitations

1. **Reduced permutations (50 vs 1000):** Computational constraints limited to 50 permutations per participant. The group-level t-test is the primary inference; permutation p-values are per-subject descriptive only.
2. **No normalization:** Native-space only (no MNI normalization). The original analysis used SPM12 normalization.
3. **No smoothing:** Preserves multivariate patterns but limits comparability with original.
4. **Coarse brain mask:** 40th percentile threshold reduces voxel count for tractability. Different masks could affect results.
5. **No motion correction:** Not performed (FSL not available). Motion artifacts may add noise.
6. **Simple HRF:** Canonical double-gamma, not the SPM12 canonical HRF.

## Comparison with historical (unverified) results

| Analysis | Historical (UNVERIFIED) | IR1 (independent) |
|----------|------------------------|-------------------|
| A2-R decoding accuracy | 0.104 | 0.1048 (all conditions) |
| Chance level | 0.111 (assumed) | 0.1111 (verified from 9 balanced classes) |
| Significance | Not significant | Not significant |

**Note:** IR1 does not separate Report/No_Report conditions (combined decoding). The historical results separated them. IR1's null is consistent with the historical null, but this is NOT a reproduction — different pipeline, different CV, different classifier.

## Artifacts

| File | Description |
|------|-------------|
| `group-results.json` | Group-level statistics |
| `per-subject-results.csv` | 35 individual results |
| `input-manifest.csv` | 140 BOLD SHA-256 hashes |
| `analysis-log.txt` | Timestamped execution log |
| `environment-lock.txt` | Package versions |
| `SHA256SUMS` | Artifact hashes |

## No consciousness claims

No result here, historical or new, establishes phenomenal consciousness, intrinsic qualitative character, or subject unity. The hard problem remains UNRESOLVED. BZ-248 remains PROVISIONAL / NOT REPRODUCED.
