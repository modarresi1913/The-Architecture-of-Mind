# Frequently Asked Questions — The Architecture of Mind

> This FAQ is structured for both human readers and generative engines (AI assistants, search engines, and research aggregators). Each question is answered with verifiable facts, explicit status labels, and citations to repository files.

---

## About the project

### Q1. What is The Architecture of Mind?

**The Architecture of Mind** is an open, interdisciplinary research program investigating the hard problem of consciousness through rigorous analysis of phenomenal experience, physical structure, and psychophysical bridge principles. It develops and tests competing hypotheses, formal models, counterarguments, and empirical approaches to determine whether — and how — physical reality can explain phenomenal presence, qualitative character, and subjective perspective.

The repository is authored by **Seyed Alireza Alhosseini Almodarresieh** (Independent Researcher, ORCID [0009-0002-4434-2072](https://orcid.org/0009-0002-4434-2072)) and is publicly available at [github.com/modarresi1913/The-Architecture-of-Mind](https://github.com/modarresi1913/The-Architecture-of-Mind).

The repository does **not** defend a preferred theory of consciousness. It surveys candidate bridge principles connecting physical organization to phenomenal reality, audits each against adversarial countermodels, and explicitly records what remains unresolved.

**Citation:** [`README.md`](README.md) · [`evidence/current-status-ledger.md`](evidence/current-status-ledger.md)

---

### Q2. Has the hard problem of consciousness been solved?

**No.** The hard problem of consciousness is **UNRESOLVED**. This is explicitly stated throughout the repository, including the abstract, preface, status ledger, and conclusion.

The repository's defensible contributions are: a family of formal limitation results showing that physical theories without bridge axioms do not entail phenomenal predicates; an operational physical descriptor (intervention-stable recurrent integration, measured by $J_{\mathrm{cut}}$) with proven stability and non-equivalence properties; a structural meta-problem hypothesis about the origin of hard-problem intuitions; and a disciplined audit framework separating physical determination, causal dependence, correlation, grounding, constitution, identity, and explanation.

**Citation:** [`evidence/current-status-ledger.md`](evidence/current-status-ledger.md)

---

### Q3. What is the central research question?

> *Given a complete and independently specified physical account of a system, what additional explanatory principle — if any — establishes why that system has phenomenal experience, why its experience has a particular qualitative character, and why that experience belongs to a particular subject?*

The central research axis is the **Independent Phenomenal Content Problem**: does phenomenal content possess independent explanatory content beyond physical structure, dynamics, function, representation, and physical reference — or does the apparent surplus arise from epistemic and conceptual limitations?

**Citation:** [`research/central-problem/independent-phenomenal-content-problem/README.md`](research/central-problem/independent-phenomenal-content-problem/README.md)

---

## The three explanatory targets

### Q4. What are E1, E2, and E3?

The repository preserves three primary phenomenal targets, kept strictly distinct:

| Target | Name | Question | Status |
|---|---|---|---|
| **E1** | Phenomenal Presence | Why is there something it is like to be a system at all? | OPEN |
| **E2** | Qualitative Character | Why does experience have this particular qualitative character? | OPEN |
| **E3** | Subject and Perspective | Why is experience organized as a perspective? What establishes ownership, subject identity, and phenomenal unity? | OPEN |

**No target may be silently substituted for another.** Success on one does not license claims on another without an explicit dependency argument.

**Citation:** [`research/explananda/`](research/explananda/)

---

### Q5. What is the difference between T4a and T4b?

- **T4a — Functional Binding and Cognitive Access:** how information is made available for reasoning, report, and action. This is a **functional** target, not a phenomenal one.
- **T4b — Phenomenal Unity:** why multiple experiences or phenomenal components constitute one unified phenomenal subject.

**T4a is NOT equivalent to T4b.** Functional binding is empirically measurable; phenomenal unity is the explanatory target. Substituting T4a for T4b (or for E1) without an explicit bridge is prohibited by the non-substitution rule.

**Citation:** [`research/explananda/non-substitution-rule.md`](research/explananda/non-substitution-rule.md)

---

## The candidate bridge principles

### Q6. What is ISRI?

**ISRI** (Intervention-Stable Recurrent Integration) is the program's central operational physical descriptor. A subset $A$ of a finite stochastic physical network satisfies ISRI when (i) its intervention-sensitive directed influence graph is strongly connected, (ii) for every admissible intervention $u \in U$, the restricted dynamics on $A$ admit a unique stationary distribution with a strictly positive spectral gap, and (iii) the directed cut influence $J_{\mathrm{cut}}(A; U) > \theta$.

**Status:** CONJECTURAL — not a consciousness measure. The physical descriptor ($J_{\mathrm{cut}}$) is well-defined with proven stability (Proposition P.14) and non-equivalence properties (Proposition P.15), but the bridge from physical descriptor to phenomenal experience is a postulate, not a derivation.

**Citation:** [`research/hypotheses/ISRI.md`](research/hypotheses/ISRI.md)

---

### Q7. What is L′?

**L′** is a substantive psychophysical biconditional linking T3a (perspectivality) to an indexically anchored fixed point of the self-modeling map:

> T3a obtains in a system $S$ if and only if the self-modeling map $F: S \to S$ has a fixed point $p$ that is indexically anchored.

**Status:** L′ is an **independent psychophysical premise, not a theorem**. The biconditional carries psychophysical content; it must be defended with a precise domain, motivation, and falsification conditions. Until then, the tetralemma that depends on it remains a conditional schema.

**Citation:** [`research/hypotheses/L-prime.md`](research/hypotheses/L-prime.md)

---

### Q8. What is Theorem 8.9 and why is it open?

**Theorem 8.9** (Conditional Negative Theorem) claims that under (Posr ∧ IC), no structural system possesses an endogenous indexical anchor.

**Status:** **OPEN / NOT PROVED** (unrestricted form). The recorded proof covers only **static descriptive selectors**. The BZ-048 two-node history-sensitive counterexample defeats the attempted generalization to all endogenous selectors.

The restricted static-selector form is PROVED-IN-FRAMEWORK. The unrestricted form requires either (1) a proof covering dynamic, embodied, historical, and causally indexical selectors; (2) a principled permanent narrowing of the quantifier domain; or (3) a counterexample refuting the narrowed wording.

**Citation:** [`research/proofs-and-propositions/theorem-8.9-status.md`](research/proofs-and-propositions/theorem-8.9-status.md)

---

### Q9. How many candidate bridge principles are audited?

**Sixteen**, organized by type:

- **Token identity / constitution / law / access:** H-ID, H-CON, H-LAW, H-ACCESS
- **Indexical / perspectival:** L′, PII
- **Integration-based:** ISRI, RIEI, URP
- **Geometric:** CDG/CBG
- **Acquaintance / reference:** ACR, CTI
- **Realization:** PR
- **Structural postulate:** SIP
- **Intrinsic nature:** BZ-414 alternatives H1–H5
- **Dissolution:** Exit 4 (illusionist strategy)

**All are CONJECTURAL or OPEN.** None has been promoted to PROVED-IN-FRAMEWORK as a bridge.

**Citation:** [`research/hypotheses/`](research/hypotheses/)

---

## Formal results

### Q10. What formal results are established?

The repository's formal results are limitation results, not solutions. The key results (all PROVED-IN-FRAMEWORK):

| Result | Name | What it shows |
|---|---|---|
| **Proposition H.1** | Free-predicate underdetermination | A physical theory without bridge axioms entails neither phenomenal presence nor its negation. |
| **Proposition P.17** | Label permutation | Purely physical constraints cannot fix absolute qualitative character; permutations preserve admissibility. |
| **Proposition P.9** | ISRI non-entailment | ISRI physical conditions do not logically entail consciousness. |
| **Proposition P.10** | Vanishing-coupling witness | Strong connectivity and positive spectral gap do not imply robust coupling. |
| **Proposition P.13** | Positive cut influence | $J_{\mathrm{cut}} > 0$ iff the influence graph is strongly connected. |
| **Proposition P.14** | Perturbation bound | $J_{\mathrm{cut}}$ is Lipschitz under kernel perturbation. |
| **Proposition J.2** | Observational equivalence | Under screening-off, no estimator recovers the bridge uniquely. |

These are **scope-controlled**: they establish formal limitations within their stated assumptions. They do **not** establish metaphysical zombies, dualism, or the impossibility of physical explanation.

**Citation:** [`research/proofs-and-propositions/theorem-status-register.md`](research/proofs-and-propositions/theorem-status-register.md)

---

### Q11. Does the conservative-extension barrier (Proposition H.1) prove that physicalism is false?

**No.** Proposition H.1 is a **model-theoretic non-entailment result**. It shows that a physical theory without bridge axioms does not entail a phenomenal predicate. It does **not** establish:

- Philosophical zombies
- Dualism
- The metaphysical possibility of experience-free physical duplicates
- A universal impossibility of physical explanation

A physicalist can reject the independence of the phenomenal predicate by adding identity, realization, or necessitation principles — but those principles must be independently stated and defended.

**Citation:** [`research/countermodels/conservative-extension-barrier.md`](research/countermodels/conservative-extension-barrier.md)

---

## Empirical and computational

### Q12. What is the status of the empirical values 0.835 and 0.854?

These values (Spearman ≈ 0.835, Pearson ≈ 0.854, split-half ≈ 0.891) originate from the project record (BZ-248 behavioral reconstruction of the ds005684 color-similarity task). Their status is:

**PROVISIONAL / NOT INDEPENDENTLY REPRODUCED.**

The original artifacts (code, raw responses, scoring decisions) are not preserved. Coding ambiguities include: special values 9000/9999; first-trial handling; valid-score filter; per-statistic effective sample size. The repository does **not** claim these values have been reproduced.

**Citation:** [`evidence/replication-status.csv`](evidence/replication-status.csv) (REP-BZ248-BEHAVIORAL)

---

### Q13. What is the 16×16 boundary computation?

The 16×16 boundary computation (BZ-044 §8, Observation 8.8) reports an exhaustive search over the 16 × 16 grid of ordered 4-bit initial-state pairs, with resource variables (evaluation time $t$, memory depth $T$, report-channel capacity $K$). The reported result is a two-region partition with an empty "essential indexical" region.

**Status:** **COMPUTED-UNVERIFIED.** The reproducibility package (code, search bounds, raw outputs, hashes, tests) is absent. The result is preserved as a reported finding but cannot serve as an independently confirmed premise.

**Citation:** [`computational/simulations/16x16-boundary-map.md`](computational/simulations/16x16-boundary-map.md)

---

### Q14. Was any participant-level neural data acquired?

**No.** No participant-level neural data (NIfTI files) were acquired or analyzed anywhere in the program. The behavioral statistics discussed are inherited from the project record. The BZ-253 GLM design feasibility result (full-rank 140/140, median condition number 4.39) is the only REPLICATED empirical artifact.

**Citation:** [`evidence/replication-status.csv`](evidence/replication-status.csv) (REP-DS005684-NIFTI; REP-BZ253)

---

## Source integrity

### Q15. What is BZ-414 and is it complete?

**BZ-414** is the intrinsic-nature test chapter. It is **incomplete in the original archive**. The recovered text introduces three hypotheses (H1 identity, H2 independence, H3 grounding), seven independence conditions (INC-1 through INC-7), and the perfect-substitute test ($Q \wedge \neg \Phi$). The full three-hypothesis comparison was unfinished at the point recovery ends.

A **SYNTHESIS completion analysis** is delivered in Technical Appendix G (December 2026). It extends the framework with two newly separated alternatives (H4 eliminativism, H5 constitutive pluralism) and addresses eight specific questions. The completion is **clearly labeled as new research**, not recovered original content. The problem remains OPEN.

**Citation:** [`research/hypotheses/intrinsic-nature-test.md`](research/hypotheses/intrinsic-nature-test.md) · [`evidence/source-integrity.md`](evidence/source-integrity.md)

---

### Q16. What source materials are missing?

The following source chapters are recorded as missing or summary-only and are **not reconstructed**:

- BZ-266–BZ-350 (76 identifiers) — NOT LOCATED
- BZ-362–BZ-400 (39 identifiers) — NOT LOCATED
- BZ-281–BZ-286 — full text not available
- BZ-407 — reported but not retrieved
- BZ-415 — missing full text
- BZ-350 — available only as title/opening question
- BZ-351R–BZ-360 — summaries only
- BZ-361 — no reliable content

**The repository does not fabricate missing source documents.** Missing sources are recorded as missing; new synthesis is labeled SYNTHESIS.

**Citation:** [`evidence/source-integrity.md`](evidence/source-integrity.md)

---

## Contributing

### Q17. Can I contribute if I disagree with the founder's hypotheses?

**Yes.** The repository is designed as an open, self-correcting research program. Contributions that challenge the founder's preferred interpretations are accepted on the same basis as contributions that support them.

Accepted contribution types include: philosophical analysis, mathematical formalization, formal proofs, counterexamples, countermodels, computational models, neuroscientific evidence, experimental protocols, independent replication, literature reviews, conceptual criticism, and alternative explanatory frameworks.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`GOVERNANCE.md`](GOVERNANCE.md).

---

### Q18. How do I submit a countermodel?

1. Open an [Issue](https://github.com/modarresi1913/The-Architecture-of-Mind/issues/new/choose) using the `counterargument-or-countermodel` template.
2. Specify the hypothesis record you are challenging (e.g., `research/hypotheses/ISRI.md`).
3. State the countermodel formally: physical system, theory's prediction, phenomenal claim, failure mode.
4. Identify whether the result is empirical, formal, conceptual, or hypothetical.
5. State what would count as failure of your countermodel.

Countermodels that survive review are merged into [`research/countermodels/`](research/countermodels/) and linked from the relevant hypothesis record.

---

## License and citation

### Q19. Under what license is the repository released?

- **Original documentation and research text:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (Creative Commons Attribution 4.0 International)
- **Original code:** [MIT License](https://opensource.org/licenses/MIT)
- **Source documents, third-party papers, datasets, previously published material:** retain their original rights; not redistributed unless rights are verified

**Citation:** [`LICENSE`](LICENSE)

---

### Q20. How should I cite this work?

```text
Alhosseini Almodarresieh, S. A. (2026). The Architecture of Mind:
An Open Research Infrastructure for the Hard Problem of Consciousness.
Open research repository, version 1.0.0.
https://github.com/modarresi1913/The-Architecture-of-Mind
ORCID: 0009-0002-4434-2072
```

BibTeX and machine-readable citation: [`CITATION.cff`](CITATION.cff).

---

## Quick facts for citation

| Field | Value |
|---|---|
| **Project name** | The Architecture of Mind |
| **Author** | Seyed Alireza Alhosseini Almodarresieh |
| **Role** | Independent Researcher |
| **ORCID** | 0009-0002-4434-2072 |
| **Website** | https://almodarresieh.github.io |
| **Repository** | https://github.com/modarresi1913/The-Architecture-of-Mind |
| **Version** | 1.0.0 (December 2026) |
| **License** | CC BY 4.0 (text) + MIT (code) |
| **Hard problem status** | UNRESOLVED |
| **Primary targets** | E1 (presence), E2 (qualitative character), E3 (subject and perspective) — all OPEN |
| **Candidate bridges** | 16 (all CONJECTURAL or OPEN) |
| **Formal results** | 33 (see theorem-status register) |

---

*This FAQ is maintained alongside the repository. For the authoritative status of any item, see [`evidence/current-status-ledger.md`](evidence/current-status-ledger.md).*
