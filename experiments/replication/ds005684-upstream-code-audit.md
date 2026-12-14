# ds005684 upstream analysis-code availability audit

## Result

**Status: COMPLETE TREE INVENTORY; ANNEX PAYLOADS ACQUIRED AND HASH-VERIFIED VIA GRAPHQL API ROUTE (2026-12-14); SOURCE-CODE AUDIT COMPLETE; BEHAVIORAL REPRODUCTION NOT DONE; NEURAL DATA NOT ACQUIRED.**

The pinned OpenNeuro Git mirror commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0` contains exactly four entries under `code/`: two fMRI-analysis MATLAB scripts and two task scripts. All four entries are Git symlinks into `.git/annex/objects/`; none of the four Git blobs contains executable source code.

This audit covers both subdirectories in the pinned `code/` tree and fetches all four Git blobs to resolve their symlink targets. The annex keys identify expected payload sizes and SHA-256E digests. On 2026-12-14, all four payload bytes were acquired via the OpenNeuro GraphQL API `urls` field (which returns S3 URLs pinned with `versionId` parameters) and independently hash-verified against the annex keys. The earlier no-credential CI probes (§"Direct retrieval probes") failed because they constructed S3 URLs without `versionId`; the GraphQL API provides the correct versionId-pinned URLs.

## Exact pinned tree inventory

| Path | Git blob SHA | Annex key | Expected bytes |
|---|---|---|---:|
| `code/fmri_analysis/job_preprocess_ColSim_verXXXX.m` | `2fc72aca59b5b8d78e3c17efa4badb08aa0f8db8` | `SHA256E-s13264--a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c.m` | 13,264 |
| `code/fmri_analysis/set_general_info_ColSim.m` | `3406fff5e5c875a881a72320265c540fda1d9933` | `SHA256E-s4954--79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c.m` | 4,954 |
| `code/task/task_0212_block1_CB1.sce` | `1136b8ee2fde2033b8762e9eff82e9e357c3087d` | `SHA256E-s31631--b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f.sce` | 31,631 |
| `code/task/task_0212_block1_CB2.sce` | `f6b0728c728a29cc85f67b4800c9d20973a3c9b4` | `SHA256E-s31636--e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0.sce` | 31,636 |

The four blob contents were fetched. Each is a relative path into the annex object store. The Git blob SHA therefore identifies the symlink text, not the MATLAB/Psychtoolbox payload.

## Direct retrieval probes (2026-12-12)

Two no-credential CI probes were added to test the configured annex remotes against all four exact object keys. Each probe attempted only these small code objects and would retain a payload only after exact byte-count and SHA-256E digest verification.

| Remote | Objects attempted | Verified | Result |
|---|---:|---:|---|
| S3-PUBLIC — `s3.amazonaws.com/openneuro.org/ds005684/` | 4 | 0 | All four requests returned HTTP 404 |
| S3-BACKUP — `storage.googleapis.com/openneuro-production/ds005684/` | 4 | 0 | All four requests returned HTTP 403 |

- S3-PUBLIC probe workflow: https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/48971622515
- S3-BACKUP probe workflow: https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/48971986638
- Both reports are retained as workflow artifacts. Neither run acquired a payload.
- These results establish failure of the tested anonymous URL requests, not absence of the objects from the remote. The URL layout was inferred from the annex key and remote metadata; a 404 may reflect an incorrect object-key layout as well as an unavailable object.
- The backup's 403 is consistent with access being restricted, but does not independently prove which authorization mechanism is required.

## Access-path finding

The official OpenNeuro Git documentation states that dataset Git access requires authentication; anonymous clones of public datasets are described as a future capability. It distinguishes Git metadata from annexed file content: annex objects are retrieved through configured remotes, not by cloning Git alone. The official CLI documentation specifies login, snapshot download, and then `git-annex get` or `datalad get` to retrieve annexed payloads.

The public GitHub mirror and pinned Git commit therefore do not establish that source payloads or NIfTI data are available through that mirror. The no-credential probes did not retrieve the four code files. The next valid route is an authenticated OpenNeuro CLI/DataLad retrieval or a remote URL/credential configuration supplied by an authorized dataset user.

## What this establishes — and what it does not

Established:
- the complete pinned `code/` directory inventory has four entries;
- two entries are fMRI-analysis MATLAB scripts and two are task scripts, based on their names and paths only;
- all four Git entries are annex-backed symlinks;
- the annex keys encode expected sizes and SHA256E digests as listed above;
- the tested anonymous S3-PUBLIC requests returned 404 and tested GCS backup requests returned 403.

Not established:
- the contents or correctness of any source script;
- whether the objects are absent from either remote;
- whether authenticated retrieval succeeds;
- software/toolbox versions or preprocessing parameters;
- whether the scripts reproduce the paper's tables or figures;
- the exact BZ-248/BZ-257 behavioral estimand;
- any neural result or NIfTI analysis.

## Required next action

After authenticated retrieval of the pinned ds005684 v1.0.1 annex objects:
1. Retrieve the two fMRI-analysis MATLAB payloads and both task source files.
2. Preserve each path, annex key, actual byte count, SHA-256, retrieval log, and source commit.
3. Verify the payload digest against the annex key before inspection.
4. Audit scripts line by line and map code to paper methods/results: preprocessing, motion exclusions, event timing, dummy-volume handling, GLM design/contrasts, ROI/voxel definitions, figures/tables, and behavioral pair construction/aggregation.
5. Retrieve NIfTI only after confirming the required snapshot, remote availability, storage budget, and hashes; do not start neural analysis on pointer files.

Do not infer script behavior from filenames or annex keys. If retrieval fails, retain the blocker explicitly. Metadata inspection is not source acquisition; source acquisition is not reproduction; reproduction is not independent replication.

## References

- Pinned source tree: https://github.com/OpenNeuroDatasets/ds005684/tree/87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0/code
- Dataset paper: https://www.nature.com/articles/s41597-025-04511-0
- OpenNeuro Git / annex documentation: https://openneuro.readthedocs.io/git.html
- OpenNeuro CLI documentation: https://docs.openneuro.org/packages/openneuro-cli.html

## git-annex branch and remote metadata

The upstream GitHub mirror exposes a `git-annex` branch at commit `99ceb0922e620b474e4570df29863044229687df`. Its complete recursive tree contains 1,811 entries. This branch contains annex location logs and remote configuration, not the payload store itself.

For the four code annex keys, corresponding `.log` records list three annex UUIDs, with the most recent record marking the OpenNeuro UUID unavailable in that clone and the S3 UUIDs as known locations. The branch's `remote.log` maps:
- `c37a5075-03e9-4379-a8fa-1571cafad3f8` to `s3-PUBLIC`, bucket `openneuro.org`, host `s3.amazonaws.com`, prefix `ds005684/`, public URL `https://s3.amazonaws.com/openneuro.org`;
- `bb8cacd4-2140-46e9-999f-9ec03edb64fb` to `s3-BACKUP`, bucket `openneuro-production`, host `storage.googleapis.com`, prefix `ds005684/`, configured `public=no`;
- `ad44adc1-d36a-4877-ba4c-6ad44acd1396` to the OpenNeuro remote.

