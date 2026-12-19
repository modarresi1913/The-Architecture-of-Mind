# Main Repository Audit — 2026-12-19

**Audit ID:** MAIN-AUDIT-2026-12-19-001  
**Audited branch:** `main`  
**Audited commit:** `d65b2606c3624568435b04f010021dd51640f9b5`  
**Audit type:** Read-only inspection of repository state, source files, protocols, results, registers, and GitHub Actions metadata.  
**Book files:** Not modified.  
**Scientific analyses:** Not rerun. This audit does not independently reproduce IR1.1.

## Executive verdict

The repository contains substantial, useful audit infrastructure and preserves important null and unverified outcomes. However, the current `main` branch is **not yet a fully reconciled scientific record**. The most serious defects are cross-document status contradictions, protocol/implementation divergence in IR1.1, unresolved spatial and temporal validity, and a CI state that is not green.

**IR1.1 must remain a limited, exploratory computational reconstruction. It is not a reproduction of the missing original neural analysis, not an independent replication, and not evidence that the hard problem or any E1/E2/E3 target has been resolved.**

## 1. Repository-state findings

### R1 — The authoritative status documents contradict one another

- `evidence/replication-status.csv` records 140/140 BOLD files as SHA-256 verified, 36.20 GiB, with Gate 2 PASS.
- `experiments/datasets/ds005684.md` still says NIfTI payloads have not been acquired or hash-verified, and says participant-level neural analysis has not been performed.
- `evidence/current-status-ledger.md` still labels participant-level ds005684 neural analysis NOT DONE and says payloads were not acquired.
- The later IR1.0/IR1.1 artifacts document a new independent reconstruction, but the older eight-gate matrix and replication register do not reconcile that execution into a single current status.

**Required correction:** preserve historical text as history, but add dated superseding status statements and a single canonical current status. Do not silently rewrite the historical record.

### R2 — Root-level repository reports are stale

- `REPOSITORY_REPORT.md` says the repository was not pushed, GitHub was not created, no workflows had run, and the user must push an initial commit.
- The repository is demonstrably public and populated; `main` is at the audit commit and GitHub Actions have run.
- `README.md` reports 149 files and four workflows, while the current recursive tree contains 269 files and 46 directories. The count is stale.

**Required correction:** label the old report as an archived initial-build report or replace it with a current repository report; update README inventory counts from the actual tree.

### R3 — CI is not green

For merge commit `d65b2606...`:
- Repository Consistency Check: PASS.
- ds005684 acquisition safety tests: PASS.
- Markdown Link Check: FAIL.
- CSV Structure Validation: FAIL.

The available job metadata identifies the failing steps but not the exact offending paths/rows. Therefore this audit does not guess the causes. Retrieve complete job logs and fix the actual failures before claiming CI health.

## 2. IR1.1 scientific and implementation findings

### S1 — The executed permutation count differs from the frozen protocol

- Frozen IR1.1 protocol specifies 200 permutations.
- Implementation constant is `N_PERM = 50`.
- The final report records 50 as deviation D1 and gives a per-subject p-resolution floor of 0.02.
- The protocol addendum documenting D1 was appended after execution. The report says the 50-permutation choice was recorded at launch, but the repository evidence inspected here does not independently establish a time-stamped pre-outcome lock.

**Consequence:** treat D1 as a documented protocol deviation; do not describe the run as fully protocol-conformant. The group-level reported t-tests are separate from the 50-permutation per-subject p-values; do not conflate their inferential resolution.

### S2 — Masking is not what the frozen protocol originally specified

The implementation computes a 40th-percentile mask for each run, intersects the four masks, and applies one common intersection mask to all four runs for each participant. It does not apply four separate per-run masks. The audit and report acknowledge this as D3.

The mask is also calculated using all four runs, including runs later used as test folds. Although label-independent, this is a transductive information channel and is not a strictly train-only feature-selection procedure.

**Consequence:** IR1.1 is not a clean estimate under the originally stated per-run-mask protocol. IR1.2 should use a train-fold-only mask or an independently specified anatomical mask, and test the complete pipeline for leakage.

### S3 — Four participants have invalid cross-run voxel-index correspondence

