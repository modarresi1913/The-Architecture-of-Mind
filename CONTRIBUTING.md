# Contributing to The Architecture of Mind

Thank you for considering a contribution. This repository is an open, cumulative, adversarial research program. Researchers who disagree with the project's hypotheses are explicitly welcome.

---

## 1. What we accept

Contributions may include:

- Philosophical analysis
- Mathematical formalization
- Formal proofs and theorem corrections
- Counterexamples and countermodels
- Computational models and simulations
- Neuroscientific evidence and reviews
- Experimental protocols
- Independent replication reports
- Literature and source corrections
- Conceptual criticism
- Alternative explanatory frameworks
- Documentation and technical improvements

---

## 2. Scientific contribution requirements

Every scientific contribution must identify:

1. **The claim being addressed** (with a stable ID where applicable)
2. **The assumptions used**
3. **The method** (formal, empirical, conceptual, computational)
4. **The evidence or derivation**
5. **Limitations** of the contribution
6. **Possible counterarguments**
7. **The resulting epistemic status** (using the vocabulary in `research/epistemic-status.md`)

Use the templates in [`templates/`](templates/) where applicable.

---

## 3. Contribution workflow

1. **Open an Issue** describing the planned contribution (use the appropriate Issue template).
2. **Discuss** the approach with maintainers and the community if the contribution is non-trivial.
3. **Fork the repository** and create a feature branch.
4. **Make your changes** following the file conventions below.
5. **Open a Pull Request** using the PR template.
6. **Respond to review**. Reviewers will check scientific soundness, status-label discipline, source integrity, and reproducibility documentation.

---

## 4. File conventions

- **Hypothesis records** go in `research/hypotheses/` using `templates/hypothesis-template.md`.
- **Countermodels** go in `research/countermodels/` using `templates/countermodel-template.md`.
- **Proofs and propositions** go in `research/proofs-and-propositions/` using `templates/proof-template.md`.
- **Experimental protocols** go in `experiments/protocols/` using `templates/experiment-template.md`.
- **Replication reports** go in `experiments/replication/` using `templates/replication-template.md`.
- **Research proposals** go in `community/` using `templates/research-proposal-template.md`.

Filenames should be lowercase, hyphen-separated, and descriptive: e.g., `isri-vanishing-coupling-countermodel.md`.

---

## 5. Scientific standards

- **Do not invent** mathematical definitions, proofs, experiments, results, DOIs, citations, or participant counts.
- **Do not promote** a CONJECTURAL claim to PROVED-IN-FRAMEWORK without an explicit derivation.
- **Do not present** a proposed experiment as completed.
- **Do not conflate** correlation with causation, prediction with explanation, or determination with grounding.
- **Do not substitute** a functional or structural result for a phenomenal one without an explicit bridge argument.
- **Do not silently reconstruct** missing source material. Label all new synthesis as SYNTHESIS.
- **Do cite** primary sources where available, and label unverified sources as UNVERIFIED.

---

## 6. Status-label discipline

Use only the labels defined in [`research/epistemic-status.md`](research/epistemic-status.md):

- PROVED-IN-FRAMEWORK
- REPLICATED
- SUPPORTED
- CONDITIONAL
- CONJECTURAL
- OPEN
- REFUTED

Plus the audit labels: PROVISIONAL, COMPUTED-UNVERIFIED, UNVERIFIED-IN-SOURCE, NOT DONE (explicit), RETIRED.

Vague labels such as "validated", "confirmed", or "scientifically proven" are not acceptable without specifying exactly what was established and how.

---

## 7. Source integrity

When importing or referencing source material:

- Provide a source identifier (BZ ID where applicable)
- Record provenance (which archive, which version, which page range)
- Record version and date if known
- Record integrity status (RECOVERED, CORRECTED, SUMMARY-ONLY, SYNTHESIS, MISSING)
- Do not redistribute files whose legal status is uncertain

See [`evidence/source-integrity.md`](evidence/source-integrity.md) for the limitations of the current source corpus.

---

## 8. Reproducibility

For empirical or computational claims:

- Archive source code with version pin
- Archive input data with SHA-256 hashes
- Archive random seeds
- Archive raw outputs (not just summary statistics)
- Document the statistical procedure with estimator, uncertainty, and multiple-comparison handling
- Include unit tests for boundary cases
- For universal claims, include a counterexample search

A result lacking these is at most PROVISIONAL. See [`evidence/evidence-policy.md`](evidence/evidence-policy.md).

---

## 9. Review process

Pull Requests are reviewed for:

1. Scientific soundness
2. Status-label discipline
3. Source integrity and provenance
4. Reproducibility documentation
5. Consistency with existing records
6. Absence of fabricated evidence

Reviewers may request changes. A merged PR does not automatically transfer copyright or authorship rights; see [`GOVERNANCE.md`](GOVERNANCE.md).

---

## 10. Code of conduct

All contributors must adhere to the [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Scientific disagreement is welcome; personal attacks, harassment, and misrepresentation are not.

---

*This repository exists to discover what is true, not to protect what has already been proposed.*