A remote declaration or location log is not proof of anonymous object access. The two direct probes above narrowed the blocker but did not acquire the payloads.


## Authenticated acquisition workflow prepared

A repository workflow is now available at:
`.github/workflows/ds005684-authenticated-source-acquisition.yml`

It is deliberately limited to the four small source-code annex objects; it does not download NIfTI data. It:
1. requires the repository Actions secret `OPENNEURO_API_KEY` (the key must never be pasted into an issue, commit, or chat);
2. uses the official OpenNeuro CLI login flow;
3. downloads the dataset and checks out snapshot tag `1.0.1`;
4. retrieves only the four listed code paths through git-annex;
5. checks exact byte counts and SHA-256 digests against the annex keys;
6. uploads an artifact only if all four files pass verification.

**The workflow has been committed but has not been run successfully** because the repository does not yet have the user's OpenNeuro API key configured as an Actions secret. To proceed, sign in to OpenNeuro, create an API key from the account's key-generation page, then add it in the repository's Settings → Secrets and variables → Actions → New repository secret, using the name `OPENNEURO_API_KEY`. Then run the workflow manually from Actions → “ds005684 authenticated source-code acquisition” → Run workflow.

Official instructions: OpenNeuro CLI authentication and annex retrieval are documented at https://docs.openneuro.org/packages/openneuro-cli.html and https://docs.openneuro.org/git.html. These docs confirm that the CLI accepts `OPENNEURO_API_KEY`, that dataset downloads create a DataLad dataset, and that annexed payloads require `git annex get` or `datalad get`.

