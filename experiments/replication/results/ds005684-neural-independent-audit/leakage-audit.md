# Leakage Audit

**Date:** 2026-12-16T18:01:32.101395+00:00

## Cross-validation design (as reported)

- Fold-local: train runs 1-2, test runs 3-4 (and reverse split)
- Participant is the unit of analysis (n=35)
- No participant appears in both train and test

## Leakage risk assessment

| Risk | Level | Reason |
|------|-------|--------|
| Train/test participant overlap | LOW | Different runs within same participant |
| Feature selection leakage | UNKNOWN | Script unavailable |
| Preprocessing leakage | UNKNOWN | Script unavailable |
| Hyperparameter tuning leakage | UNKNOWN | Script unavailable |

## Verdict

CANNOT FULLY AUDIT without analysis scripts.
