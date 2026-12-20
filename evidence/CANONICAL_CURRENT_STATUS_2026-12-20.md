# Canonical Current Evidence Status — 2026-12-20

**Record ID:** EVIDENCE-STATUS-2026-12-20-001  
**Applies to:** `main`  
**Purpose:** Single dated, superseding status record for the ds005684 evidence track and repository-level validation.  
**Historical policy:** Earlier statements remain in place as historical snapshots. Where they conflict with this record, this record governs current status as of 2026-12-20. It does not retroactively alter what was known or executed on earlier dates.

## Executive status

The repository is an active research and audit infrastructure. It is not a settled or fully independently replicated evidence base. The hard problem of consciousness and E1, E2, and E3 remain unresolved. Infrastructure checks and computational outputs do not establish a physical-to-phenomenal bridge.

## ds005684: acquisition and data provenance

| Item | Current defensible status | Boundary |
|---|---|---|
| Dataset identity | OpenNeuro ds005684 v1.0.1; source mirror commit and event-file manifest are recorded in the dataset record | Metadata identity is not analysis validation |
| Event TSV files | 140/140 acquired and audited; per-file hashes and summaries are committed | Event QA is not a reproduction of published behavioral statistics |
| BOLD NIfTI payloads | 140/140 recorded as SHA-256 verified against git-annex keys; 36.20 GiB | Verified on scratch storage; payloads are not committed to this repository; a clean independent rerun of the full acquisition/hash audit is not documented |
| T1w payloads | 35 reported present in the acquisition audit | Same scratch-storage and independent-rerun limitations |
| Canonical BIDS validation | **BLOCKED** | Custom structural checks and path-pattern checks do not substitute for canonical dataset-level validation |
| BZ-248 behavioral statistics | **PROVISIONAL / NOT EXACTLY REPRODUCED** | Candidate reconstruction differs from target values; original estimand, pair set, aggregation, hue metric, split-half and bootstrap definitions remain unresolved |

## IR1.0 / IR1.1: exact scope of the evidence

IR1.0/IR1.1 is a limited native-space computational reconstruction. It is **not** a reproduction of the original published neural analysis and **not** an independent replication.

IR1.1 decoding is **NULL UNDER THIS PIPELINE**:
- Report mean accuracy: 0.1024; Holm-adjusted p = 0.3127.
- No-Report mean accuracy: 0.0976; Holm-adjusted p = 0.3127.
- Report minus No-Report mean difference: 0.0048; Holm-adjusted p = 0.6714.

These are pipeline-specific null findings only. They do not show that the brain lacks color information, that experience is absent, or that any phenomenal target is solved.

Material deviations and limitations:
1. 50 permutations were executed although the frozen protocol specified 200.
2. One common intersection mask per participant was applied across four runs, rather than applying separate per-run masks as the frozen protocol stated. The common mask was computed using all four runs, including test folds; this is a transductive, label-independent information channel and is not strictly train-fold-only feature construction.
3. Four participants (sub-02, sub-06, sub-13, sub-19) have unresolved cross-run affine/voxel-index correspondence. A common mask does not repair spatial misalignment. Their cross-run decoding estimates remain conditional.
4. The 3.5-second stimulus duration is a hard-coded modeling assumption not established by the dataset event duration or inspected metadata.
5. The pipeline differs from the upstream published preprocessing description: it uses native-space processing and omits elements including motion nuisance regressors and slice-timing correction; it must not be described as a replication of that preprocessing.
6. RSA is exploratory and uses a circular-hue proxy, not the reconstructed behavioral dissimilarity matrix. It has no confirmatory status.

The complete implementation-level findings and test-quality audit are preserved in the IR1.1 methodological audit linked below.

## IR1.2 authorization gates

**The full IR1.2 outcome analysis is not authorized until every gate below is documented as PASS before outcome inspection.**

