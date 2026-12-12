# Replication

This directory holds replication records for the experiments program.

## Status

No replication records yet. As experiments are executed, replication will be added here.

## Conventions

- Each record follows the relevant template in [`../../templates/`](../../templates/).
- Status labels are enforced from [`../../research/epistemic-status.md`](../../research/epistemic-status.md).
- Reproducibility standards are enforced from [`../../evidence/evidence-policy.md`](../../evidence/evidence-policy.md).


## ds005684 event audit

The script `ds005684_event_audit.py` and tests `test_ds005684_event_audit.py` implement the event-file QA workflow for OpenNeuro ds005684 v1.0.1. Run after materializing the dataset with DataLad/git-annex:

```bash
python ds005684_event_audit.py /path/to/ds005684 --out audit-output
python -m unittest -v test_ds005684_event_audit.py
```

This produces per-file SHA-256 hashes, event summaries, and issue rows. It is not the BZ-248 correlation reproduction and does not analyze NIfTI files. The first trial is retained in QA but omitted from behavioral validity denominators, consistent with Hirao et al. (2025), Table 3.


## Executed results

The initial 140-file v1.0.1 event audit has been executed and its outputs committed in `results/ds005684-event-audit/`. See [the audit report](ds005684-event-audit-2026-12-12.md) for counts, limitations, and the workflow run. This does not reproduce BZ-248 correlations or analyze NIfTI data.


## Candidate behavioral reconstruction

The candidate reconstruction is implemented in `ds005684_behavioral_reanalysis.py`, tested by `test_ds005684_behavioral_reanalysis.py`, and run by the same pinned-data GitHub Actions workflow. See [the report](ds005684-candidate-behavioral-reconstruction-2026-12-12.md) and machine-readable output in `results/ds005684-event-audit/behavioral-reanalysis.json`. This is a candidate analysis, not an exact BZ-248/BZ-257 reproduction; it reports 36-pair and 45-pair sensitivity results.
