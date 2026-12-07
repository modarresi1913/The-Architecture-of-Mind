# Computational

This directory holds computational models, simulations, notebooks, and tests.

## Contents

- [`models/`](models/) — formal model specifications.
- [`simulations/`](simulations/) — simulation records and reproducibility packages.
- [`notebooks/`](notebooks/) — analysis notebooks.
- [`tests/`](tests/) — unit tests and counterexample searches.

## Status discipline

Every computational result carries a status:

- **REPLICATED** — independently rerun with preserved artifacts.
- **PROVISIONAL** — inherited from project record without preserved artifacts.
- **COMPUTED-UNVERIFIED** — reported as computed; reproducibility package absent.
- **UNVERIFIED-IN-SOURCE** — source states a value; supporting files cannot be located.
- **RETIRED** — withdrawn after audit.

No unverified count is promoted to a theorem.

## Reproducibility

See [`../evidence/evidence-policy.md`](../evidence/evidence-policy.md) §5 for the full reproducibility requirements.
