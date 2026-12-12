# ds005684 upstream analysis-code availability audit

## Result

**Status: COMPLETE TREE INVENTORY; ANNEX PAYLOADS NOT ACQUIRED.**

The pinned OpenNeuro Git mirror commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0` contains exactly four entries under `code/`: two fMRI-analysis MATLAB scripts and two task scripts. All four entries are Git symlinks into `.git/annex/objects/`; none of the four Git blobs contains executable source code.

This audit now covers both subdirectories in the pinned `code/` tree and fetches all four Git blobs to resolve their symlink targets. The annex keys identify the expected payload sizes and SHA-256E digests, but the payload bytes have not been downloaded or independently verified.

## Exact pinned tree inventory

| Path | Git blob SHA | Annex key | Expected bytes |
|---|---|---|---:|
| `code/fmri_analysis/job_preprocess_ColSim_verXXXX.m` | `2fc72aca59b5b8d78e3c17efa4badb08aa0f8db8` | `SHA256E-s13264--a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c.m` | 13,264 |
| `code/fmri_analysis/set_general_info_ColSim.m` | `3406fff5e5c875a881a72320265c540fda1d9933` | `SHA256E-s4954--79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c.m` | 4,954 |
| `code/task/task_0212_block1_CB1.sce` | `1136b8ee2fde2033b8762e9eff82e9e357c3087d` | `SHA256E-s31631--b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f.sce` | 31,631 |
| `code/task/task_0212_block1_CB2.sce` | `f6b0728c728a29cc85f67b4800c9d20973a3c9b4` | `SHA256E-s31636--e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0.sce` | 31,636 |

The four blob contents were fetched. Each is a relative path into the annex object store. The Git blob SHA therefore identifies the symlink text, not the MATLAB/Psychtoolbox payload.

## Access-path finding

The official OpenNeuro Git documentation states that dataset Git access requires authentication; anonymous clones of public datasets are described as a future capability. It also distinguishes Git metadata from annexed file content: annex objects are retrieved through the configured OpenNeuro S3 special remote, not by cloning Git alone. The official CLI documentation specifies login, snapshot download, and then `git-annex get` or `datalad get` to retrieve annexed payloads.

Consequently, a public GitHub mirror and a pinned Git commit do not establish that the source payloads or NIfTI data are available through that mirror. The correct next route is authenticated OpenNeuro CLI/DataLad retrieval, or a confirmed reachable annex remote. No credentials are present in this audit environment, and no annex payload retrieval is claimed.

## What this establishes — and what it does not

Established:
- the complete pinned `code/` directory inventory has four entries;
- two entries are fMRI-analysis MATLAB scripts and two are task scripts, based on their names and paths only;
- all four Git entries are annex-backed symlinks;
- the annex keys encode expected sizes and SHA256E digests as listed above.

Not established:
- the contents or correctness of any source script;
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


## Additional discovery: the git-annex branch is present

The upstream GitHub mirror exposes a `git-annex` branch at commit
`99ceb0922e620b474e4570df29863044229687df`. Its complete recursive tree contains 1,811 entries. This branch is not the payload store itself, but it contains the annex location logs and remote configuration needed to determine where payload retrieval should occur.

For the four code annex keys, the branch contains corresponding `.log` records. Each record lists the same three annex UUIDs, with the most recent record marking the OpenNeuro UUID unavailable in that clone and the S3 UUIDs as known locations. The branch's `remote.log` maps:
- `c37a5075-03e9-4379-a8fa-1571cafad3f8` to `s3-PUBLIC`, bucket `openneuro.org`, host `s3.amazonaws.com`, prefix `ds005684/`, public URL `https://s3.amazonaws.com/openneuro.org`;
- `bb8cacd4-2140-46e9-999f-9ec03edb64fb` to `s3-BACKUP`, bucket `openneuro-production`, host `storage.googleapis.com`, prefix `ds005684/`, configured `public=no`;
- `ad44adc1-d36a-4877-ba4c-6ad44acd1396` to the OpenNeuro remote.

The remote configuration records the S3-PUBLIC remote as `public=no` despite its name and public URL field. This is not sufficient to conclude that anonymous object access succeeds. A direct attempt to open a guessed object URL through the web retrieval interface did not return the object. No payload was downloaded, and no digest verification was performed.

### Consequence

The blocker is now narrower and actionable: the mirror does publish annex location metadata, including an S3-PUBLIC endpoint and object-prefix convention, but actual object retrieval remains unverified. Next, test the exact git-annex remote retrieval path (preferably with DataLad/git-annex and the pinned dataset clone) and record HTTP/access results. Do not equate a remote declaration or a guessed URL with a successful download.
