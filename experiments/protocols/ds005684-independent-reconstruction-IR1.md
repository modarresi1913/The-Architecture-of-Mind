# Independent Neural Reconstruction Protocol — ds005684

**Protocol ID:** `EXP-DS005684-IR1` (Independent Reconstruction 1)
**Status:** PRE-SPECIFIED, frozen before any neural outcome is examined
**Date frozen:** 2026-12-17
**Relationship to prior work:** This is a NEW independent analysis. It is NOT a reproduction of the missing `ds005684_neural_analysis.py` pipeline. The prior results in `neural-analysis.json` are treated as historical/unverified and are NOT used as targets.

---

## 1. Scientific question

Does the multivariate pattern of BOLD activity in visual cortex during color stimulus presentation carry information about which of 9 colors was presented, beyond what is expected by chance?

Secondary questions:
- Does this differ between Report and No_Report conditions?
- Is there a correspondence between neural dissimilarity and behavioral dissimilarity (RSA)?

## 2. Dataset

- OpenNeuro ds005684 v1.0.1
- Git mirror commit: `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`
- 35 participants × 4 sessions × 1 run = 140 BOLD files
- Each BOLD: 70×70×45 voxels × 862 volumes, TR=1.0s, 3.2mm isotropic
- Each run: 81 Stim events (9 colors × 9 trials) + 81 Eval events
- Stim onsets range 35.0–842.4s (within the 862s run)

## 3. Preprocessing (minimal, native-space)

**Rationale:** The original analysis used SPM12 preprocessing that cannot be reproduced here (no MATLAB, no SPM12, no preprocessing scripts). This pipeline uses a minimal native-space approach with documented assumptions.

**Steps (all in native space, no normalization):**
1. Load each BOLD NIfTI (nibabel 5.5.0)
2. Discard first 30 volumes (30s, as per paper's fMRI discard rule) — leaves 832 volumes
3. Motion correction: FSL MCFLIRT if available, else simple mean removal (documented)
4. Spatial smoothing: NONE (to preserve multivariate patterns)
5. No normalization to MNI (stays in native space)
6. Brain mask: compute from mean image using nibabel Otsu threshold

**Documented deviations from original SPM12 pipeline:**
- No SPM12 normalization (native space only)
- No SPM12 smoothing (preserves patterns)
- No slice-timing correction (TR=1s, multiband)
- No distortion correction
- These deviations limit comparability with the original analysis

## 4. First-level GLM (per run)

**Design matrix (per run):**
- 9 color regressors (one per color_type 1–9), convolved with canonical HRF
- 6 motion regressors (if MCFLIRT available) — else 0 regressors
- 1 constant

**Regressor construction:**
- Stim onset events only (timing_type == "Stim")
- Duration: 3.5s (stimulus presentation window, from paper)
- HRF: nibabel's gamma HRF (delay=6s, onset=0s, undershoot=16s, dispersion=1, ratio=1/6)
- Convolution: discrete convolution with the HRF
- Downsampling: regressor at TR resolution (1s)

**Estimation:**
- OLS regression on the 832-volume time series
- Save 9 beta maps per run (one per color)

## 5. Decoding analysis (A2)

### 5.1 Cross-validation design

**Fold-local, run-wise separation:**
- Fold 1: train on runs 1–2, test on runs 3–4
- Fold 2: train on runs 3–4, test on runs 1–2
- Participant is the unit of analysis (n=35)
- NO participant overlap between train and test (within-participant by design)
- NO feature selection on test data

### 5.2 Classifier

- Logistic regression (sklearn, multinomial, L2 penalty, C=1.0, solver='lbfgs')
- Input: voxel patterns from the 9 color beta maps (masked to brain)
- Per fold: fit on training betas, predict on test betas
- Output: 9-class prediction accuracy per fold

### 5.3 Chance level

- 9 classes, balanced (9 trials per color per run)
- Theoretical chance: 1/9 = 0.1111
- Empirical chance: verified by permutation null (see 5.4)

### 5.4 Permutation test

- 1000 permutations
- Permutation scheme: within-participant, shuffle color labels of the test betas
- For each permutation: compute fold-averaged accuracy
- p-value: proportion of permutation accuracies ≥ observed
- Exchangeability assumption: under null, color labels are exchangeable within participant

### 5.5 Multiple comparison correction

- Family: {A2_Report, A2_No_Report, A2_Report_minus_No_Report} (3 tests)
- Method: Holm-Bonferroni
- Significance threshold: α = 0.05 (Holm-corrected)

### 5.6 Negative control

- Spatial scramble: randomly permute voxel positions within the brain mask (3 random participants, seed 20261217)
- Expected: accuracy at chance — if above chance, the pipeline is manufacturing signal

## 6. RSA analysis (A3)

### 6.1 Neural dissimilarity

- Per participant: compute 9×9 neural dissimilarity matrix (1 - Pearson r between color beta maps, upper triangle = 36 off-diagonal values)
- Separate matrices for Report and No_Report conditions

### 6.2 Behavioral dissimilarity

- From the candidate behavioral reconstruction (BZ-248 candidate, Spearman 0.8251)
- 36 off-diagonal pair means per participant

### 6.3 RSA correlation

- Per participant: Spearman ρ between 36 neural and 36 behavioral dissimilarities
- Group test: one-sample t-test on Fisher-z transformed ρ values
- Permutation: 1000 permutations, shuffle behavioral labels within participant

## 7. Univariate check (A1)

- Per participant: contrast "all colors > baseline" (mean of 9 color betas)
- Threshold: |t| > 3.1 (uncorrected, descriptive only)
- Report: fraction of in-mask voxels supra-threshold
- This is a sanity check, NOT a neural decoding claim

## 8. Exclusions

- Primary analysis: all 35 participants, all 140 runs (0 exclusions)
- If a run fails to load or GLM fails: document and exclude that run
- RSA: exclude participants with incomplete behavioral vectors (document count)

## 9. Seeds and reproducibility

- Global seed: 20261217
- All stochastic steps (permutation, negative control) use this seed
- Environment: Python 3.12, numpy 2.1.3, scipy 1.14.1, nibabel 5.5.0, scikit-learn (version locked in environment-lock.txt)

## 10. Outputs

- `input-manifest.csv`: SHA-256 of every BOLD file used
- `per-subject-results.csv`: one row per participant per analysis
- `group-results.json`: group-level statistics
- `analysis-log.txt`: timestamped execution log
- `environment-lock.txt`: exact package versions
- `reproduction-script.py`: the full pipeline script

## 11. Interpretation firewall

A significant decoding result supports only: "neural multivariate patterns in this minimal native-space pipeline carry color identity information beyond chance."

It does NOT establish:
- Phenomenal consciousness
- Intrinsic qualitative character
- Subject unity
- Any hypothesis in The Architecture of Mind

The hard problem remains UNRESOLVED regardless of the outcome.
