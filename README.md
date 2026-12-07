# The Architecture of Mind

> **We build what we cannot yet prove.**

An open, cumulative, adversarial research infrastructure dedicated to one of the deepest unresolved problems in philosophy of mind, cognitive science, neuroscience, physics, and theoretical computer science:

**What, if anything, independently connects physical reality to phenomenal experience?**

---

## Author and provenance

- **Author:** Seyed Alireza Alhosseini Almodarresieh
- **Role:** Independent Researcher
- **ORCID:** [0009-0002-4434-2072](https://orcid.org/0009-0002-4434-2072)
- **Website:** https://almodarresieh.github.io
- **Repository:** https://github.com/modarresi1913/the-architecture-of-mind

No additional affiliations, academic positions, degrees, institutional memberships, collaborators, or endorsements are claimed.

---

## Abstract

This repository hosts an open research program investigating whether the hard problem of consciousness — the question of why and how physical processes are accompanied by phenomenal experience — can be solved or dissolved through a rigorous explanatory framework. The program does not defend a preferred theory. It surveys the strongest available candidate bridge principles connecting physical organization to phenomenal reality, audits each against adversarial countermodels, and explicitly records what remains unresolved.

The program's defensible contributions to date are: a family of formal limitation results showing that physical theories without bridge axioms do not entail phenomenal predicates; an operational physical descriptor (intervention-stable recurrent integration, measured by the directed cut influence $J_{\mathrm{cut}}$) with proven stability and non-equivalence properties; a structural meta-problem hypothesis about the origin of hard-problem intuitions; and a disciplined audit framework that separates physical determination, causal dependence, correlation, grounding, constitution, identity, and explanation.

The hard problem remains **unresolved** at all three primary phenomenal targets. This repository is the infrastructure for changing that — or for proving, with equal rigor, that the demand for such a bridge rests on a false presupposition.

---

## The central scientific question

> Given a complete and independently specified physical account of a system, what additional explanatory principle, if any, establishes why that system has phenomenal experience, why its experience has a particular qualitative character, and why that experience belongs to a particular subject?

A successful answer must explain more than the physical organization of a system. It must justify the physical-to-phenomenal connection rather than assume it.

---

## Exact explanatory targets

The program preserves a strict distinction among three primary phenomenal targets, plus functional access as a separate (non-phenomenal) target.

| Target | Question | Status |
|---|---|---|
| **E1 — Phenomenal Presence** | Why is there something it is like to be a system at all? | **OPEN** |
| **E2 — Qualitative Character** | Why does experience have specific qualitative character rather than merely functional or structural organization? | **OPEN** |
| **E3 — Subject and Perspective** | Why is experience organized as a perspective? What establishes ownership, subject identity, and phenomenal unity? | **OPEN** |
| T4a — Functional Binding | How is information made available for reasoning, report, and action? | (Functional, not phenomenal) |

E3 is further decomposed:

- **T3a — perspectivality**: first-person presentation
- **T3b — ownership**: mineness / self-attribution
- **T4b — phenomenal unity**: co-consciousness within one subject

T4a (functional binding and cognitive access) is **not** automatically equivalent to phenomenal unity. No target may be silently substituted for another.

---

## The five explanatory levels

| Level | Description |
|---|---|
| **L1 — Physical structure** | States, relations, automorphisms, formal description |
| **L2 — Dynamics and causation** | Transitions, interventions, causal architecture |
| **L3 — Subject and perspective** | Boundaries, self-models, perspectival anchoring |
| **L4 — Psychophysical realization or bridge** | The independent principle connecting L1–L3 to phenomenal reality |
| **L5 — Explanatory and empirical closure** | Whether the framework explains rather than renames the gap |

**Non-compensatory evaluation rule:** success at L1, L2, or L3 does not compensate for the absence of an adequate L4 bridge. A theory that excels at the lower levels but offers no L4 warrant has not solved the hard problem.

The repository enforces terminological discipline among: *correlation*, *prediction*, *causation*, *determination*, *grounding*, *constitution*, *identity*, and *explanation*. These are not interchangeable.

---

## Current scientific status

| Item | Status |
|---|---|
| E1, E2, E3 | **OPEN** |
| Theorem 8.9 (unrestricted form) | **OPEN / NOT PROVED** |
| L′ (indexical-anchor biconditional) | Independent psychophysical premise, **not** a theorem |
| Tetralemma | **CONDITIONAL** (depends on premises not all independently established) |
| ISRI, CDG/CBG, SIP, ACR, PR, RIEI, URP, PII, CTI | **CONJECTURAL** |
| Intrinsic-nature alternatives (H1–H5) | **OPEN** (BZ-414 completion analysis delivered as new research) |
| Empirical values 0.835, 0.854 | **PROVISIONAL / NOT INDEPENDENTLY REPRODUCED** |
| 16×16 boundary computation | **PROVISIONAL** (no reproducibility package) |
| Hard problem | **UNRESOLVED** |

See [`evidence/current-status-ledger.md`](evidence/current-status-ledger.md) for the full ledger.

---

## Research principles

1. **Independence.** The objective is not to defend a preferred theory. The objective is to discover whether a genuinely explanatory, non-circular principle can connect physical reality to phenomenal experience.
2. **Honesty of status.** Every formal result carries an epistemic-status label. Labels are enforced, not decorative.
3. **Adversarial evaluation.** Every candidate bridge is tested against its strongest countermodels. A candidate that passes operational tests has not automatically passed the constitutive bridge test.
4. **Non-substitution.** Success on one explanatory target does not license claims on another without an explicit dependency argument.
5. **Source integrity.** Recovered text, corrected text, summary-only records, and new synthesis are clearly distinguished. No missing source is silently reconstructed.
6. **Reproducibility.** No empirical or computational result is promoted above its reproducibility tier. PROVISIONAL statistics are not presented as REPLICATED.

---

## Current central research axis

The repository's central research axis is the **Independent Phenomenal Content Problem**:

> Does phenomenal content possess independent explanatory content beyond physical structure, dynamics, function, representation, and physical reference — or does the apparent surplus arise from epistemic and conceptual limitations in our descriptions?

Three competing hypotheses are developed without presuming a winner:

- **Hypothesis A — Physical Exhaustion.** A complete physical account suffices; the gap is epistemic.
- **Hypothesis B — Independent Phenomenal Constraint.** Phenomenal facts impose an independent constraint not exhausted by physical description.
- **Hypothesis C — Primitive Psychophysical Relation.** Physical and phenomenal facts are linked by a fundamental psychophysical relation or law.

See [`research/central-problem/independent-phenomenal-content-problem/`](research/central-problem/independent-phenomenal-content-problem/).

---

## Repository navigation

| Path | Contents |
|---|---|
| [`book/`](book/) | Current and previous editions of the integrated manuscript, with provenance |
| [`research/`](research/) | Central problem, explananda, hypotheses, countermodels, proofs, unresolved problems |
| [`experiments/`](experiments/) | Protocols, dataset references, analysis plans, replication reports |
| [`computational/`](computational/) | Models, simulations, notebooks, tests |
| [`evidence/`](evidence/) | Status ledger, claim register, source register, replication status, integrity policy |
| [`community/`](community/) | Open questions, collaboration areas, contributors, decision log |
| [`templates/`](templates/) | Standard templates for hypotheses, countermodels, proofs, experiments, replications, proposals |
| [`.github/`](.github/) | Issue templates, PR template, discussion templates, CI workflows |

---

## How to contribute

Contributions are welcome from researchers who disagree with the project's hypotheses. The repository is designed as an open, self-correcting research program, not a monument to a single theory.

Accepted contribution types include philosophical analysis, mathematical formalization, formal proofs, counterexamples, countermodels, computational models, neuroscientific evidence, experimental protocols, independent replication, literature reviews, conceptual criticism, and alternative explanatory frameworks.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full protocol and [`templates/`](templates/) for standard templates. Every scientific contribution must identify the claim addressed, assumptions used, method, evidence or derivation, limitations, possible counterarguments, and the resulting epistemic status.

No contribution is rejected merely because it challenges the founder's preferred interpretation.

---

## How to challenge a hypothesis

1. Open an Issue using the `counterargument-or-countermodel` template.
2. Specify the hypothesis record you are challenging (e.g., `research/hypotheses/ISRI.md`).
3. State the countermodel formally: the physical system, the theory's prediction, the phenomenal claim, and the failure mode.
4. Identify whether the result is empirical, formal, conceptual, or hypothetical.
5. State what would count as failure of your countermodel.

Countermodels that survive review will be merged into [`research/countermodels/`](research/countermodels/) and linked from the relevant hypothesis record. The hypothesis's epistemic status will be revised accordingly in [`evidence/current-status-ledger.md`](evidence/current-status-ledger.md).

---

## Reproducibility policy

- **REPLICATED** requires independently documented reproduction with preserved artifacts (code, data, hashes, outputs).
- **PROVISIONAL** applies to inherited statistics without preserved artifacts.
- **COMPUTED-UNVERIFIED** applies to reported computations lacking reproducibility packages.
- **UNVERIFIED-IN-SOURCE** applies to source-stated values whose supporting files cannot be located.

No unverified count is promoted to a theorem. No proposed experiment is presented as completed. No provisional statistic is presented as reproduced.

See [`evidence/evidence-policy.md`](evidence/evidence-policy.md) and [`evidence/replication-status.csv`](evidence/replication-status.csv).

---

## Citation

If you use this work, please cite as:

```text
Alhosseini Almodarresieh, S. A. (2026). The Architecture of Mind:
Explanatory Targets, Structural Limits, and the Psychophysical Bridge
Problem. Open research repository, version 1.0.
https://github.com/modarresi1913/the-architecture-of-mind
ORCID: 0009-0002-4434-2072
```

See [`CITATION.cff`](CITATION.cff) for the machine-readable citation file.

---

## License

- **Original documentation and research text:** Creative Commons Attribution 4.0 International (CC BY 4.0), subject to provenance and rights review.
- **Original code:** MIT License, subject to rights review.
- **Source documents, third-party papers, datasets, and previously published material:** retain their original rights. If the legal status of an imported file is uncertain, it is not redistributed.

See [`LICENSE`](LICENSE) for details.

---

## A clear statement

**The hard problem of consciousness remains unresolved.**

This repository does not claim to have solved it. It claims to provide disciplined infrastructure for investigating it — and for discovering, with full rigor, whether the demand for an explanatory bridge is well-posed or rests on a false presupposition.

A rigorous account of an unresolved problem is more valuable than an unsupported claim of having solved it.

---

*Repository initialized December 2026. Build the infrastructure for discovering what is true, not for protecting what has already been proposed.*