The methodological audit reports substantial affine differences for sub-02, sub-06, sub-13, and sub-19. Their voxel-index arrays are compared across runs without spatial resampling. A common mask does not correct this geometry.

The exclusion sensitivity analysis is informative but post hoc; it does not repair the primary analysis or prove the affected estimates valid.

**Consequence:** the four participants' decoding results remain CONDITIONAL. IR1.2 must either perform defensible resampling into a common reference space with interpolation/coverage/QC evidence, or exclude these participants from the primary analysis under a prespecified rule and report them separately.

### S4 — The stimulus duration is not adequately justified

The implementation hard-codes `STIM_DURATION = 3.5` seconds. The methodological audit identifies this as undocumented by the analysis protocol/source evidence inspected for IR1.1. This parameter affects the event regressors and therefore the beta estimates.

**Consequence:** no new confirmatory analysis should use 3.5 seconds until it is reconciled against the exact task source and published analysis specification. Run a prespecified duration sensitivity only after the primary duration is sourced and justified.

### S5 — IR1.1 does not reproduce the published preprocessing pipeline

The deposited upstream preprocessing script describes realignment, slice timing, coregistration, segmentation, normalization, smoothing, and six nuisance regressors. IR1.1 instead uses a native-space pipeline with no motion regressors, no slice-timing correction, no smoothing, and no normalization. These choices may be defensible for a separate reconstruction, but they are not equivalent to the paper's original pipeline.

**Consequence:** maintain the label “independent reconstruction”; do not call it reproduction of the published neural analysis. IR1.2 must state whether it targets a deliberately simplified native-space estimand or a closer reconstruction of the paper pipeline.

### S6 — RSA is exploratory and does not use the reconstructed behavioral DSM

The code constructs a circular hue-distance proxy for the behavioral dissimilarity matrix. It explicitly does not load the candidate behavioral reconstruction. The negative Report RSA value is therefore exploratory and cannot support a claim about represented perceptual similarity or phenomenal content.

**Consequence:** exclude RSA from confirmatory claims until the behavioral DSM and its provenance are specified and independently checked.

### S7 — Test count overstates the amount of scientific validation

The IR1.1 audit decomposes 21 tests into 9 substantive synthetic-data checks, 2 weak checks, 2 tautological checks (including a literal `assert True`), and 8 structural/presence/integrity checks. The suite does not establish full end-to-end correctness of the GLM, spatial alignment, event timing, permutation exchangeability, or absence of leakage.

**Consequence:** report test categories, not only “21/21 passed.” Replace tautological tests with tests that exercise actual pipeline behavior. Add end-to-end synthetic tests with known spatial transforms, known event durations, known HRF responses, known null and signal conditions, and deliberate leakage traps.

### S8 — Permutation exchangeability and inference need a stronger justification

The current permutation routine shuffles test labels across the pooled test observations while leaving training labels fixed. The tests do not establish that this shuffle preserves the relevant run/temporal structure or yields a calibrated null for the full analysis pipeline.

**Consequence:** IR1.2 must define the null hypothesis and exchangeability unit explicitly, preserve run/participant structure as required, use a plus-one p-value estimator, and validate type-I error and power in simulated data that reproduce the design's dependencies.

## 3. Dataset and source-provenance findings

### D1 — Payload verification is documented, but storage location and reproducibility must be explicit

The replication register records 140/140 BOLD payloads verified against SHA-256, with payloads on scratch storage and not committed to Git. This is a legitimate integrity record, but a hash manifest does not mean the large payloads are durably archived in this repository.

**Required correction:** identify the authoritative external dataset snapshot, immutable manifest, retrieval route, and exact procedure needed for a clean rerun. Never imply that the BOLD payloads are stored in Git.

### D2 — Canonical BIDS validation remains BLOCKED

The path-pattern check is not equivalent to full dataset-level BIDS validation. Custom structural checks are useful but do not replace the canonical validator. The replication register correctly keeps Gate 3 BLOCKED.

**Required correction:** keep Gate 3 BLOCKED until a pinned canonical validator has run on the exact dataset snapshot and its full output, warnings, errors, and exceptions are preserved.

### D3 — BZ-248 remains provisional

