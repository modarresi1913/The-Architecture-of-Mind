# Eight-gate program for ds005684 neural reproduction

## Stable identifier

`EXP-DS005684-8G`

## Status

**RESEARCH PROGRAM — NOT EXECUTED.** This document operationalizes the eight-gate requirement; it does not report that any neural gate has passed.

## Dataset identity

- OpenNeuro: `ds005684`
- Target snapshot: v1.0.1
- DOI: https://doi.org/10.18112/openneuro.ds005684.v1.0.1
- BIDS version declared by dataset: 1.9.0
- Public Git mirror: https://github.com/OpenNeuroDatasets/ds005684
- Mirror tree SHA inspected during baseline audit: `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`

Do not mix v1.0.0 and v1.0.1 files. v1.0.1 CHANGES reports replacement of T1w files and metadata-description corrections.

## Gate 1 — Snapshot freeze and provenance

**Required:** Record the selected OpenNeuro snapshot, DOI, Git commit/tree SHA, complete recursive file manifest, file sizes, and SHA-256 for every downloaded payload. Record the license and any data-use restrictions.

**Pass:** The exact snapshot is pinned and every downloaded file has a verified hash.  
**Fail/stop:** Version ambiguity, incomplete manifest, or unverified file integrity.

## Gate 2 — Actual payload acquisition

**Required:** Retrieve all imaging files required by the preregistered analysis, including BOLD NIfTI and any required anatomical images. Resolve Git-annex/DataLad pointers to actual payloads. Do not treat a pointer file, Git blob ID, or file listing as an acquired NIfTI image.

**Pass:** Required payloads are present locally, readable, and hash-verified.  
**Fail/stop:** Any required payload is missing, corrupt, or represented only by a pointer.

## Gate 3 — BIDS and metadata validation

**Required:** Run a pinned BIDS validator on the exact acquired snapshot. Preserve validator version, complete output, warnings, errors, and any documented exceptions. Check participant/session/run correspondence and metadata sidecars.

**Pass:** Validation output and all exceptions are preserved; unresolved errors are either corrected at source or explicitly block downstream analysis.  
**Fail/stop:** Unexplained BIDS errors or mismatched participant/session/run records.

## Gate 4 — Event and trial integrity

**Required:** Audit all 140 event TSVs, not just a sample. Check columns, row counts, event ordering, timing, duplicate/missing events, participant/session/run mapping, and consistency with JSON sidecars. Preserve per-file QA output.

The event sidecar distinguishes:
- `9000`: cursor moved but no response was submitted.
- `9999`: No_Report trial; no rating was required.

These codes are not interchangeable. The README notes a 30-second wait before the first stimulus in each session; this timing note does not automatically justify dropping the first trial. Any exclusion rule must be justified and preregistered.

**Pass:** A complete machine-readable QA report exists, with every anomaly resolved or explicitly carried forward.  
**Partial result (2026-12-12):** 140/140 event TSVs were acquired and SHA-256 hashed in CI; all 22,680 rows formed 11,340 Stim/Eval pairs; no structural errors were found. The first pair in each run was retained in QA but omitted from behavioral denominators. Report validity counts were 5,441/5,565; No_Report validity counts were 5,635/5,635 under the score-code proxy. The full report is `../replication/ds005684-event-audit-2026-12-12.md`.

**Still required before Gate 4 can pass:** validate exact event timing/order, duplicate and missing trials, all JSON sidecar mappings, and any unexplained anomalies. The TSV does not expose click timestamps, so the 4,000-ms criterion cannot be directly verified from score codes alone.

**Fail/stop:** Unresolved coding ambiguity, unexplained event loss, or undocumented exclusion.

## Gate 5 — Behavioral analysis and estimand lock

**Required:** Recover the exact BZ-248 estimand, aggregation unit, split-half definition, participant/trial inclusion rules, and effective N for each statistic. Then reproduce the behavioral values independently of neural outcomes, with uncertainty intervals and prespecified sensitivity analyses.

