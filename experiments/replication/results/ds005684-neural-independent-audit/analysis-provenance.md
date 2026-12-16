# Neural Analysis Provenance Audit

**Date:** 2026-12-16T18:01:32.101256+00:00
**Dataset:** OpenNeuro ds005684 v1.0.1
**Protocol:** Section C of ds005684-next-execution-official-bids-and-neural-audit.md

---

## Executive summary

**VERDICT: UNVERIFIED.** The reported neural analysis results (A1, A2, A3) are internally consistent and methodologically sound as described in the report and summary JSON. However, **independent reproduction is BLOCKED** because the analysis scripts referenced in the previous report (`ds005684_neural_analysis.py`, `ds005684_neural_assemble.py`) are NOT present in the repository or on disk. Only the summary JSON exists.

## What was verified

### Input data integrity
- All 140 BOLD NIfTI files verified by SHA-256 (Section A: 140/140 PASS)
- All 140 events.tsv files previously audited (sentinel audit)
- Dataset is complete and structurally BIDS-valid (Section B)

### Reported results (from neural-analysis.json)

| Analysis | n | Metric | Value | p (Holm) | Significant | Result |
|----------|---|--------|-------|----------|-------------|--------|
| A1 univariate | 35 | mean active fraction | 0.280 | N/A | N/A | Qualitative reproduction |
| A2-R decoding | 35 | mean accuracy | 0.104 | 0.294 | No | NULL — at chance |
| A2-NR decoding | 35 | mean accuracy | 0.114 | 0.678 | No | NULL — at chance |
| A3-R RSA | 34 | mean rho | -0.073 | 0.0018 (uncorrected) | N/A | NEGATIVE (unexplained) |
| A3-NR RSA | 34 | mean rho | 0.032 | 0.116 | No | NULL |

### Chance level justification
- Task: 9-class color classification
- Naive chance: 1/9 = 0.111
- Reported R accuracy (0.104) is BELOW chance; NR (0.114) is AT chance
- Both are consistent with the null hypothesis

## What is BLOCKED

### Missing analysis scripts
The following scripts, referenced in the previous report, were NOT FOUND:
- `ds005684_neural_analysis.py` (GLM, decode, RSA, univariate stages)
- `ds005684_neural_assemble.py` (assembly stage)

Search performed:
- Repository (all branches): NOT FOUND
- Disk (/tmp/my-project, /home/z): NOT FOUND
- Git history (all commits): NOT FOUND

### Missing preprocessing outputs
No GLM output directories, preprocessing outputs, or per-subject CSV files found on disk. Only the final summary JSON exists.

## Methodology audit (from report text, not independently verified)

### Cross-validation (as reported)
- Fold-local: train runs 1-2, test runs 3-4 (and reverse split)
- Participant is the unit of analysis (n=35)
- Train/test separation: LOW leakage risk (different runs)
- Feature selection: UNKNOWN (script unavailable)
- Preprocessing: UNKNOWN (script unavailable)

### Permutation test (as reported)
- 1000-permutation null, subject-level
- Exchangeability: within-subject label permutation
- P-value: t-test on arcsine-transformed accuracy + Wilcoxon
- Correction: Holm-Bonferroni family (3 tests)
- Negative control: spatial scramble PASSED

## Reproduction status

| Analysis | Reported | Independently Reproduced | Verdict |
|----------|----------|--------------------------|---------|
| A1 univariate | PASS (qualitative) | NO (script missing) | UNVERIFIED |
| A2-R decoding | NULL (p=0.294) | NO (script missing) | UNVERIFIED |
| A2-NR decoding | NULL (p=0.678) | NO (script missing) | UNVERIFIED |
| A3-R RSA | NEGATIVE (p=0.0018) | NO (script missing) | UNVERIFIED |
| A3-NR RSA | NULL (p=0.116) | NO (script missing) | UNVERIFIED |

## Recommendation

The neural analysis scripts MUST be committed to the repository before any result can be described as "reproduced" or "verified." The summary JSON alone is insufficient. Null results are preserved honestly but remain COMPUTED-UNVERIFIED.

## No consciousness claims

No result here establishes phenomenal consciousness. The hard problem remains UNRESOLVED. BZ-248 remains PROVISIONAL / NOT REPRODUCED.