| Gate | Required preflight evidence | Current status |
|---|---|---|
| G1 — Estimand | One primary estimand, population, unit, contrast, target, exclusions and decision rule frozen | OPEN |
| G2 — Timing provenance | Primary-source task timing recovered; duration and onset conventions justified and cited | OPEN |
| G3 — Spatial alignment | Reference space, registration/resampling, interpolation, coverage, affine QC and exclusion rules specified and tested on synthetic transforms | OPEN |
| G4 — Fold-local construction | Masking and all feature selection fit inside training folds, or an independently justified anatomical mask is frozen; adversarial leakage tests pass | OPEN |
| G5 — Preprocessing | Full pipeline specified, including motion, slice timing, nuisance regressors, smoothing, normalization, censoring and QC; unavailable tools declared | OPEN |
| G6 — Inference calibration | Exchangeability, permutation unit/count, plus-one p-value, multiplicity family, intervals and synthetic type-I/power calibration fixed | OPEN |
| G7 — Outcome separation | Confirmatory decoding distinguished from exploratory RSA; RSA remains exploratory unless a validated behavioral DSM is available | OPEN |
| G8 — End-to-end tests | Synthetic known-signal, null, timing, affine, leakage, rank/conditioning and reproducibility tests pass | OPEN |
| G9 — Freeze and provenance | Protocol, code, environment, dataset manifest, seeds and analysis configuration hashed and frozen before outcomes | OPEN |
| G10 — Independent check | Clean-checkout rerun or genuinely independent implementation arranged and documented | OPEN |

No IR1.2 primary outcome should be computed, inspected, or reported before the gates are closed and the pre-outcome freeze is recorded.

## CI and repository checks

The 2026-12-19 audit recorded failures for Markdown Link Check and CSV Structure Validation on commit `d65b2606c3624568435b04f010021dd51640f9b5`. Later visible GitHub Actions runs on 2026-12-20 show:
- Repository Consistency Check #176: **success**.
- Markdown Link Check #104: **success**.
- ds005684 acquisition safety tests #106: **success**.
- PyPhi IIT 4.0 reference benchmark #27: **success**.

The CSV Structure Validation failure on 2026-12-19 remains part of the historical audit trail. The recent run list inspected for this record did not show a subsequent CSV-validation run, so CSV CI is **NOT YET CERTIFIED GREEN** by a post-audit run. A successful current CSV validation run is required before describing all CI as green.

These checks demonstrate repository/process integrity only. They do not validate the philosophical premises, neural interpretation, or hard-problem solution.

## External review priorities

Independent review should first target:
1. The strongest load-bearing formal result: exact assumptions, domains, quantifiers, proof closure, and countermodel exposure.
2. The source register: primary-source existence, exact bibliographic identity, claim-to-source mapping, and quotations/interpretations checked against originals.
3. The IR1.1 provenance and implementation audit, including whether each stated deviation is correctly reflected in all registers.

Do not label a formal result as unrestrictedly proved when its quantifier domain or assumptions are narrower than the headline claim. Do not treat secondary citations as primary-source verification.

## Canonical references

- [Current status ledger](current-status-ledger.md)
- [Replication status register](replication-status.csv)
- [Dataset record: OpenNeuro ds005684](../experiments/datasets/ds005684.md)
- [IR1.1 methodological audit](../experiments/replication/results/ds005684-independent-reconstruction-ir1_1/ir1.1-methodological-audit.md)
- [Main repository audit, 2026-12-19](../experiments/replication/results/main-repository-audit-2026-12-19.md)
- [Research roadmap](../research/research-roadmap.md)

## Final status

The repository is a promising, open, self-correcting research platform. Its current evidence base still contains unresolved provenance, preprocessing, spatial, inferential, and independent-replication limitations. No empirical result in this record establishes E1, E2, E3, or a physical-to-phenomenal bridge. The hard problem remains **UNRESOLVED**.

**Supersession rule:** All top-level status summaries for ds005684 must link to this record and must not present older statements without an explicit historical/superseded label.