**Pass:** The analysis definition is explicit and executable; outputs are reproduced or discrepancies are fully documented.  
**Fail/stop:** Do not guess the estimand from the event schema. Do not describe the reported Spearman (~0.835), Pearson (~0.854), or split-half (~0.891) values as reproduced until this gate passes.

This gate is a prerequisite for claims that depend on the behavioral reconstruction; it is not itself a neural result.

## Gate 6 — Imaging preprocessing and quality control

**Required:** Pin the preprocessing software and environment. Document motion correction, distortion correction if applicable, registration, spatial normalization or native-space strategy, smoothing if any, nuisance regressors, censoring, temporal filtering, and all exclusions. Preserve subject/run-level QC metrics and plots. Decisions must be blind to target outcome where feasible.

**Pass:** The pipeline is deterministic or fully seeded, version-pinned, and produces traceable subject/run outputs with prespecified QC rules.  
**Fail/stop:** Unreported manual intervention, undocumented exclusion, or preprocessing leakage from the target labels.

## Gate 7 — Neural model and estimand execution

**Required:** Before fitting, specify the neural estimand, design matrix, contrasts, regions/voxels, model family, nuisance terms, temporal assumptions, and multiple-comparison procedure. Run the model on the pinned data and code. Preserve design diagnostics, fit diagnostics, coefficient/contrast maps or tables, and uncertainty.

**Pass:** The declared model executes on all eligible data, with diagnostics and outputs preserved and no post hoc substitution of the primary estimand.  
**Fail/stop:** Rank deficiency not handled as preregistered, model non-convergence, or unreported deviations.

## Gate 8 — Robustness, reproducibility, and evidence-tier decision

**Required:** Run prespecified sensitivity analyses; test dependence on exclusions, coding decisions, preprocessing, and model specification; preserve null and failed results. Re-run from a clean environment. Arrange an independent rerun by a different analyst before using the **REPLICATED** label.

**Pass:** A complete reproducibility package exists: code commit, environment, manifest, hashes, seeds, raw/minimally processed outputs, statistical procedure, uncertainty, tests, deviations, and independent rerun record.  
**Fail/stop:** Missing artifacts or only an internal rerun. In that case, retain a lower evidence tier.

The paper reports 35 recruited participants but excludes four for excessive head motion from fMRI analysis. Behavioral event QA should retain and report all participants unless a separately justified behavioral exclusion is specified.

## Event-file QA implementation

The repository implementation is `../replication/ds005684_event_audit.py`, with unit tests in `../replication/test_ds005684_event_audit.py`. Run it only after the exact v1.0.1 event files have been materialized locally. It produces per-file SHA-256, event summaries, issue rows, and an audit manifest. It is an event QA tool, not a BZ-248 correlation reproduction and not an fMRI analysis.

## Required outputs

1. Dataset manifest and SHA-256 file-hash ledger.
2. BIDS validator report.
3. Event-level QA table for all files.
4. Behavioral estimand specification and reproduction report.
5. Preprocessing configuration and subject/run QC.
6. Model specification, diagnostics, and neural outputs.
7. Sensitivity/robustness report.
8. Clean rerun log and independent replication record.
9. Claim-register and replication-register updates with justified evidence tier.

## Interpretation firewall

A successful neural estimate, decoding result, reportability association, or behavioral prediction does not by itself explain E1 phenomenal presence, E2 phenomenal character, or E3 subject unity. Any proposed bridge must separately satisfy the repository's bridge-warrant requirements. The hard problem remains OPEN unless and until the relevant explanatory obligations are met.

## Cross-references

- [Dataset record](../datasets/ds005684.md)
- [Baseline audit](../replication/empirical-baseline-audit-2026-12-12.md)
- [Evidence policy](../../evidence/evidence-policy.md)
- [Replication register](../../evidence/replication-status.csv)
