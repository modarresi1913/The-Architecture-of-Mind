# IR1.1 Interim Status — PRELIMINARY ONLY

**Status label: PRELIMINARY / COMPUTED — NOT SCIENTIFICALLY VALIDATED.**

This note records the interim state of the running IR1.1 analysis (started 2026-12-18T07:02:25 UTC). **No analysis parameter, threshold, statistical method, or selection criterion has been or will be changed based on these interim values.** These values are subject to change until the run completes all 35 participants and outputs are verified.

**Participants completed: 18/35** (all status OK so far; 0 failures, 0 exclusions, 140/140 input BOLD files hash-verified).

Warnings so far are the pre-documented affine mismatches for sub-02, sub-06, sub-13, sub-19 (see spatial-validation.json).

| Participant | Report acc | Report p (perm) | No_Report acc | No_Report p (perm) | RSA R | RSA NR | Elapsed s |
|---|---|---|---|---|---|---|---|
| sub-01 | 0.1389 | 0.2600 | 0.0278 | 1.0000 | -0.02391 | -0.03587 | 851 |
| sub-02 | 0.1111 | 0.6600 | 0.1111 | 0.5800 | 0.031091 | -0.15306 | 1131 |
| sub-03 | 0.0833 | 0.9200 | 0.0833 | 0.7400 | -0.03348 | 0.014349 | 749 |
| sub-04 | 0.1111 | 0.5200 | 0.1111 | 0.5600 | -0.09088 | 0.055008 | 1227 |
| sub-05 | 0.0833 | 0.7800 | 0.0833 | 0.9000 | -0.01195 | -0.07892 | 866 |
| sub-06 | 0.0556 | 0.9600 | 0.0833 | 0.7800 | -0.05979 | -0.09088 | 1238 |
| sub-07 | 0.1111 | 0.5000 | 0.1111 | 0.5800 | -0.20568 | 0.047833 | 837 |
| sub-08 | 0.0833 | 0.9000 | 0.1111 | 0.6400 | -0.19133 | -0.08609 | 694 |
| sub-09 | 0.1389 | 0.4600 | 0.1111 | 0.6000 | -0.07174 | -0.05739 | 702 |
| sub-10 | 0.0833 | 0.8000 | 0.1111 | 0.6000 | -0.17937 | 0.011958 | 824 |
| sub-11 | 0.1111 | 0.6200 | 0.0833 | 0.9200 | -0.11958 | -0.03587 | 592 |
| sub-12 | 0.0833 | 0.8400 | 0.0833 | 0.8200 | -0.10523 | 0.114799 | 521 |
| sub-13 | 0.1667 | 0.2600 | 0.1111 | 0.5000 | 0.095666 | -0.05979 | 644 |
| sub-14 | 0.0833 | 0.8400 | 0.0278 | 1.0000 | -0.20568 | 0.129149 | 490 |
| sub-15 | 0.1111 | 0.7000 | 0.0833 | 0.7200 | -0.09805 | 0.088491 | 689 |
| sub-16 | 0.0833 | 0.8400 | 0.0278 | 0.9600 | -0.15784 | 0.014349 | 1007 |
| sub-17 | 0.1389 | 0.5600 | 0.1111 | 0.4400 | -0.14589 | 0.100449 | 450 |
| sub-18 | 0.0833 | 0.8600 | 0.1944 | 0.0200 | -0.05261 | 0.050224 | 722 |

**Interpretation restriction:** per-participant permutation p-values with N_PERM=50 have a resolution of 1/50 = 0.02; no interim claim of significance or non-significance is made. Group statistics and Holm correction are computed only after all 35 participants finish.

This file will be superseded by `ir1.1-report.md` and `group-results.json` upon run completion.
