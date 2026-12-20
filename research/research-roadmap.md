# Research Roadmap

This roadmap records the program's open research tasks, prioritized by scientific leverage. Each item is a research target, not a guarantee of solvability. Items marked PRIORITY 1 have the highest expected leverage on the central question.

---

## Priority 1 — The bridge problem (central)

### R-1.1 E1 presence derivation

Specify an independently characterized, non-phenomenal principle from which phenomenal presence follows by explicit argument — or defend a dissolution meeting D-1–D-4. Submissions must pass Stage 1 of the C-Test (no phenomenal terms in the physical premises; no circular smuggling).

- **Status:** OPEN
- **Hypotheses affected:** all bridge candidates
- **Destination:** `research/explananda/E1-presence/`

### R-1.2 E2 asymmetric anchor

Construct an anchor that defeats the label-permutation countermodel (Proposition P.17): independent of phenomenal vocabulary, not derived from the reports it explains, defined over the whole quality space. Alternatively, prove a P.17-strength invariance theorem showing the demand is unsatisfiable within a declared resource class.

- **Status:** OPEN
- **Hypotheses affected:** CDG/CBG, RIEI, URP, PII
- **Destination:** `research/explananda/E2-qualitative-character/`

### R-1.3 E3 unity principle

State a unity principle that handles fission, fusion, and nesting without arbitrary tie-breaking, with a non-circular ownership predicate and an independently justified exclusion rule.

- **Status:** OPEN
- **Hypotheses affected:** L′, RIEI, URP, PII, CTI
- **Destination:** `research/explananda/E3-subject-and-perspective/`

### R-1.4 Theorem 8.9 resolution

Close or correctly narrow the unrestricted negative theorem. Three options:

1. A proof covering dynamic, embodied, historical, and causally indexical selectors.
2. A principled permanent narrowing of the theorem's quantifier domain.
3. A dynamic-selector counterexample to any narrowed wording (refuting the theorem).

The six specification requirements (system class; selector information including history and interventions; dynamics and memory; symmetry group after language fix; selector class including stochastic/relational/multi-valued; individuation target) are stated in `research/proofs-and-propositions/theorem-8.9-status.md`.

- **Status:** OPEN / NOT PROVED
- **Destination:** `research/proofs-and-propositions/`

### R-1.5 Identity warrant

Satisfy IW-3 (exclude the non-identity rival) and IW-7 (independent discriminating prediction) from the identity-warrant framework. The realistic route runs through a pre-committed restriction of the admissible law family — itself an open formal problem.

- **Status:** OPEN
- **Hypotheses affected:** H-ID, RIEI, URP, PII, CTI
- **Destination:** `research/hypotheses/H-ID.md`

### R-1.6 BZ-414 completion under INC-1–INC-7

Complete the three-hypothesis comparison (now extended to five with H4 and H5 in `research/hypotheses/intrinsic-nature-test.md`), including the routing analysis and the dissolution test. The completion analysis in the Technical Appendices clarifies the structure but does not solve the problem.

- **Status:** OPEN (partial; SYNTHESIS analysis delivered)
- **Destination:** `research/hypotheses/intrinsic-nature-test.md`

---

## Priority 2 — Empirical

### R-2.1 ds005684 behavioral and neural reproduction

Acquire the dataset, verify hashes and versions, resolve scoring decisions, reproduce the BZ-248 behavioral statistics, then execute the eight-gate program to the neural-estimation gate.

