# Empirical Validation Program

**Status (2026-12-12):** V0 baseline inventory completed. V1 event-file acquisition/QA completed and a candidate behavioral geometry reconstruction executed; exact BZ-248 reproduction remains NOT DONE because the original estimand and code are unavailable. V2–V4 remain NOT DONE / RESEARCH PROGRAM.  
**Scope:** Reproduce and audit the repository's existing empirical claims before initiating new experiments.  
**Publication rule:** This program does not modify or delay the published edition of *The Architecture of Mind*. Corrections and new results belong in version-controlled research records.

## Objective

Establish which empirical claims in the repository survive transparent, reproducible analysis. Separate metadata inspection, data acquisition, analysis, internal reproduction, and independent replication. A result must not be promoted merely because a dataset or protocol has been identified.

## Phase V0 — Freeze and inventory the baseline

1. Record the repository commit used as the baseline.
2. Inventory every empirical claim in the claim register and every related entry in `evidence/replication-status.csv`.
3. For each claim, record its target, current evidence tier, source dataset, code availability, and missing artifacts.
4. Preserve existing status labels and prior results. Do not silently overwrite, harmonize, or upgrade them.
5. Publish the inventory as a dated, version-controlled report.

**Status:** COMPLETED as an initial baseline inventory on 2026-12-12. The dated report records remaining remediation actions.

**Exit condition:** Every empirical claim in scope has a traceable status and an explicit next action.

## Phase V1 — Reproduce ds005684 behavioral results

This phase precedes any participant-level neural claim.

**Current status:** PARTIAL. All 140 v1.0.1 events TSVs were acquired, SHA-256 hashed, and structurally audited. A candidate 36-distinct-pair analysis yielded group Spearman 0.8251, Pearson 0.8472, mean individual Spearman 0.7594, split-half Pearson 0.8942, and participant-bootstrap 95% CI [0.7988, 0.8395]. These are close to but do not exactly reproduce the project-record targets (0.835, 0.854, 0.757, 0.891, CI [0.801, 0.844]). Including diagonal pairs changes the result substantially, demonstrating estimand sensitivity. The original BZ-248/BZ-257 code and exact aggregation contract remain unrecovered. See `experiments/replication/ds005684-candidate-behavioral-reconstruction-2026-12-12.md`.

1. Acquire the relevant OpenNeuro ds005684 release and record the exact version, DOI, file manifest, and cryptographic hashes.
2. Preserve the existing event-data artifacts and document any differences from the acquired release.
3. Resolve, without outcome-driven choices, the documented coding questions: handling of 9000/9999 values, first-trial treatment, valid-score filtering, and effective sample size for each statistic.
4. Recompute the BZ-248 behavioral statistics, including the reported Spearman, Pearson, and split-half values.
5. Report uncertainty intervals, exact analysis populations, exclusions, and sensitivity analyses for defensible alternative coding decisions.
6. Compare outputs with the reported values. Do not tune preprocessing or exclusions merely to force agreement.
7. Record code, environment, seeds where applicable, raw outputs, and tests.

**Exit condition:** A reproducible behavioral report either confirms the target statistics within declared tolerances or documents the discrepancy and its cause. Until then, the reported values remain provisional and must not be described as reproduced.

## Phase V2 — ds005684 neural analysis

Proceed only after V1 is complete and the required participant-level imaging data have actually been acquired.

1. Verify NIfTI availability, dataset version, file integrity, and hashes.
2. Validate the BIDS structure and record any deviations.
3. Execute the registered eight-gate analysis in `experiments/protocols/ds005684-eight-gate.md`; expand that protocol before execution if its gates are not sufficiently operational.
4. Document preprocessing, exclusions, estimands, model choices, uncertainty, and all deviations.
5. Keep behavioral reproduction and neural analysis as separate evidence claims.

**Exit condition:** The complete analysis is reproducible from the pinned inputs and code, with all gates reported—including failed or inconclusive gates.

## Phase V3 — COGITATE EXP2 gated reanalysis

Do not begin participant-level analysis until the full dataset is lawfully acquired under the applicable data-use agreement.

1. Record the exact archive DOI/release, access conditions, file manifest, and hashes.
2. Validate BIDS structure and document exclusions and trial-join logic.
3. Reproduce the beta-series construction and trial-level joins from preserved code.
4. Evaluate seen/unseen decoding using fold-local preprocessing to prevent leakage.
5. Report class support, fold-level metrics, uncertainty, permutation tests, and all deviations.
6. Preserve negative, null, and unstable results.

**Exit condition:** The full pipeline is reproducible from pinned inputs and code, and its conclusions are limited to what the analysis actually measures.

## Phase V4 — New human-subject experiments

New experiments are downstream of the existing-data audits, not a substitute for them.

Before recruitment or data collection:

- State a discriminating prediction for the target hypothesis and for serious rival explanations.
- Specify primary and secondary outcomes, estimands, exclusion rules, stopping rules, and analysis code.
- Conduct and document an appropriate power or precision analysis.
- Preregister the protocol and analysis plan.
- Obtain required ethics/IRB approval, informed consent, and data-use permissions.
- Define data security, retention, sharing, and participant-protection procedures.

The intervention-matched-networks protocol and BZ-409/BZ-410 remain research proposals until these requirements are met and the experiments are actually conducted.

## Required report for every empirical claim

Each report must include:

- Claim ID and exact proposition tested.
- Evidence tier before and after the work, with reasons for any change.
- Dataset DOI, release/version, access conditions, manifest, and hashes.
- Code repository and immutable commit identifier.
- Software environment and dependency versions.
- Preprocessing, exclusions, and analysis population.
- Estimand, statistical procedure, uncertainty method, and multiplicity handling where relevant.
- Random seeds and raw or minimally processed outputs, where applicable and lawful.
- Unit tests, validation checks, and sensitivity analyses.
- Deviations from protocol and reasons.
- Whether the work is an internal rerun or an independent replication.
- A concise account of null, failed, ambiguous, and disconfirming results.

## Evidence and interpretation safeguards

1. Dataset metadata inspection is not data acquisition.
2. Data acquisition is not analysis.
3. An internal rerun is not independent replication.
4. Behavioral prediction, reportability, decoding, or access is not by itself evidence that E1 phenomenal presence, E2 phenomenal character, or E3 subject unity has been explained.
5. Do not infer a physical-to-phenomenal bridge unless the result meets the repository's stated bridge-warrant requirements.
6. Do not promote a claim's evidence tier without the artifacts and checks required by `evidence/evidence-policy.md`.
7. Publish null, failed, ambiguous, and disconfirming outcomes.
8. Do not create a new book chapter as part of this program. Record results in the repository's experiments and evidence structure.

## Immediate execution order

1. Complete V0 inventory.
2. Acquire and pin ds005684; complete V1 behavioral reproduction.
3. Only if V1 and data-access conditions permit, execute V2.
4. Pursue COGITATE EXP2 only after lawful full-data acquisition.
5. Consider new human-subject experiments only after the above audits and formal preregistration.

**Current overall status:** RESEARCH PROGRAM — no phase is marked complete by this document.