---

## Source-code acquisition and audit (2026-12-14)

### Acquisition route

All four source-code payloads were acquired via the OpenNeuro GraphQL API at `https://openneuro.org/crn/graphql`. The API's `snapshot.files(recursive: true)` field returns a `urls` array for each file containing S3 URLs with `versionId` query parameters. Downloads from these versionId-pinned URLs succeeded; the earlier CI probes that failed (§"Direct retrieval probes") constructed S3 URLs without `versionId`, which explains the 404 responses.

This route does not require `OPENNEURO_API_KEY` for public datasets; the GraphQL API is publicly accessible. The authenticated CLI workflow (§"Authenticated acquisition workflow prepared") remains a valid alternative route.

### Hash verification (independently recomputed 2026-12-14)

| Path | Expected bytes | Actual bytes | Expected SHA-256 | Actual SHA-256 | Status |
|---|---:|---:|---|---|---|
| `code/fmri_analysis/job_preprocess_ColSim_verXXXX.m` | 13,264 | 13,264 | `a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c` | `a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c` | PASS |
| `code/fmri_analysis/set_general_info_ColSim.m` | 4,954 | 4,954 | `79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c` | `79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c` | PASS |
| `code/task/task_0212_block1_CB1.sce` | 31,631 | 31,631 | `b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f` | `b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f` | PASS |
| `code/task/task_0212_block1_CB2.sce` | 31,636 | 31,636 | `e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0` | `e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0` | PASS |

All four files pass byte-count and SHA-256 verification against their git-annex keys.

### Source-code findings with line references

The following findings are from line-by-line inspection of the verified source files. Line numbers refer to the deposited source files.

#### set_general_info_ColSim.m (138 lines)

| Parameter | Value | Line | Evidence |
|---|---|---|---|
| `Ntrial` | 82 | L36 | `Ntrial = 82; % # of trials in each run` |
| `Ndata` | 862 | L37 | `Ndata = 862; % () Number of EPI volumes for each run` |
| `Nrun` | 4 | L39 | `Nrun = 4;` |
| `TR` | 1 sec | L43 | `TR = 1; % time of repetition [sec]` |
| `Nslice` | 45 | L44 | `Nslice = 45;` |
| `Ndiscard` | 30 | L46 | `Ndiscard = 30; % # of itinial EPI volumes not used for analyses` |
| `referenceSlice` | 1 | L54 | `referenceSlice = 1;` |
| `resamp_epi` | [2 2 2] mm | L55 | `resamp_epi = [2 2 2];` |
| `fwhm_smooth` | [4 4 4] mm | L57 | `fwhm_smooth = [4 4 4];` |
| `Nnuisance` | 6 | L92 | `Nnuisance = 6;` |

The script is PC-locked (L14–27): it checks `getenv('username')` against anonymized PC names and calls `error('Your PC was registered for this analysis')` on unregistered machines. The original preprocessing cannot be rerun without modifying this script.

Contrast definitions are loaded from an external Excel file `regressors.xlsm` (L85–86) that is NOT deposited in the dataset.

#### job_preprocess_ColSim_verXXXX.m (257 lines)

Subject list at L4: 35 subjects `'01'` through `'35'` (confirmed).

Preprocessing pipeline (SPM matlabbatch):
- Realign (L23–52): quality=0.9, sep=4, fwhm=5, rtm=1, interp=2
- Slice timing (L55–78): nslices=45, tr=1, ta=TA, so=sliceOrder, refslice=1
- Coregistration (L83–100): cost_fun='nmi', sep=[4 2], fwhm=[7 7]
- Segmentation (L102–148)
- Normalize 3D (L149–171)
- Brain mask (L172–195)
- Normalize EPI (L196–227): bb=[-78 -112 -70; 78 76 85], vox=[2 2 2], interp=4
- Smooth EPI (L233–257): fwhm=[4 4 4]

No motion exclusion criteria are defined in this script. The published paper states four participants were excluded for excessive head motion; the threshold is not in the deposited code.

No GLM fitting in this script. GLM configuration would use the external `regressors.xlsm` file.

#### task_0212_block1_CB1.sce (893 lines)

Author: Takahiro Hirao, June 2021 (L1).

