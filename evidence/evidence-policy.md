# Evidence Policy

This document defines the standards for evidence, reproducibility, and claim promotion in this repository.

---

## 1. Evidence types

| Type | Description | Examples |
|---|---|---|
| Formal | Mathematical proof or derivation | Proposition H.1, P.17, J.2 |
| Computational | Numerical computation or simulation | 16×16 boundary map, two-bit family |
| Empirical | Observation or experiment | BZ-248 behavioral statistics, BZ-253 GLM design |
| Conceptual | Philosophical analysis | The non-substitution rule, the dissolution standard |
| Hypothetical | Proposed experiment or model | BZ-307 EDS protocol, BZ-410 Experiments A–D |

---

## 2. Reproducibility tiers

| Tier | Label | Requirements |
|---|---|---|
| 1 | REPLICATED | Independent rerun by a party other than the original analyst, with preserved artifacts (code, data, hashes, outputs). |
| 2 | SUPPORTED | Evidence supports the claim but does not establish it conclusively. |
| 3 | PROVISIONAL | Inherited from project record without preserved artifacts. |
| 4 | COMPUTED-UNVERIFIED | Reported as computed; reproducibility package absent. |
| 5 | UNVERIFIED-IN-SOURCE | Source states a value; supporting files cannot be located. |
| 6 | NOT DONE (explicit) | Proposed but not executed. |
| 7 | RESEARCH PROGRAM | Protocol specified; not executed. |

---

## 3. Promotion rules

A claim's status may be promoted only by supplying what the label advertises:

| From | To | Requirement |
|---|---|---|
| CONJECTURAL | PROVED-IN-FRAMEWORK | A derivation from stated premises. |
| PROVISIONAL | REPLICATED | Independent rerun with preserved artifacts. |
| COMPUTED-UNVERIFIED | REPLICATED | Full reproducibility package. |
| OPEN | PROVED-IN-FRAMEWORK | A derivation or a defensible dissolution. |
| OPEN | REFUTED | A counterexample within the stated scope. |
| CONDITIONAL | PROVED-IN-FRAMEWORK | Independent defense of the assumptions. |

---

## 4. Demotion rules

A claim's status must be demoted if:

- A counterexample is found within its stated scope (→ REFUTED for that scope).
- The supporting artifacts are lost or found to be defective (→ PROVISIONAL or RETIRED).
- The assumptions are found to be undefended (→ CONDITIONAL or CONJECTURAL).

Demotions are recorded in the file's revision history and in [`current-status-ledger.md`](current-status-ledger.md).

---

## 5. Required artifacts for empirical and computational claims

For any empirical or computational claim to be promoted above PROVISIONAL:

1. **Source code** with version pin (git commit hash or equivalent).
2. **Execution environment** (language version, package versions, OS).
3. **Input data** with SHA-256 hashes.
4. **Random seeds** for any stochastic step.
5. **Raw outputs** (not just summary statistics).
6. **Statistical procedure** with explicit estimator, uncertainty quantification, and multiple-comparison handling.
7. **Unit tests** covering boundary cases.
8. **Counterexample search** for any claimed universal result.
9. **Independent rerun** by a party other than the original analyst.
10. **Date-stamped preregistration** for any empirical protocol.

A result lacking any of these is at most PROVISIONAL. A numerical claim lacking all of these is UNVERIFIED-IN-SOURCE.

---

## 6. Calibration firewall

First-person reports are the primary evidence for phenomenal content, but reports are mediated by access (T4a) and may not faithfully reflect phenomenal reality. Any use of reports as evidence for phenomenal claims must:

1. State the calibration assumption explicitly.
2. Defend the calibration assumption independently (not through the reports it explains).
3. Acknowledge the firewall: report accuracy does not automatically establish phenomenal presence.
4. Test sensitivity to the calibration assumption.

Substituting T4a for E1, E2, or E3 without this disclosure is prohibited.

---

## 7. Bridge warrant

A bridge candidate (L′, ISRI, CDG/CBG, etc.) is CONJECTURAL until it has:

1. An independent motivation (not defined through the phenomenal conclusion).
2. A discriminating empirical prediction (not matched by rivals).
3. A countermodel defeat (the candidate survives its strongest countermodels).
4. A scope statement (the domain over which the bridge is claimed).

Operational success (e.g., $J_{\mathrm{cut}}$ predicting reports) is necessary but not sufficient for bridge warrant.

---

## 8. Non-fabrication

- Never invent DOIs, datasets, citations, participant counts, experimental results, or replication status.
- If a source's verification is not possible, label it UNVERIFIED.
- If a result's reproduction is not possible, label it PROVISIONAL or UNVERIFIED-IN-SOURCE.
- If a proof cannot be completed, label it OPEN.

---

## 9. Audit trail

Every claim in [`claim-register.csv`](claim-register.csv) records:

- Claim ID
- Claim statement
- Research domain
- Source
- Method
- Evidence type
- Assumptions
- Epistemic status
- Replication status
- Known limitations
- Last reviewed
- Related claims

Every source in [`source-register.csv`](source-register.csv) records:

- Source ID
- Full bibliographic reference
- DOI or stable URL
- Publication year
- Source type
- Relevant claims
- `legacy_status_label` (historical only; not a current verification verdict)
- Bibliographic identity status (`CONFIRMED`, `MISMATCH`, `NOT_ASSESSED`)
- Primary-source access status (`FULL_TEXT_ACCESSED`, `ABSTRACT_OR_METADATA_ONLY`, `METADATA_ONLY`, `NOT_ACCESSED`, `MISSING`)
- Claim-support status (`CHECKED_SUPPORTS`, `CHECKED_PARTIAL`, `CHECKED_CONTRADICTS`, `ABSTRACT_LEVEL_ONLY`, `NOT_ASSESSED`)
- Notes

Every replication in [`replication-status.csv`](replication-status.csv) records:

- Study ID
- Dataset
- Code
- Preprocessing
- Analysis protocol
- Reported result
- Independent replication
- Uncertainty
- Limitations
