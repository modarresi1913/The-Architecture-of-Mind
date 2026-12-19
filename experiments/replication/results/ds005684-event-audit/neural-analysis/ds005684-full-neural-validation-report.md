# ds005684 full neural validation — execution report

**Date:** 2026-12-15
**Branch:** `research/ds005684-full-neural-validation` (stacked on `research/bz248-nifti-validation`, which stacks on PR #12's `review/sentinel-audit`)
**Specification reference:** [current eight-gate protocol](../../../../protocols/ds005684-eight-gate.md). The originally named `ds005684-neural-execution-spec.md` file is not present in the current repository; this report is retained as a historical execution record, not treated as an independently verified reproduction.
**Governing rules:** empirical validity over impressive-looking results; negative results preserved; no post hoc substitution of the primary estimand.

---

## 1. Executive result

What was actually executed, end to end, in this session:

1. **PR #12 verified** (head `523267a`, 12 files, no book files, CI 3/3, clean-checkout tests re-run independently: 40 passed + 8 data-dependent skips by design; with the events data present, 48/48 pass). Merge prepared but NOT executed — no valid credentials (previously exposed PATs must never be used; one is revoked, the other must be revoked by the owner). No discrepancy found in PR #12's claims except one cosmetic count: the PR body says "42 tests"; the actual clean-checkout count is 40 passed + 8 design-skips (48 with data). Not material.
2. **Full dataset acquisition: COMPLETE.** All 642 files of ds005684 v1.0.1 (39.2 GB; 140 BOLD, 35 T1w, 140 events TSV, 317 JSON, 41 root/small files, 4 dataset-shipped source files, 6 housekeeping), every payload hash-verified, plus an independent re-verification pass. This unblocks what the previous execution could not (7.6 GB workspace).
3. **Structural BIDS validation: PASS (21/21 checks)**, with one documented limitation (canonical npm validator not installable in this network-constrained sandbox).
4. **Eight-gate neural analysis EXECUTED under the frozen specification** on all 140 runs: GLM (Gate 6, with documented environment-forced deviations), univariate color-observation check (A1), fold-local 9-color decoding with permutation nulls and negative controls (A2), and neural–behavioral RSA (A3).
5. **The primary neural estimand returned a NULL result**: 9-color decoding is at chance in every configuration tested. The RSA returned no positive neural–behavioral correspondence (and one small, condition-specific, unexplained negative correlation). The univariate color-observation check passed. Every result — null, negative, and positive — is preserved below with its evidence.

**A successful download is not a successful neural analysis, and a null decoding result is not a failed experiment.** The null is reproducible, seeded, permutation-tested, negative-controlled, and scientifically informative about what this pipeline can and cannot extract from this dataset.

## 2. Dataset acquisition

**642/642 files acquired and verified. How many of 140 BOLD payloads: 140/140.**

| Class | Count | Verification |
|---|---|---|
| BOLD (`.nii.gz`) | 140 | SHA-256 vs git-annex key + exact size + gzip integrity + NIfTI-1 header |
| T1w | 35 | same rule |
| Dataset source files (`.m`, `.sce`) | 4 | same rule |
| Small files (events TSV, JSON, participants, README, ...) | 463 | git blob SHA-1 vs pinned public mirror commit `87ac231e` + exact size |
| Housekeeping (`.bidsignore`, `.gitattributes`, `.datalad/config`) | 3 | inventory + on-disk |
| **Total** | **642** | **0 failures after the corrected small-file digest rule** |

- Route: OpenNeuro GraphQL → versionId-pinned S3 URLs; 16 parallel HTTPS streams (aggregate ≈ 30 MB/s; single stream ≈ 2.1 MB/s); no credentials (public dataset); ~42 minutes.
- One correction during acquisition, fully recorded: the first pass verified small files against the GraphQL `id` field, which is an internal identifier, **not** a content hash (verified empirically: `sha1(participants.tsv) != id`). The rule was corrected to git-blob verification and all 463 small files were re-downloaded and re-verified. First-pass failures are preserved in the acquisition state file.
- Independent post-hoc re-verification with a separate code path: 179/179 annex-keyed payloads re-hashed (all match); 40/463 small files spot-re-verified against blob ids (all match).
- Machine-readable artifacts: `results/ds005684-event-audit/nifti-acquisition-report.json`, `results/ds005684-event-audit/bold-acquisition-manifest.csv` (140 rows, prompt-specified columns), `results/ds005684-nifti-acquisition/full-manifest.csv` (642 rows), `results/ds005684-nifti-acquisition/acquisition-record-full-2026-12-15.md`.

## 3. Integrity

- **All source hashes verified**: 140/140 BOLD SHA-256 match annex keys; 35/35 T1w; 463/463 small files git-blob-verified; 179 annex payloads independently re-hashed after completion. Zero mismatches.
- **All dimensions verified**: every BOLD is exactly 70 × 70 × 45 × 862 (uint16, 3.2 mm isotropic, TR = 1.0 s), matching the published specification (862 volumes/run; 45 slices in the source `set_general_info_ColSim.m`). 35/35 T1w present (v1.0.1 replaced them; CHANGES honored).
- Events reconciliation: all 140 events.tsv payloads are byte-identical to the previously blob-verified sentinel-audit copies (this also reconfirms the v1.0.1 tag comparison).
- Dataset-shipped source code (`code/fmri_analysis/*.m`, `code/task/*.sce`) acquired and annex-hash-verified — it matches the copies already audited in the upstream code audit.

## 4. BIDS validation

**21/21 structural BIDS 1.9.0 checks PASS** on the full acquired dataset: inventory completeness (642/642), root metadata (BIDSVersion 1.9.0, CC0, valid `dataset_description.json`/README/CHANGES/participants.tsv), 35 participants ↔ 35 subject directories, ses-01..04 × func/anat layout with run-N-in-ses-N, 140 BOLD ↔ 140 events 1:1, all sidecars valid JSON with TaskName and RepetitionTime = 1.0 s, uniform event structure (162 rows = 81 Stim + 81 Eval per run), onsets inside the acquired window (35.0–842.4 s) and outside the 30-volume discard window, no unexpected files.

**Unresolved:** the canonical JS `bids-validator` (npm) could not be installed in this environment (registry transfers time out; two install attempts, ~20 minutes). The structural validator executed instead is pinned in the repository (`ds005684_bids_validation.py`, stdlib + nibabel 5.5.0), and the canonical re-run command is recorded: `npx bids-validator@1.15.0 <dataset-root>`. Until that run happens, Gate 3 stays **PARTIAL** (not a full substitute for the canonical schema validator).

## 5. Eight-gate table

| Gate | Criterion (frozen) | Status | Evidence |
|---|---|---|---|
| 1. Snapshot freeze & provenance | pinned snapshot, complete manifest, verified hashes | **PASS** | ds005684:1.0.1 @ `87ac231e`; 642-file manifest; all digests cross-checked |
| 2. Payload acquisition | all required payloads present, readable, hash-verified (no pointers) | **PASS** | 642/642 verified (Sec. 2); payloads on scratch filesystem, not in Git |
| 3. BIDS & metadata validation | pinned validator, all exceptions preserved | **PARTIAL** | 21/21 structural checks pass; canonical validator not installable here (documented; command recorded) |
| 4. Event & trial integrity | all 140 TSVs audited, anomalies resolved or carried | **PARTIAL** | 140/140 audited + byte-reconciled; click timestamps not in TSV (4,000-ms rule not directly verifiable) — carried, not resolved |
| 5. Behavioral estimand lock | explicit executable estimand; reproduction or documented discrepancy | **PASS** | BZ-248 reproduced at PARTIALLY REPRODUCED tier (Spearman 0.8347 vs ~0.835; CI lower bound discrepancy documented) |
| 6. Preprocessing & QC | pinned, deterministic/seeded, traceable outputs, prespecified QC | **PARTIAL** | Executed under frozen spec; 5 documented environment-forced deviations from the original SPM12 pipeline (see Sec. 9); per-run QC recorded |
| 7. Model & estimand execution | declared model executes on all eligible data; no post hoc substitution | **EXECUTED** | GLM rank 22/22 on 140/140 runs; A1/A2/A3 executed exactly as frozen; all outputs (incl. nulls) preserved |
| 8. Robustness & reproducibility | full package; independent rerun before REPLICATED label | **PARTIAL** | Package complete (code, tests, seeds, manifests, exact commands); independent rerun by a different analyst NOT yet performed — neural tier remains COMPUTED-UNVERIFIED |

## 6. Neural results

Only analyses whose prerequisite gates were satisfied are reported here (Gate 7 executed after Gates 1–2 satisfied; Gate 6's deviations documented before execution). All statistics from `results/ds005684-neural/neural-analysis.json`; full per-subject values in the committed CSVs. Seeds: 20261215 throughout.

### A1 — Univariate color-observation check (paper-reproduction target): PASSED as qualitative reproduction

Per-participant contrast (mean of 18 color regressors > 0, native space, |t| > 3.1, df ≈ 810): all 35 participants show robust color-evoked activation — active fraction 19.3–36.4% of in-mask voxels (mean 28.0%), 99.9th-percentile |t| = 20.1–58.3 (mean 30.4). This reproduces, in native space, the paper's observation that color presentation drives strong visual activation. The paper's group-level MNI t-test (visual areas + insula) is NOT reproduced because normalization was not performed (environment limitation, documented); localization claims are therefore not tested.

### A2 — Primary estimand: 9-color decoding (fold-local, 18 test trials per condition per split, 1000-permutation nulls): **NULL**

| Analysis | Mean acc (SD) | Chance | t (arcsine) | p | Holm p | Cohen's d | 95% CI of mean diff |
|---|---|---|---|---|---|---|---|
| Report (R), K=5000, mean of splits | 0.104 (0.042) | 0.111 | −1.48 | 0.147 | 0.294 | −0.17 | [−0.021, +0.006] |
| No-Report (NR), K=5000 | 0.114 (0.061) | 0.111 | −0.42 | 0.678 | 0.678 | +0.05 | [−0.017, +0.024] |
| R − NR paired | −0.010 | — | −0.78 | 0.443 (sign-flip 100k: 0.477) | — | — | [−0.036, +0.015] |

- Sensitivity K=1000: same picture (R 0.122, NR 0.116; no significance).
- Per-split values: all four (R/NR × split0/1) at chance.
- Sensitivity S1 (drop 4 highest-motion subjects: sub-04, sub-09, sub-14, sub-33, by the prespecified framewise-similarity proxy): R 0.099 (p = 0.054), NR null. Sensitivity S2 (18 below-median-motion subjects): R 0.091 (p = 0.049), NR null. The decoding result is null in every prespecified configuration.
- **Negative control (spatial scramble, 3 random subjects, seed 20261215): at chance — control PASSES** (the pipeline cannot manufacture accuracy from destroyed spatial patterns).
- Confusion matrices: prediction marginals are degenerate (predictions cluster on a few classes); circular hue error 88.3° (R) / 87.6° (NR) vs permutation-null 88.9° — **no hue structure** (permutation p = 0.66 R, 0.81 NR).

### Diagnostics that qualify the null (executed after the null was observed, before this report was written; not spec analyses)

- In-sample accuracy (train runs 1–2, test runs 1–2): 1.000 in every tested subject — the classifier machinery works.
- Voxel-level F-statistics of the 18-level color factor: max F = 0.3–1.0 across tested subjects — **at the F(17,18) null expectation**. There is no voxel in these run-level betas with reliable between-color structure that is consistent across runs.
- **Positive control — condition (R vs NR) information DOES generalize across runs**: same-condition cross-run pattern correlations exceed different-condition correlations by 0.087–0.114 in every tested subject (4/4). The pipeline can detect large-effect multivariate differences across runs; **the null is specific to fine-grained color identity**, not a global pipeline failure.

### A3 — Neural–behavioral RSA (exploratory): no positive correspondence; one unexplained negative

Per-participant Spearman ρ between the 36 off-diagonal neural dissimilarities and the same participant's behavioral pair means (Gate 5 output; primary half runs 1–2, n = 34 with complete behavioral vectors; all-runs sensitivity consistent):

| Condition | Mean ρ (SD) | t | p | Wilcoxon p | 95% CI |
|---|---|---|---|---|---|
| Report | **−0.073 (0.126)** | −3.39 | **0.0018** | 0.0014 | [−0.113, −0.030] |
| No-Report | +0.032 (0.116) | 1.61 | 0.116 | 0.125 | [−0.007, +0.071] |
| R − NR | −0.105 | −3.52 | 0.0013 (sign-flip 0.0013) | | |

Reported exactly as observed: the Report condition shows a **small, statistically reliable negative** neural–behavioral correlation, and the R−NR difference is reliable. There is **no positive neural–behavioral representational correspondence** in either condition. The negative correlation was not predicted, is not interpreted post hoc into a claim, and is flagged below with candidate explanations for follow-up. (Subject-level exact 9! permutation tests: 31/34 R and 34/34 NR individually two-sided-significant — reflecting per-subject |ρ| magnitudes around ±0.15–0.3 with heterogeneous signs; the group-level test above is the meaningful summary.)

## 7. Competing hypotheses — what is supported, weakened, or not distinguished

The six distinctions required by the master prompt, kept explicit:

1. **Behavioral response geometry** — established at the PARTIALLY REPRODUCED tier (Gate 5, prior execution; unchanged by anything here).
2. **Neural decoding / prediction** — **NULL under this pipeline**: no above-chance 9-color decoding in any prespecified configuration, with a passing negative control and a passing condition-level positive control.
3. **Neural correlates of reported experience** — univariate color-evoked activation is robustly present (A1); fine-grained color-identity information is not decodable under this pipeline.
4. **Neural correlates of experience without report** — no positive evidence: NR decoding at chance; NR RSA null. The cross-run R/NR condition difference (task set) is detectable, but that concerns task configuration, not phenomenal content.
5. **Evidence for phenomenal experience** — **none**, and none could have come from these analyses. Decoding accuracy (or its absence) does not establish or refute phenomenal consciousness.
6. **Evidence for a physical–phenomenal bridge principle** — **none.** Nothing in this session bears on E1/E2/E3 or the hard problem; the interpretation firewall stands.

Competing interpretations of the A2 null — **the data do not distinguish** between:

- (a) *pipeline-deviation account*: without motion realignment, MNI normalization, and with run-level betas aggregating only ~4–5 trials per color per condition per run, cross-run color-pattern decoding is expected to be severely degraded (the dominant suspect is the absence of realignment for a cross-run classifier);
- (b) *granularity account*: the original study's design supports univariate contrasts (its 40-regressor GLM with 73 predefined contrasts), not necessarily single-run 9-way MVPA; the paper itself reports no decoding;
- (c) *weak-signal account*: 9-way hue decoding at 3.2 mm whole-head, without ROI restriction to early visual cortex, may simply be underpowered at this trial count.

What the results weaken: any claim that ds005684 contains easily-extractable, robust, whole-head 9-color voxel-pattern information under a minimal native-space pipeline. What they do NOT weaken: the paper's own univariate findings (A1 confirms the basic activation), the behavioral reconstruction (Gate 5), or prior color-decoding findings in other datasets with full preprocessing.

What is supported: the presence of condition-level (Report vs No-Report) multivariate differences — consistent with the task manipulation changing processing mode (attention, task set, motor preparation), which is a cognitive-process claim, not a phenomenal-content claim.

## 8. Reproducibility

A clean checkout can reproduce every number in this report, subject to (i) lawful access to the public dataset via the documented route, and (ii) the pinned environment:

- **Dataset**: `ds005684:1.0.1` pinned by git mirror commit `87ac231e` + 642 versionId-pinned URLs (`results/ds005684-nifti-acquisition/openneuro-snapshot-inventory.json`), verified by annex-key SHA-256 / git blob SHA-1; acquisition tool: `ds005684_acquisition.py` (resumable, hash-checking); manifest of expected digests: `full-manifest.csv`.
- **Code**: `ds005684_neural_analysis.py` (stages glm / decode / rsa / univariate) + `ds005684_neural_assemble.py`; deterministic, no unseeded randomness; every stochastic step uses seed **20261215**.
- **Environment**: Python 3.12.16, numpy 2.1.3, scipy 1.14.1, nibabel 5.5.0 (`requirements-neural.txt`).
- **Exact commands**:
  ```
  python3 ds005684_acquisition.py            # ~42 min, 39.2 GB scratch space
  python3 ds005684_bids_validation.py
  python3 ds005684_neural_analysis.py glm     # ~35 min, 140 runs
  python3 ds005684_neural_analysis.py decode  # ~2 min (exact fast nulls)
  python3 ds005684_neural_analysis.py rsa     # ~4 min (exact 9! nulls)
  python3 ds005684_neural_analysis.py univariate
  python3 ds005684_neural_assemble.py
  ```
- **Tests**: 21 unit tests, synthetic data only (CI-safe; no payload committed): `python3 -m pytest experiments/replication/test_ds005684_neural_analysis.py -q` — all pass, including the proof that the fast permutation null equals the literal recompute null (F-invariance under shared per-run label permutations).
- **Raw outputs preserved**: per-run GLM QC (`glm-run-summary.csv`), per-subject decoding (`decoding-participant-level.csv`), permutation records (`decoding-permutations.csv`), confusion matrices, RSA values, and the group-statistics JSON with every p-value, effect size, CI, seed, and version.
- **Exclusion log**: 0 exclusions in the primary analysis (all 35 subjects, all 140 runs); RSA primary half missing 1–3 behavioral pair cells for 3 subjects (sub-07, sub-08, sub-18) → RSA n = 34 with complete vectors (recorded in `rsa.csv`); sensitivity exclusions listed in Sec. 6.
- **Not independently rerun by a different analyst** — the neural evidence tier is COMPUTED-UNVERIFIED until that happens.

## 9. Limitations — what remains unknown

1. **Preprocessing deviations from the original SPM12 pipeline** (no realignment, no slice-timing correction, no MNI normalization, no smoothing, no motion nuisance regressors; MATLAB/SPM unavailable in the 2-core sandbox). The deviations are conservative for the decoding estimand (they can only remove cross-run pattern reliability, not manufacture it) but they prevent: the paper's group MNI t-test (A1 localization), motion-parameter-based exclusions identical to the paper's, and ROI-restricted decoding. **The decisive next step** is a rerun on an SPM-capable or FSL/ANTs-capable machine using the frozen spec's estimand section with the original preprocessing restored.
2. **Canonical BIDS validator not run** (npm registry unreachable); structural substitute executed; canonical re-run recorded as a one-liner.
3. **Run-level beta granularity**: each color's beta per run aggregates ~4–5 trials; trial-wise betas (needs the original richer event records, e.g., click timestamps) could change decoding feasibility.
4. **The negative R-condition RSA correlation is unexplained.** Candidate explanations to test in a revision: luminance/low-level confound structure (the nine colors differ in luminance; the behavioral and neural geometry may weight low-level features differently), linear-vs-circular color-index artifacts, F-selection specifics. No post hoc analysis was run on this; it is reported as observed and left open.
5. **Click timestamps are not in events.tsv** (dataset-level property) — the 4,000-ms behavioral validity rule remains indirectly verified only.
6. **No independent rerun by a different analyst**; no REPLICATED-tier claim is made for any neural result.
7. **Dataset not committed to Git** (39.2 GB; CC0, re-acquirable by the manifest in ~42 minutes); sandbox payloads live on a scratch filesystem that does not persist.

## 10. Repository delivery

- **Branch:** `research/ds005684-full-neural-validation` (local; push BLOCKED — see below), stacked on `research/bz248-nifti-validation` (also unpushed), stacked on `review/sentinel-audit` (PR #12, open). Intended merge order: PR #12 → bz248 PR → this branch's PR.
- **Commits (this branch):** acquisition (642/642) → BIDS validation → frozen spec + Gate 6 execution + tests → neural results → this report + registers + reproducibility docs. Exact SHAs in the PR body.
- **PR:** prepared body at `experiments/PR-body-ds005684-neural.md`; **not opened** — GitHub write access requires credentials, and the previously exposed PATs must never be used (one already revoked; the second must be revoked by the repository owner: GitHub → Settings → Developer settings → Personal access tokens). Exact publication commands are listed in the PR body and below.
- **CI:** repository checks (markdown-link-check, csv-validation, consistency-check) will run on push; the neural tests are CI-safe (synthetic fixture only). The pre-existing `bz248-reproduction-check.yml` remains active.
- **Changed files:** acquisition tooling + verification artifacts (acquisition report JSON, 140-row manifest, 642-file manifest, mirror blob map, inventory snapshot), BIDS validation tooling + reports, the frozen neural specification, the updated eight-gate protocol status table, the neural analysis + assembly code, 21 unit tests, all neural result files, this report, evidence-register row (REP-DS005684-NEURAL), dataset-record update, and the reproducibility package. **No published-book file is modified anywhere on this branch.**

### Secure publication commands for the repository owner

```
# after revoking both previously exposed tokens and creating a NEW fine-grained
# PAT (Contents: read/write; Pull requests: read/write) via a secret manager:
git push origin research/bz248-nifti-validation
git push origin research/ds005684-full-neural-validation
gh pr create --base main --head research/ds005684-full-neural-validation \
  --title "ds005684 full neural validation: acquisition, BIDS, eight-gate execution (null decoding)" \
  --body-file experiments/PR-body-ds005684-neural.md
# then merge PR #12 (verified here), then the bz248 PR, then review this PR.
```

---

**Bottom line:** the dataset is now fully, verifiably in hand; the structural validation passes; the eight-gate neural analysis was executed exactly as pre-specified; and its primary estimand — fine-grained color decoding — returned a clean, negative-controlled, seeded, reproducible NULL under this minimal native-space pipeline, while univariate color activation replicates the paper's qualitative claim. Nothing here advances any claim about consciousness, phenomenal experience, or the hard problem, and no hypothesis in The Architecture of Mind receives privileged treatment from these results. The next decisive step is the same analysis under the original SPM12 preprocessing on a capable machine.
