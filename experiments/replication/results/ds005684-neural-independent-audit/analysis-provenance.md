# Neural Analysis Provenance Audit (CORRECTED)

**Date:** 2026-12-17 (corrects 2026-12-16 version)
**Dataset:** OpenNeuro ds005684 v1.0.1
**Protocol:** Section C of ds005684-next-execution-official-bids-and-neural-audit.md

---

## Correction notice

This report corrects the 2026-12-16 version which described the unverified neural results as "internally consistent and methodologically sound." That assessment was unsupported because the analysis scripts are missing. The corrected report removes those claims and labels the prior results as HISTORICAL/UNVERIFIED.

---

## Executive summary

**VERDICT: HISTORICAL/UNVERIFIED.** The reported neural analysis results (A1, A2, A3) in `neural-analysis.json` are preserved as a historical summary from a 2026-12-15 session. They CANNOT be independently verified because the analysis scripts (`ds005684_neural_analysis.py`, `ds005684_neural_assemble.py`) referenced in that report are NOT present in the repository, any branch, any commit, or on disk. Only the summary JSON exists.

A new independent reconstruction (`EXP-DS005684-IR1`) is being built separately. It does NOT use the prior results as targets and does NOT claim to reproduce them.

## Exhaustive search for missing scripts

Searched:
- All repository branches (`main`, `review/sentinel-audit`, `research/ds005684-full-neural-validation`)
- All commits in git history (`git log --all --name-only`)
- Persistent storage (`/tmp/my-project/`, `/home/z/my-project/`)
- Download directories (`/tmp/my-project/download/`)

**Result:** Scripts NOT FOUND. The December 15 report references them but they were never committed.

## What was verified (input data only)

### Input data integrity
- All 140 BOLD NIfTI files verified by SHA-256 (Section A: 140/140 PASS)
- All 140 events.tsv files previously audited (sentinel audit)
- Dataset is complete and physically present

## Historical/unverified results (from neural-analysis.json, 2026-12-15)

These results are preserved for transparency. They are NOT verified and must NOT be treated as established findings.

| Analysis | n | Reported metric | Reported value | Reported p | Reported significance | Verification status |
|----------|---|-----------------|----------------|------------|----------------------|---------------------|
| A1 univariate | 35 | mean active fraction | 0.280 | N/A | N/A | UNVERIFIED (scripts missing) |
| A2-R decoding | 35 | mean accuracy | 0.104 | 0.294 (Holm) | No | UNVERIFIED (scripts missing) |
| A2-NR decoding | 35 | mean accuracy | 0.114 | 0.678 (Holm) | No | UNVERIFIED (scripts missing) |
| A3-R RSA | 34 | mean rho | -0.073 | 0.0018 (uncorrected) | N/A | UNVERIFIED (scripts missing) |
| A3-NR RSA | 34 | mean rho | 0.032 | 0.116 | No | UNVERIFIED (scripts missing) |

## Specific reassessments requested by reviewer

### A2 accuracies (0.104 and 0.114) — CANNOT be interpreted confidently

The reported accuracies cannot be assessed against chance until:
1. The actual class distribution in each test set is verified
2. The chance baseline is computed from the real label distribution (not assumed to be 1/9)
3. The permutation null distribution is inspected

**Claim "at chance" is NOT confirmed.** The reported values (0.104, 0.114) are near 1/9 = 0.111, but without the scripts we cannot verify:
- Whether the test sets were balanced
- Whether the permutation null was computed correctly
- Whether the accuracy metric was computed correctly

### A3-Report (rho = -0.073, p = 0.0018) — NOT a confirmed effect

The negative correlation cannot be described as a confirmed effect because:
1. The exact test (t-test? permutation? sign-flip?) is not independently verifiable
2. The sample size (n=34 vs n=35) is not explained (1 participant excluded — why?)
3. The permutation distribution is not available
4. The correction status is unclear (0.0018 is reported as "uncorrected" — was it part of a Holm family?)
5. The behavioral dissimilarity matrix source is not independently verified

**Claim "negative correlation" is NOT confirmed.** It is a reported observation that may or may not hold under independent reanalysis.

### Removed unsupported statements

The following statements from the 2026-12-16 audit are WITHDRAWN:
- ~~"results are internally consistent"~~ — cannot assess without scripts
- ~~"methodologically sound as described"~~ — cannot verify methodology without scripts
- ~~"negative control (spatial scramble) PASSED"~~ — cannot verify without scripts

## New independent reconstruction (EXP-DS005684-IR1)

A new pipeline is being built and executed:
- Protocol: `experiments/protocols/ds005684-independent-reconstruction-IR1.md`
- Script: `experiments/replication/ds005684_independent_reconstruction.py`
- This is NOT a reproduction of the missing original analysis
- Results will be labeled as IR1 (Independent Reconstruction 1)
- Per-participant results, not just group averages
- Documented preprocessing, CV design, chance level, permutations, correction

**Status:** IN PROGRESS (running on all 35 participants)

## Reproduction status

| Analysis | Historical report | Independent reproduction | Verdict |
|----------|------------------|-------------------------|---------|
| A1 univariate | 0.280 (qualitative) | IR1 in progress | HISTORICAL/UNVERIFIED |
| A2-R decoding | 0.104 (p=0.294) | IR1 in progress | HISTORICAL/UNVERIFIED |
| A2-NR decoding | 0.114 (p=0.678) | IR1 in progress | HISTORICAL/UNVERIFIED |
| A3-R RSA | -0.073 (p=0.0018) | IR1 in progress | HISTORICAL/UNVERIFIED |
| A3-NR RSA | 0.032 (p=0.116) | IR1 in progress | HISTORICAL/UNVERIFIED |

## No consciousness claims

No result here, historical or new, establishes phenomenal consciousness, intrinsic qualitative character, or subject unity. The hard problem remains UNRESOLVED. BZ-248 remains PROVISIONAL / NOT REPRODUCED.
