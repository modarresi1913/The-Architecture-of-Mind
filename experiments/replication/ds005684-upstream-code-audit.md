# ds005684 upstream analysis-code availability audit

## Result

**Status: COMPLETE TREE INVENTORY; ANNEX PAYLOADS NOT ACQUIRED.**

The pinned OpenNeuro Git mirror commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0` contains exactly four entries under `code/`: two fMRI-analysis MATLAB scripts and two task scripts. All four entries are Git symlinks into `.git/annex/objects/`; none of the four Git blobs contains executable source code.

This audit covers both subdirectories in the pinned `code/` tree and fetches all four Git blobs to resolve their symlink targets. The annex keys identify expected payload sizes and SHA-256E digests, but the payload bytes have not been downloaded or independently verified.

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
