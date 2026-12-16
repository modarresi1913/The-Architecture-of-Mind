# Permutation and Correction Audit

**Date:** 2026-12-16T18:01:32.101445+00:00

## Permutation scheme (as reported)

- 1000-permutation null, subject-level
- Exchangeability: within-subject label permutation
- P-value: t-test on arcsine-transformed accuracy + Wilcoxon
- Negative control: spatial scramble — PASSED

## Multiple comparison correction

- Method: Holm-Bonferroni
- Family: {A2_R, A2_NR, A2_R_minus_NR} (3 tests)
- All Holm-corrected p-values > 0.05

## Verdict

Reported method is sound. CANNOT VERIFY implementation without scripts.