Trial-type mapping (L3): `circle -> report trial; squre -> no report trial`.

PCL program (L443–893):
- `n_trial = 82` (L482)
- `report[82]` array (L486): values 1 (report), 2 (no-report), 9999 (first trial)
- `report[1]=9999` (L488): the first trial's report-type is 9999, which matches neither `==1` nor `==2` in the conditional logic (L656, L658, L696, L707, L711). The evaluation phase is therefore skipped for trial 1. `res_sel` is forced to 9999 (L824). This is a task-control variable, not a score_eval value. The events.tsv records the actual `report_type` (Report or No_Report) for trial 1, not the source-code `report[]` array value.
- `current_trial == 1` forces `res_sel = 9999` (L824): no response is recorded by the task script for the first trial. However, the events.tsv may still contain a score_eval for the first trial (see §"Full-dataset sentinel audit" below for observed first-trial scores).

Response selection logic (L748–780) produces these `res_sel` values:
- Integers {-4, -3, -2, -1, 1, 2, 3, 4}: valid ratings from response-area quadrants
- `res_sel = 8000` (L753, L770): "clicked at the out of range" / center — **NOT documented in events.json**
- `res_sel = 9000` (L774): "moved cursor, but did not click"
- `res_sel = 9999` (L777): "did not move and click"

#### task_0212_block1_CB2.sce (893 lines)

Counterbalanced version. The only semantic difference from CB1 is the bitmap-to-trial-type mapping (L185, L190 swapped). The `conditions[]`, `jits[]`, `report[]`, and `onsets[]` arrays (L488–569) are identical between CB1 and CB2.

### Discrepancy: 8000 sentinel value

The source code assigns `res_sel = 8000` for out-of-range clicks (L753: `res_sel = 8000; # clicked at the out of range`; L770: `res_sel = 8000; # c`). However, the events.json sidecar for `score_eval` documents only 9000 and 9999:

> "Color similarity rating score on a scale from -4 to 4. 9000 indicates the participant moved the cursor but did not submit a response. 9999 indicates a No_Report trial (no rating required)."

The 8000 value is NOT documented in events.json. In the one events file inspected (sub-01 ses-01), no 8000 values appear. It is unknown whether 8000 appears in other participants' events files. If it does, a valid-score filter that excludes only `>= 9000` would incorrectly include 8000 values.

A conservative valid-score filter should exclude `score_eval >= 8000` (covering 8000, 9000, and 9999). The events.json description ("scale from -4 to 4") is slightly imprecise: the source code shows 0 is not a producible rating; valid ratings are {-4, -3, -2, -1, 1, 2, 3, 4}.

### Missing scoring pipeline

The deposited source code does NOT contain the behavioral scoring and aggregation pipeline. The `code/` directory contains only task presentation scripts and fMRI preprocessing scripts. No script is deposited that reads events.tsv files and computes correlations. The candidate behavioral reconstruction (see `ds005684-candidate-behavioral-reconstruction-2026-12-12.md`) reimplements the scoring pipeline from the events.json semantics and paper rules, not from deposited analysis code.

### What this source-code audit establishes — and what it does not

Established:
- all four source-code payloads are authentic (SHA-256 verified against annex keys);
- the source code confirms the first-trial dummy rule (`report[1]=9999`, L488, L824);
- the source code confirms the 9000/9999 sentinel semantics (L774, L777);
- the source code reveals an undocumented 8000 sentinel (L753, L770);
- preprocessing parameters are extracted with line references;
- the contrast definitions are in an external `regressors.xlsm` file not deposited;
- the scoring pipeline is not deposited.

Not established:
- ~~whether 8000 appears in any events.tsv file (only one file inspected)~~ **RESOLVED: 8000 appears in 0 of 140 files (0 of 11,340 trials); see §"Full-dataset sentinel audit" below**
- whether the original BZ-248/BZ-257 analysis used the same valid-score filter;
- any neural result or NIfTI analysis;
- whether the preprocessing pipeline reproduces the paper's figures or tables.

---

## Full-dataset sentinel audit (2026-12-14)

### Method

