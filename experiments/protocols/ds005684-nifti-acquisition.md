# ds005684 NIfTI acquisition and handoff protocol

## Purpose

This document defines the next executable dependency after the 2026-12-12 event-file audit: obtain real BOLD NIfTI payloads for OpenNeuro ds005684 v1.0.1, verify them, and hand them to a pinned preprocessing/analysis pipeline.

**Current status: NOT ACQUIRED.** The Git mirror contains 140 BOLD NIfTI pointer entries. Pointer presence is not payload acquisition. No neural result is reported here.

## Frozen source

- Dataset: OpenNeuro ds005684
- Snapshot: v1.0.1
- DOI: https://doi.org/10.18112/openneuro.ds005684.v1.0.1
- Git mirror: https://github.com/OpenNeuroDatasets/ds005684
- Inspected mirror commit: `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`
- Dataset paper: Hirao et al. (2025), https://www.nature.com/articles/s41597-025-04511-0

Do not silently substitute v1.0.0 or a moving default branch.

## Acquisition environment

Use a machine with adequate disk space and stable access to OpenNeuro's annex object store. The upstream GitHub dataset page currently reports 635 files and approximately 36.5 GB for the full dataset; do not assume the BOLD-only subset size without measuring it. Record OS, DataLad version, git-annex version, OpenNeuro CLI version if used, Python version, and available disk space before acquisition.

### Route A — DataLad from the pinned public mirror

```bash
datalad install -s https://github.com/OpenNeuroDatasets/ds005684.git ds005684
cd ds005684
git checkout 87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0
# Inspect configured remotes and annex availability before retrieval:
git remote -v
git annex info
# Retrieve only the BOLD payloads required by the frozen analysis:
datalad get -J 4 'sub-*/ses-*/func/*_bold.nii.gz'
```

The Git clone alone does not transfer annexed payloads. If the clone has no usable annex remote or retrieval fails, do not claim acquisition. Record the exact error and use Route B rather than silently switching versions.

### Route B — Official OpenNeuro CLI / authenticated remote

OpenNeuro's current documentation describes authenticated Git access and the OpenNeuro CLI/DataLad workflow for annexed files. Set up the official CLI and authenticate according to its current documentation, download the intended snapshot, and retrieve annexed BOLD files with `git-annex get` or `datalad get`. Then verify that the downloaded repository resolves to the pinned v1.0.1 snapshot and commit above. If the CLI download defaults to a different snapshot or does not expose a reproducible snapshot selector, stop and document that limitation; do not use a moving draft as a substitute.

Official instructions: https://docs.openneuro.org/openneuro-packages-openneuro-cli-readme/ and https://docs.openneuro.org/git/.

For either route, do not treat Git-annex pointer text as a NIfTI payload. Do not change the snapshot to make acquisition appear successful.

The command above requests BOLD images only. Anatomical images should be acquired only if the selected registration/preprocessing strategy requires them; record that decision before retrieval. Keep the four participants reported as motion-excluded in the paper in the acquisition/QC audit; do not silently remove them before independent motion QC. The paper's published exclusion is a comparator, not a substitute for reproducing subject/run QC.

## Payload verification

After retrieval, generate a manifest containing, for every requested image:

- relative path and participant/session/task/run identifiers;
- byte size;
- SHA-256 of the actual local payload;
- NIfTI readability result and image dimensions;
- source snapshot commit and acquisition timestamp;
- whether the file is a real NIfTI payload or still an annex pointer.

A file passes acquisition only if it is a readable NIfTI image and its payload hash is computed locally. Git blob IDs and annex keys are provenance metadata, not substitutes for the payload SHA-256.

Example inventory checks:

```bash
find . -type f -name '*_bold.nii.gz' -print
git annex find --include='*_bold.nii.gz'
```

Use a NIfTI reader (for example, nibabel) to open every acquired image and record shape, voxel sizes, affine, and header diagnostics. Preserve errors rather than silently skipping files. Compare the inventory with the pinned BIDS file manifest; explain every missing run.

## BIDS and preprocessing gates

1. Run a pinned BIDS Validator version on the acquired snapshot and archive the complete report.
2. Join each BOLD image to its events TSV and JSON sidecar by exact subject/session/task/run identifiers.
3. Confirm event-volume timing, TR, dummy-volume handling, and the published initial-volume discard rule independently. Do not confuse the paper's initial 30-second fMRI-volume discard with omission of the first behavioral trial.
4. Freeze preprocessing before examining neural-behavioral effects: motion correction, registration strategy, distortion correction if applicable, smoothing, temporal filtering, nuisance regressors, censoring, and QC thresholds.
5. Produce subject/run QC including motion summaries, outlier/censor counts, registration checks, temporal SNR where defensible, and retained trial counts.
6. Apply exclusions transparently. The paper reports four participants excluded from fMRI analysis for excessive motion; report whether independent application of the declared QC rules agrees. Do not force agreement.

## Analysis boundary

The first neural analysis is an observational representational-alignment test, not a test of causal counterfactual geometry and not a test of phenomenal identity.

- Construct run-aware neural estimates without behavioral rating labels.
- Estimate crossvalidated neural dissimilarity (crossnobis where assumptions and design permit; otherwise justify the alternative).
- Build behavioral dissimilarity matrices from independently audited reports, with the exact BZ-248 estimand still unresolved until its original specification is recovered.
- Compare neural prediction against prespecified stimulus-only color baselines and nuisance baselines on held-out runs/participants.
- Keep participant as the inferential unit; do not treat 36 color pairs as independent participants.
- Use nested/fold-local feature selection and preprocessing wherever tuning is required.
- Report uncertainty, permutation validity/exchangeability assumptions, multiplicity control, negative controls, and null results.

A positive result supports only the operational claim that neural representational geometry predicts reported color-similarity geometry beyond specified baselines. It does not derive phenomenal presence, intrinsic qualitative character, or subject unity.

## Handoff package

Commit or archive:

1. acquisition log and exact commands;
2. pinned source commit and dataset DOI;
3. DataLad/git-annex versions and environment lock;
4. expected-vs-acquired file manifest;
5. payload SHA-256 manifest;
6. NIfTI readability/header report;
7. BIDS Validator output;
8. event-to-image join report;
9. subject/run motion and preprocessing QC;
10. frozen model specification, code commit, seeds, raw outputs, and analysis report.

Do not upload raw human imaging data to this repository unless the dataset licence, repository policy, and data governance checks explicitly permit it. The dataset metadata for v1.0.1 declares CC0; preserve that source record and re-check terms at acquisition time. The article's own reuse licence is separate from the dataset licence; do not conflate them.

## Stop conditions

Stop before inferential analysis if the snapshot is ambiguous, payloads remain pointers, hashes are absent, BIDS joins fail, timing is unresolved, or preprocessing/QC decisions are outcome-informed. Record a blocker rather than manufacture a result.

## References

- OpenNeuro dataset and snapshot: https://openneuro.org/datasets/ds005684/versions/1.0.1
- OpenNeuro GitHub mirror (dataset size/file-count overview): https://github.com/OpenNeuroDatasets/ds005684
- DataLad OpenNeuro handbook: https://handbook.datalad.org/en/latest/usecases/openneuro.html
- OpenNeuro CLI documentation: https://docs.openneuro.org/openneuro-packages-openneuro-cli-readme/
- Dataset paper: https://www.nature.com/articles/s41597-025-04511-0
