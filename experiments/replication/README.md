# Replication

This directory contains executable audit and reconstruction packages for the empirical validation program.

## Current status

- ds005684 v1.0.1 event-file QA: executed for all 140 event TSVs; reports and per-file hashes are committed under `results/ds005684-event-audit/`.
- ds005684 candidate behavioral reconstruction: executed, but **not an exact BZ-248/BZ-257 reproduction** because the original estimand and analysis specification have not yet been recovered.
- ds005684 participant-level NIfTI analysis: **NOT DONE**. The public Git mirror contains 140 BOLD NIfTI pointer entries; actual imaging payloads have not yet been acquired and hash-verified.
- Independent replication: **NOT DONE**.

## Conventions

- Each record follows the relevant template in [`../../templates/`](../../templates/).
- Status labels are enforced from [`../../research/epistemic-status.md`](../../research/epistemic-status.md).
- Reproducibility standards are enforced from [`../../evidence/evidence-policy.md`](../../evidence/evidence-policy.md).

## ds005684 event audit

The script `ds005684_event_audit.py` and tests `test_ds005684_event_audit.py` implement event-file QA for OpenNeuro ds005684 v1.0.1. The executed audit covers all 140 event TSVs and preserves per-file SHA-256 hashes, event summaries, and issue rows.

The audit is not a BZ-248 correlation reproduction and does not analyze NIfTI files. The first trial is retained in the raw QA trail but omitted from behavioral validity denominators, consistent with Hirao et al. (2025), Table 3. The TSV does not expose button-click timestamps, so the 4,000-ms validity criterion cannot be independently checked from score codes alone.

See [the event audit report](ds005684-event-audit-2026-12-12.md).

## Candidate behavioral reconstruction

The candidate reconstruction is implemented in `ds005684_behavioral_reanalysis.py`, tested by `test_ds005684_behavioral_reanalysis.py`, and run by the pinned-data GitHub Actions workflow. See [the report](ds005684-candidate-behavioral-reconstruction-2026-12-12.md) and machine-readable output in `results/ds005684-event-audit/behavioral-reanalysis.json`.

This is a candidate analysis, not an exact BZ-248/BZ-257 reproduction. The original pair set, aggregation unit, hue metric, split-half definition, and bootstrap specification remain unresolved. Results remain COMPUTED-UNVERIFIED and must not be promoted to REPLICATED.

## Upstream analysis-code audit

The pinned OpenNeuro Git tree contains MATLAB fMRI-analysis entries and task-source entries, but the inspected entries are symlinks into Git-annex rather than readable source payloads. Their exact blob SHAs and annex keys, and the distinction between identified pointers and acquired source files, are recorded in [the upstream code audit](ds005684-upstream-code-audit.md). The authors' preprocessing scripts have not yet been retrieved or audited at source level.

## NIfTI acquisition and neural analysis

The next dependency is actual acquisition of BOLD NIfTI payloads from the pinned v1.0.1 snapshot. The Git mirror's pointer entries are not acquired imaging data. Follow [the NIfTI acquisition and handoff protocol](../protocols/ds005684-nifti-acquisition.md). No participant-level neural result is currently available.

## Interpretation boundary

Behavioral reconstruction and observational neural representational alignment can test reported color-similarity geometry. Neither, alone or together, establishes phenomenal presence, intrinsic qualitative character, subject unity, or a solution to the hard problem.