All 140 events.tsv files from ds005684:1.0.1 were downloaded via the OpenNeuro GraphQL API with S3 versionId-pinned URLs. Each file's git blob SHA-1 was verified against the API-provided ID. All 140/140 files passed verification. A sentinel audit script (`ds005684_sentinel_audit.py`) counted every occurrence of 8000, 9000, 9999, valid ratings, and unexpected values across all 11,340 trials, separated by Report/No_Report trial type and first-trial/subsequent-trial position. Unit tests (`test_ds005684_sentinel_audit.py`) cover all sentinel classification cases.

### Result: 8000 does NOT appear in any events.tsv file

| Sentinel | Total | In Report | In No_Report | First trial | Subsequent |
|---|---:|---:|---:|---:|---:|
| 8000 | **0** | 0 | 0 | 0 | 0 |
| 9000 | 290 | 114 | 176 | 6 | 284 |
| 9999 | 5,510 | 16 | 5,494 | 35 | 5,475 |
| Valid ratings | 5,540 | 5,540 | 0 | 99 | 5,441 |
| Unexpected values | **0** | — | — | — | — |

**Zero occurrences of 8000 across all 140 files, 11,340 trials, and 22,680 event rows.** Zero unexpected values. The 8000 code exists in the source code (L753, L770) as a possible response for out-of-range clicks, but no participant ever triggered it during the experiment.

### Valid rating distribution (across all 140 files)

| Rating | Count |
|---|---:|
| -4 | 839 |
| -3 | 875 |
| -2 | 599 |
| -1 | 511 |
| 1 | 652 |
| 2 | 667 |
| 3 | 725 |
| 4 | 672 |
| **Total** | **5,540** |

The value 0 does not appear in any file, confirming the source-code finding that 0 is not a producible rating.

### First-trial score distribution (across all 140 files)

The 140 first trials (trial position 1) have the following score_eval distribution:

| Score | Count | Meaning |
|---|---:|---|
| -4 | 22 | Valid rating (Report trial) |
| -3 | 30 | Valid rating (Report trial) |
| -2 | 13 | Valid rating (Report trial) |
| -1 | 11 | Valid rating (Report trial) |
| 1 | 16 | Valid rating (Report trial) |
| 2 | 4 | Valid rating (Report trial) |
| 3 | 3 | Valid rating (Report trial) |
| 9000 | 6 | Moved cursor, no click (Report trial) |
| 9999 | 35 | No_Report trial (no rating required) |

Total: 99 + 6 + 35 = 140 first trials.

The source code sets `report[1]=9999` (L488), which is a task-control variable causing the evaluation phase to be skipped. However, the events.tsv records the actual `report_type` (Report or No_Report) for each trial, including trial 1. The 105 first trials with `report_type=Report` have score_eval values reflecting actual participant responses (99 valid + 6 cursor-moved). The 35 first trials with `report_type=No_Report` have score_eval=9999.