The candidate reconstruction is not an exact reproduction of the original estimand. The original pair set, hue metric, aggregation, split-half definition, and bootstrap specification remain unresolved. The candidate results must not be used as if they were the original published values.

## 4. Evidence status that should be used now

| Item | Current defensible status |
|---|---|
| BOLD payload integrity | 140/140 SHA-256 verified in the recorded acquisition audit; independent rerun of the hash audit not documented |
| Event-file QA | Computed and documented; not equivalent to behavioral reproduction |
| Canonical BIDS validation | BLOCKED |
| BZ-248 behavioral statistics | PROVISIONAL / NOT EXACTLY REPRODUCED |
| IR1.0 | FROZEN exploratory baseline; not reproduction |
| IR1.1 decoding | COMPUTED, NULL under this specific pipeline; protocol deviations and spatial limitations apply |
| IR1.1 RSA | EXPLORATORY proxy analysis only |
| Independent neural replication | NOT COMPLETED |
| E1 / E2 / E3 and hard problem | OPEN / UNRESOLVED |

A null result here means no above-chance decoding evidence was detected by this particular pipeline. It does not establish absence of neural information, absence of experience, or any conclusion about phenomenal consciousness.

## 5. IR1.2 entry criteria — do not start the full run until all pass

1. **Freeze the target estimand:** specify whether IR1.2 is a native-space independent reconstruction or a closer replication of the published pipeline. Do not mix the two.
2. **Resolve stimulus timing:** cite the exact task-source lines and paper specification; justify duration and onset conventions before outcome inspection.
3. **Resolve spatial geometry:** define reference space, registration/resampling, interpolation, coverage thresholds, affine checks, and exclusions. Demonstrate the procedure on synthetic transforms.
4. **Remove test-fold mask leakage:** use training-fold-only masks or an independent anatomical mask; add an adversarial leakage test.
5. **Specify preprocessing:** motion, slice timing, nuisance regressors, smoothing, normalization, censoring, and QC must be explicit. Missing tools must be treated as limitations, not silently replaced.
6. **Lock statistical inference:** define exchangeability, permutation unit, number of permutations, plus-one p calculation, multiple-testing family, confidence intervals, and power/type-I simulations.
7. **Separate confirmatory and exploratory outcomes:** A2 decoding may be primary only if its estimand is fixed; RSA remains exploratory until a validated behavioral DSM is available.
8. **Build real tests:** test end-to-end GLM recovery, known signal and null cases, timing edge cases, affine transforms, fold leakage, rank/conditioning, and permutation calibration.
9. **Freeze and hash before execution:** protocol, code, environment, dataset manifest, seeds, and analysis config must be committed before running the primary analysis.
10. **Independent reproduction:** arrange a clean-checkout rerun by a different analyst or a genuinely independent implementation before any REPLICATED label.

## 6. Immediate repository repair list

1. Reconcile `experiments/datasets/ds005684.md`, `evidence/current-status-ledger.md`, `evidence/replication-status.csv`, and the eight-gate matrix using dated superseding entries.
2. Archive or rewrite the stale `REPOSITORY_REPORT.md`; update the README file/workflow counts.
3. Retrieve full logs for the two failed GitHub Actions runs; fix Markdown-link and CSV failures and rerun CI.
4. Add an explicit IR1.1 entry to the replication register, with the limitations and no-replication status stated above.
5. Keep IR1.2 out of the evidence register until its protocol is frozen and a real run has produced durable artifacts.

## 7. Scope and limitations of this audit

This was a direct repository inspection at the specified `main` commit. It inspected the README, root report, status ledger, replication register, dataset record, eight-gate protocol, IR1.1 protocol, implementation, tests, result report, methodological audit, upstream source-code audit, and GitHub Actions run metadata. It did not download the 36.20-GiB dataset, rerun the analysis, independently reproduce the source audit, inspect every file in the 269-file tree, or access the former Z.ai working directory. Findings are therefore a repository-level methodological and consistency audit, not a full scientific replication.

**Bottom line:** preserve IR1.1 as an honest exploratory null result, repair the repository's contradictory status record, get CI green, and only then authorize IR1.2 as a new preregistered analysis.
