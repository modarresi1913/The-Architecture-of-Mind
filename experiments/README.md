# Experiments

This directory holds experimental protocols, dataset references, analysis plans, replication reports, and results.

## Contents

- [`protocols/`](protocols/) — experimental protocols, preregistered where possible.
- [`datasets/`](datasets/) — dataset references and metadata. Datasets themselves are not redistributed unless rights are verified.
- [`analysis/`](analysis/) — analysis plans, statistical procedures, code references.
- [`replication/`](replication/) — replication reports.
- [`results/`](results/) — results of executed experiments.
- [`phenomenality/`](phenomenality/) — computational tests of symmetry, symmetry breaking, causal structure, and candidate physical constraints.

## Status discipline

Every experiment carries a status:

- **RESEARCH PROGRAM** — protocol specified; not executed.
- **NOT DONE (explicit)** — proposed but not executed.
- **IN PROGRESS** — execution underway.
- **COMPLETED** — execution complete; results in `results/` or the experiment's own directory.

No proposed experiment is presented as completed. No participant-level result is claimed without preserved artifacts.

## Reproducibility

See [`../evidence/evidence-policy.md`](../evidence/evidence-policy.md) for the full reproducibility policy. The key requirements:

1. Source code with version pin
2. Execution environment documented
3. Input data with SHA-256 hashes
4. Random seeds
5. Raw outputs
6. Statistical procedure with estimator and uncertainty
7. Unit tests for boundary cases
8. Independent rerun
9. Date-stamped preregistration

## Ethical considerations

All human-subjects protocols require IRB approval, informed consent, and data-use agreements where applicable. Pre-registered protocols are preferred. Null results are published.