The 5,540 total valid ratings = 99 (first trial) + 5,441 (subsequent trials). The existing event QA on `main` reports 5,441 valid Report trials because it excludes the first trial from behavioral denominators (matching the paper's Table 3 procedure). The sentinel audit reports both counts separately for transparency.

The paper excludes the first trial from behavioral analysis because the similarity judgment requires comparing the current color to the previous color, which does not exist for trial 1. This is a behavioral-analysis exclusion, not a data-quality exclusion.

### Multi-rule behavioral analysis

A four-rule sensitivity analysis (`ds005684_sentinel_behavioral.py`) was run to determine whether the 8000 discovery affects the candidate behavioral reconstruction. All rules use the paper's first-trial exclusion (5,441 included valid ratings after exclusion) and equal-participant-weighted aggregation, matching the existing candidate reconstruction (`ds005684_behavioral_reanalysis.py`).

| Rule | Description | Included scores | Excluded scores | Group Spearman | Group Pearson | Mean Ind. Spearman | Split-half Pearson | Bootstrap CI 95% |
|---|---|---:|---:|---|---|---|---|---|
| A | Existing candidate (exclude 9000, 9999; first trial excluded) | 5,441 | 124 | 0.8251 | 0.8472 | 0.7594 | 0.8942 | [0.7988, 0.8395] |
| B | Exclude all three sentinels (8000, 9000, 9999; first trial excluded) | 5,441 | 124 | 0.8251 | 0.8472 | 0.7594 | 0.8942 | [0.7988, 0.8395] |
| C | Paper inclusion rule (first trial excluded; Report valid with score in VALID_RATINGS) | 5,441 | 124 | 0.8251 | 0.8472 | 0.7594 | 0.8942 | [0.7988, 0.8395] |
| D | 8000 treated as valid (hypothetical counterfactual; first trial excluded) | 5,441 | 124 | 0.8251 | 0.8472 | 0.7594 | 0.8942 | [0.7988, 0.8395] |

**All four rules produce identical results** because 8000 appears in zero events.tsv files. The 8000 discovery does NOT change the behavioral reconstruction.

**Match with existing candidate reconstruction:** Rule A's statistics exactly match the existing candidate reconstruction on `main` (`ds005684_behavioral_reanalysis.py`, commit `8df626b5744674a7357cbff443181c73c7c7d0a7`):

| Statistic | Existing candidate | Sentinel Rule A | Match |
|---|---|---|---|
| Group Spearman (equal-weighted, off-diagonal 36) | 0.8251 | 0.8251 | YES |
| Group Pearson (equal-weighted, off-diagonal 36) | 0.8472 | 0.8472 | YES |
| Mean individual Spearman | 0.7594 | 0.7594 | YES |
| Split-half Pearson | 0.8942 | 0.8942 | YES |
| Bootstrap CI 2.5% | 0.7988 | 0.7988 | YES |
| Bootstrap CI 97.5% | 0.8395 | 0.8395 | YES |

The previous version of this audit reported different values (0.8108, 0.8424, 0.7563, 0.894) because it used pooled trial-weighted aggregation instead of equal-participant-weighted aggregation, and did not properly implement the first-trial exclusion. These methodological errors have been corrected.

**Bootstrap details (Rule A, 10,000 resamples, seed 20261212):**
- Resampling unit: participants (35 participants resampled with replacement)
- Statistic recomputed per replicate: equal-participant-weighted group Spearman (off-diagonal 36 pairs)
- Successful resamples: 10,000
- Bootstrap mean: 0.8207
- Bootstrap std: 0.010913
- Unique values: 162
- Percentiles: p1=0.794, p5=0.8025, p25=0.8132, p50=0.8203, p75=0.8276, p95=0.8371, p99=0.8443

The bootstrap is non-degenerate: 162 unique values across 10,000 resamples, with a standard deviation of 0.0109 and a percentile spread from 0.794 (p1) to 0.8443 (p99).

### Interpretation

1. **The 8000 code is a source-code artifact that was never triggered in practice.** The response-area logic (L748–780) can produce 8000 when a participant clicks outside the valid area, but this did not occur for any participant in any trial.
2. **The events.json sidecar is correct** in documenting only 9000 and 9999, because these are the only sentinel values that actually appear in the data.
3. **The valid-score filter `>= 9000` is sufficient.** Including 8000 in the exclusion (`>= 8000`) is harmless but unnecessary; it would not change any result.
4. **The existing candidate behavioral reconstruction is NOT affected** by the 8000 discovery. No reanalysis is needed. The sentinel analysis reproduces the existing candidate's statistics exactly when using the same aggregation method and first-trial exclusion.
5. **BZ-248 remains PROVISIONAL / NOT REPRODUCED.** The sentinel audit confirms the data integrity but does not reproduce the original BZ-248/BZ-257 statistical analysis. The candidate reconstruction is not an exact reproduction of the original analysis; the original scoring code is not deposited.

### Deliverables

- Script: [`ds005684_sentinel_audit.py`](ds005684_sentinel_audit.py)
- Tests: [`test_ds005684_sentinel_audit.py`](test_ds005684_sentinel_audit.py)
- Behavioral analysis: [`ds005684_sentinel_behavioral.py`](ds005684_sentinel_behavioral.py)
- Per-file counts: [`results/ds005684-event-audit/sentinel-audit-by-file.csv`](results/ds005684-event-audit/sentinel-audit-by-file.csv)
- Summary: [`results/ds005684-event-audit/sentinel-audit-summary.json`](results/ds005684-event-audit/sentinel-audit-summary.json)
- Behavioral results: [`results/ds005684-event-audit/sentinel-behavioral-analysis.json`](results/ds005684-event-audit/sentinel-behavioral-analysis.json)
- Unexpected values: [`results/ds005684-event-audit/sentinel-audit-unexpected.csv`](results/ds005684-event-audit/sentinel-audit-unexpected.csv) (empty — no unexpected values found)
