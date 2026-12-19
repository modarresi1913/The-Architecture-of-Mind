# Next execution task: official BIDS validation and independent neural-analysis audit

**Status: READY FOR EXECUTION — NOT RUN BY THIS commit.**
**Do not download the dataset again unless the existing 140 payloads fail an on-disk integrity check.**
**Do not merge PR #15.**

## A. Preserve and verify the existing dataset

Expected location from the latest operator report: `/tmp/my-project/ds005684/`.

1. Confirm the directory exists in the active execution environment.
2. Count physical `*_bold.nii.gz` files (not symlinks or annex pointers): expected 140.
3. Recompute SHA-256 for all 140 files against the existing acquisition manifest. Record expected and observed hash, byte size, file type, and pass/fail per file.
4. Do not delete, move, overwrite, or redownload the existing payloads.
5. Record filesystem capacity and free space. If the path is absent because the sandbox was recycled, report BLOCKED and locate the persistent copy before considering recovery.

Output: `existing-payload-audit.json`, `existing-payload-audit.csv`, `existing-payload-audit.md`.

## B. Run the official BIDS Validator

The previously reported 15/15 checks are custom structural checks. They do NOT substitute for the official BIDS Validator.

1. Identify and pin an exact stable official BIDS Validator release and installation source. Record version and package/container digest.
2. Run the official validator against the complete dataset root (not a subset).
3. Preserve unedited machine-readable JSON, stdout, stderr, command, exit code, environment, and timestamp.
4. Enumerate every validator error and warning. Adjudicate each warning individually with a reason and evidence. Do not silently suppress or downgrade issues.
5. If installation/network/CLI failure prevents execution, mark official BIDS validation BLOCKED. The custom 15/15 check may remain PASS, but Gate 3 overall must not be described as official-validator PASS.
6. Confirm the validator version and schema are compatible with the invocation. Do not rely on an assumed CLI syntax.

Output directory: `experiments/replication/results/ds005684-official-bids-validator/`.

## C. Audit and independently reproduce neural analysis

The repository currently contains reported neural outputs, including null decoding results. Their presence does not prove that the analysis was validly run. Reconstruct the provenance from the actual source scripts, configurations, logs, and outputs.

For every A1, A2-Report, A2-No-Report, and A3 analysis:

1. Identify exact input files and their SHA-256 hashes.
2. Identify preprocessing software, versions, parameters, masks/ROIs, exclusions, and participant/run counts.
3. Identify the exact target labels and class balance.
4. Document train/test separation at participant and run level. Detect leakage from repeated trials, sessions, preprocessing, feature selection, or hyperparameter tuning.
5. Document cross-validation folds, grouping strategy, random seeds, and all nested selection steps.
6. Define chance level mathematically for the actual task and label distribution. Do not assume 0.10 or 0.11 is chance without justification.
7. Document permutation scheme, number of permutations, exchangeability assumptions, p-value calculation, and multiple-comparison family/correction.
8. Recompute all reported metrics from source data using a clean, reproducible script/environment. Where possible, reproduce results independently of the original implementation.
9. Preserve null, failed, and ambiguous results. Do not select only significant analyses or tune the pipeline to improve accuracy.
10. If preprocessing outputs or source inputs cannot be found, label the corresponding result UNVERIFIED/BLOCKED, not reproduced.

Output directory: `experiments/replication/results/ds005684-neural-independent-audit/`.

Required artifacts:
- `analysis-provenance.md`
- `environment-lock.txt` or equivalent lockfile
- `input-manifest.csv`
- `analysis-config.json`
- `reproduction-results.json`
- `permutation-and-correction-audit.md`
- `leakage-audit.md`
- `reproduction-log.txt`
- `SHA256SUMS`

## D. Gate status and reporting

Use these labels precisely:

- Gate 1: PASS only with snapshot identity evidence.
- Gate 2: PASS only with complete payload manifest and all 140 hashes verified.
- Gate 3 custom structural audit: PASS if all 15 checks are evidenced.
- Gate 3 official BIDS Validator: separate PASS/FAIL/BLOCKED status.
- Gate 4: PASS only with event-file audit and count reconciliation.
- Gate 5: keep BZ-248 PROVISIONAL / NOT REPRODUCED until the original estimand and reconstruction are independently matched.
- Gates 6–8: do not call complete based on a summary JSON alone. Require source, environment, logs, and independently reproducible outputs.

Update the gate matrix only from evidence. Commit compact audit artifacts and scripts, never the 36 GiB raw BOLD payloads. Push to `research/ds005684-full-neural-validation` and update PR #15. Keep PR in Draft pending independent review.

## E. Required final report

Report exact dataset path, 140-file count, hashes, official validator version, full validator issue list, custom-check results, analysis scripts and input hashes, CV/leakage design, chance level, permutations, correction method, reproduced metrics, discrepancies, artifact paths, commit SHA, and gate statuses.

No claim that the hard problem is solved or that these analyses establish phenomenal consciousness. The null results must remain visible and be interpreted narrowly.
