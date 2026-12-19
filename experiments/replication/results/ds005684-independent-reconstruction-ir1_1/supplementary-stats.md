# IR1.1 Supplementary Group Statistics (post-run)

Computed from `per-subject-results.csv` after run completion and output verification. Primary t-tests/Holm are reproduced from the main implementation and cross-checked (see verification V8).

## Primary group results (n=35, chance=0.1111)

| Test | Mean | SD | t | p raw | p Holm | Cohen's d | 95% CI | Wilcoxon p |
|---|---|---|---|---|---|---|---|---|
| Report vs chance | 0.1024 | 0.0342 | -1.510 | 0.1402 | 0.3127 | -0.255 | [0.0906, 0.1141] | 0.4659 |
| No_Report vs chance | 0.0976 | 0.0478 | -1.669 | 0.1042 | 0.3127 | -0.282 | [0.0812, 0.1140] | 0.1361 |
| Report − No_Report vs 0 | 0.0048 | 0.0658 | 0.428 | 0.6714 | 0.6714 | 0.072 | [-0.0179, 0.0274] | 0.4029 |

Permutation p resolution: multiples of 1/50 = 0.02 (deviation D1).

## RSA group test (EXPLORATORY, Fisher-z one-sample t)

| Condition | n | mean rho (Fisher-z back-transformed) | t | p raw |
|---|---|---|---|---|
| Report | 35 | -0.1048 | -6.996 | 0.0000 |
| No_Report | 35 | 0.0076 | 0.462 | 0.6472 |

Behavioral DSM is a circular hue-distance proxy (deviation D2); RSA is not confirmatory per protocol section 7.

## Sensitivity analysis (EXPLORATORY — excludes ['sub-02', 'sub-06', 'sub-13', 'sub-19'])

| Test | n | Mean | SD | t | p raw | Cohen's d | 95% CI |
|---|---|---|---|---|---|---|---|
| Report vs chance | 31 | 0.1039 | 0.0304 | -1.313 | 0.1992 | -0.236 | [0.0928, 0.1151] |
| No_Report vs chance | 31 | 0.0932 | 0.0451 | -2.212 | 0.0347 | -0.397 | [0.0766, 0.1097] |
| Report − No_Report vs 0 | 31 | 0.0108 | 0.0586 | 1.022 | 0.3148 | 0.184 | [-0.0107, 0.0322] |

Descriptive only; not Holm-corrected; not a confirmatory claim.
