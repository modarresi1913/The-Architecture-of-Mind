# ds005684 upstream analysis-code availability audit

## Result

**Status: SOURCE FILES IDENTIFIED; PAYLOADS NOT ACQUIRED.**

The pinned public OpenNeuro Git mirror commit
`87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`
contains a `code/` directory. Inspection of the directory tree shows two analysis-related MATLAB entries and task scripts. These entries are Git symlinks into `.git/annex/objects/`; they are not the script contents themselves.

This matters because the upstream dataset paper says that code for the task and fMRI data analysis is available with the dataset. The Git tree inventory alone does not provide those annexed source bytes. We must retrieve and hash the actual source payloads before claiming an audit of the authors' pipeline.

## Exact pinned tree entries inspected

### fMRI analysis

| Path | Git blob SHA | Symlink target / annex key |
|---|---|---|
| `code/fmri_analysis/job_preprocess_ColSim_verXXXX.m` | `2fc72aca59b5b8d78e3c17efa4badb08aa0f8db8` | `SHA256E-s13264--a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c.m` |
| `code/fmri_analysis/set_general_info_ColSim.m` | `3406fff5e5c875a881a72320265c540fda1d9933` | `SHA256E-s4954--79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c.m` |

### Task source

| Path | Git blob SHA | Symlink target / annex key |
|---|---|---|
| `code/task/task_0212_block1_CB1.sce` | `1136b8ee2fde2033b8762e9eff82e9e357c3087d` | `SHA256E-s31631--b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f.sce` |
| `code/task/task_0212_block1_CB2.sce` | `f6b0728c728a29cc85f67b4800c9d20973a3c9b4` | Not yet retrieved in this audit |

The first three symlink blobs were fetched and decoded. Their contents are relative paths into the Git annex object store, not MATLAB/Psychtoolbox source. The fourth task entry was inventoried but its blob target was not fetched in this audit.

## What this establishes — and what it does not

Established:
- the pinned dataset tree includes an fMRI preprocessing job script entry and a general-information MATLAB script entry;
- these are annex-backed symlink entries;
- the Git tree blob SHA identifies the symlink text, not the actual MATLAB script payload;
- the first two annex keys encode expected payload sizes of 13,264 and 4,954 bytes, respectively; the task script key encodes 31,631 bytes.

Not established:
- the contents or correctness of the MATLAB scripts;
- the software/toolbox versions or preprocessing parameters used;
- whether these scripts fully reproduce the paper's tables/figures;
- the exact BZ-248/BZ-257 behavioral estimand;
- any neural result.

## Required next action

After authenticated retrieval of the pinned ds005684 v1.0.1 annex objects, obtain the two fMRI-analysis MATLAB payloads and all task source files. For every file, preserve the path, annex key, actual byte count, SHA-256, retrieval log, and source commit. Then inspect the scripts line by line and build a source-to-paper mapping for:
- preprocessing and motion exclusions;
- event timing and dummy-volume handling;
- GLM design and contrasts;
- ROI/voxel definitions;
- reported tables and figures;
- behavioral pair construction and aggregation, if present.

Do not infer script behavior from filenames or annex keys. If an annex object cannot be retrieved, retain the blocker explicitly.

## References

- Pinned source tree: https://github.com/OpenNeuroDatasets/ds005684/tree/87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0/code
- Dataset paper: https://www.nature.com/articles/s41597-025-04511-0
- OpenNeuro Git / annex documentation: https://docs.openneuro.org/git/