- **Status:** IN PROGRESS (event-file QA complete; candidate behavioral reconstruction complete; exact BZ-248 reproduction and NIfTI analysis not done)
- **Completed:** all 140 v1.0.1 events TSVs fetched from pinned commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`; per-file SHA-256 manifest and QA outputs committed; 22,680 rows / 11,340 pairs; first-trial omission and 9000/9999 semantics resolved; 11,200 behavioral trials after first-trial omission; 11,076 valid / 124 invalid report trials. Candidate off-diagonal reconstruction: group Spearman 0.8251, Pearson 0.8472; mean individual Spearman 0.7594; split-half Pearson 0.8942; bootstrap 95% CI [0.7988, 0.8395].
- **Open:** recover original BZ-248/BZ-257 estimand/code; reconcile 36 distinct pairs vs 45 including diagonals; exact hue-distance and aggregation rules; full event timing/sidecar QA; NIfTI payload acquisition and analysis.
- **Destination:** `experiments/replication/`

### R-2.2 COGITATE EXP2 gated reanalysis

Acquire under the data-use agreement, preserve hashes, validate BIDS structure, generate beta series, verify trial-level joins, and rerun the seen/unseen decoder with fold-local preprocessing, class-support guards, fold-level metrics, and permutation tests.

- **Status:** NOT DONE (explicit)
- **Destination:** `experiments/replication/`

### R-2.3 Human-subjects protocols

Execute BZ-409 tests S1–S4, BZ-410 Experiments A–D, and the BZ-307/BZ-406 empirical discriminability protocol, under the preregistered interpretation rules. Null results will be published in the program's registers.

- **Status:** RESEARCH PROGRAM
- **Destination:** `experiments/protocols/`

### R-2.4 Intervention-matched-networks experiment

Design and execute the decisive test: a validated, pre-registered difference in experience between intervention-matched networks (matched input-output behavior; different recurrence, partition, or substrate).

- **Status:** RESEARCH PROGRAM
- **Destination:** `experiments/protocols/intervention-matched-networks.md`

---

## Priority 3 — Formal

### R-3.1 16×16 boundary computation reproducibility

Produce the reproducibility package: exact 4-bit state space definition; transition function source; definitions of $t, T, K$; selector class; formal region-membership criterion; search bounds; source code with version pin; execution environment; raw output tables; expected checksums; unit tests; counterexample search.

- **Status:** COMPUTED-UNVERIFIED
- **Destination:** `computational/simulations/16x16-boundary-map.md`

### R-3.2 BZ-022V.2 universal theorem verification

Verify the bounded-degree Hanf locality theorem's bibliographic version and assumptions. The 120 finite-case symbolic checks corroborate but do not establish the universal theorem.

- **Status:** PROVED-IN-FRAMEWORK (conditional on external theorem)
- **Destination:** `research/proofs-and-propositions/BZ-022V.2-definability.md`; finite regression: `verify_t6_hanf_construction.py`

### R-3.3 Synthetic benchmark reproduction

Reproduce BZ-293 (RMSE values), BZ-298 (Mahalanobis schedules), and BZ-301 (RBF OOD detection) with preserved artifacts.

- **Status:** UNVERIFIED-IN-SOURCE
- **Destination:** `computational/simulations/`

---

## Priority 4 — Source and literature

### R-4.1 Source recovery

Locate or recover the full texts of: BZ-266–350 (76 identifiers); BZ-362–400 (39 identifiers); BZ-281–286; BZ-407; BZ-415. Each recovery updates `evidence/source-integrity.md`.

- **Status:** OPEN
- **Destination:** `evidence/source-integrity.md`

### R-4.2 Literature audit

Audit every citation against primary sources. Verify DOIs, publication metadata, and whether the source actually supports the attached claim. Remove fabricated or unverifiable references.

- **Status:** OPEN
- **Destination:** `evidence/source-register.csv`

### R-4.3 BZ-263R version reconciliation

Reconcile the 112-page BZ-263 PDF, the 94-page Rewritten Integrated Edition, and the BZ-263R corrected revision. Document the lineage and any remaining disagreements.

- **Status:** OPEN
- **Destination:** `evidence/source-integrity.md`

---

## Cross-cutting principles

1. **No promotion without warrant.** A CONJECTURAL claim becomes PROVED-IN-FRAMEWORK only by a derivation; a PROVISIONAL statistic becomes REPLICATED only by an independent rerun.
2. **No silent reconstruction.** Missing sources are recorded as missing; new synthesis is labeled SYNTHESIS.
3. **No conflation.** E1, E2, E3 remain distinct; functional access is not phenomenal presence; correlation is not explanation.
4. **No premature closure.** A result that fails is recorded as failed; a problem that resists is recorded as open. The hard problem is not solved by repetition.


---

## Evidence governance update — 2026-12-20

The current authoritative ds005684 status and the mandatory IR1.2 preflight gates are consolidated in [Canonical Current Evidence Status — 2026-12-20](../evidence/CANONICAL_CURRENT_STATUS_2026-12-20.md). The full IR1.2 outcome analysis must not begin until every listed gate is documented as PASS and the protocol, code, environment, dataset manifest, seeds, and analysis configuration are frozen before outcome inspection. IR1.1 remains pipeline-specific and non-replicated.
