# ds005684 full neural validation: acquisition, BIDS, eight-gate execution (null decoding)

## What this PR contains

Full execution of Phase II of the empirical validation program for
The Architecture of Mind on OpenNeuro ds005684 v1.0.1:

1. **Full dataset acquisition — 642/642 files (39.2 GB), zero failures.** All 140
   BOLD payloads SHA-256-verified against git-annex keys; 35 T1w; 463 small
   files git-blob-verified against the pinned public mirror commit
   `87ac231e`; gzip-integrity and NIfTI-header checks on every payload; an
   independent rehash pass after completion. This resolves the disk-space
   blocker of the previous execution (Issue #14's remaining scope).
2. **Structural BIDS 1.9.0 validation — 21/21 checks pass** (inventory,
   metadata, layout, sidecars, TR uniformity, event structure, events↔BIDS
   1:1, 140/140 byte-reconciliation with the sentinel audit, no unexpected
   files). Limitation recorded: the canonical npm `bids-validator` could not
   be installed in the execution environment; re-run command documented.
3. **Eight-gate neural analysis executed under a specification frozen BEFORE
   any neural outcome was examined**
   (`experiments/protocols/ds005684-neural-execution-spec.md`), with four
   pre-execution amendments recorded transparently in the spec.
4. **Results — reported with equal prominence whether positive, null, or negative:**
   - **A1 univariate:** robust color-observation activation in all 35
     participants (19–36% active voxels at |t|>3.1) — qualitative
     reproduction of the paper's basic finding.
   - **A2 primary estimand — 9-color decoding: NULL.** Report 0.104
     (Holm p=0.29, d=−0.17), No-Report 0.114 (p=0.68) vs chance 0.111; null
     in every prespecified configuration (both splits, both K, both
     sensitivity analyses); spatial-scramble negative control at chance
     (passes); no hue structure in the confusion matrices (permutation
     p=0.66/0.81).
   - **A3 RSA (exploratory):** no positive neural–behavioral correspondence;
     a small, reliable, unexplained negative correlation in the Report
     condition (mean ρ = −0.073, p = 0.0018) is reported as observed with
     candidate explanations flagged for follow-up, not interpreted post hoc.
   - **Pipeline qualification:** in-sample decoding is perfect; voxel-level
     F-statistics sit at the null expectation; and a positive control shows
     Report/No-Report condition information DOES generalize across runs —
     the color null is specific to fine-grained color identity, not a
     global pipeline failure.

## Interpretation boundary

A null decoding result under a minimal native-space pipeline (no realignment,
no normalization, no smoothing, run-level betas — all documented
environment-forced deviations from the original SPM12 pipeline) does not
establish that the dataset lacks decodable color information, and no result
here bears on phenomenal consciousness, E1–E3, or the hard problem. The
decisive next step is the same frozen estimand under the original SPM12
preprocessing on a capable machine. No published-book file is modified.

## Full report

`experiments/replication/ds005684-full-neural-validation-report.md` — ten
sections: executive result, acquisition, integrity, BIDS, eight-gate table,
neural results, competing hypotheses, reproducibility, limitations, repository
delivery.

## Verification checklist for reviewers

- [ ] `python3 -m pytest experiments/replication/test_ds005684_neural_analysis.py -q` → 21 passed (synthetic fixture only; CI-safe)
- [ ] `python3 experiments/replication/ds005684_acquisition_report.py` — regenerates the acquisition report from the committed state/inventory files
- [ ] `python3 experiments/replication/ds005684_bids_validation.py` — re-runs structural validation against a locally acquired dataset root
- [ ] Re-run the full analysis on a capable machine: exact commands in the report §8 and `requirements-neural.txt` (numpy 2.1.3, scipy 1.14.1, nibabel 5.5.0; seed 20261215)
- [ ] Confirm no book/ files changed: `git diff --name-only origin/main...HEAD | grep ^book/` → empty

## Branch stacking

This branch is stacked on `research/bz248-nifti-validation` (prepared, not
yet pushed), which is stacked on `review/sentinel-audit` (PR #12, open).
Intended merge order: PR #12 → bz248 PR → this PR. All three pushes require
repository-owner credentials: the previously exposed tokens must not be used
(one is revoked; the second must be revoked). Exact secure publication
commands are in `experiments/replication/ds005684-full-neural-validation-report.md` §10.

## Commits (on top of the bz248 branch)

- `acquisition`: full ds005684 v1.0.1 payload set (642/642 files, 39.2 GB, all verified)
- `bids`: structural BIDS 1.9.0 validation of the full acquired dataset (21/21 checks pass)
- `analysis`: freeze neural execution spec; execute GLM on all 140 runs (Gate 6–7)
- `results`: eight-gate neural results — decoding NULL, RSA null/negative, univariate pass
- `docs`: full neural validation execution report + evidence register + dataset record + reproducibility package
