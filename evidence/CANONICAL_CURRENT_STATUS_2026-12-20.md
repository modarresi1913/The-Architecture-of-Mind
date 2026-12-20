# Canonical Current Evidence Status — 2026-12-20

**Record ID:** EVIDENCE-STATUS-2026-12-20-001  
**Applies to:** `main`  
**Purpose:** Single dated, superseding status record for the ds005684 evidence track and repository-level validation.  
**Historical policy:** Earlier statements remain in place as historical snapshots. Where they conflict with this record, this record governs current status as of 2026-12-20. It does not retroactively alter what was known or executed on earlier dates.

## Executive status

The repository is an active research program, not a settled or fully independently replicated evidence base. The hard problem of consciousness and E1, E2, and E3 remain unresolved. Recent work has moved beyond synthetic-only checks: all 140 real BOLD payloads have been retrieved and geometry-audited, the primary geometry cohort is now fixed at n=31, and the task event semantics have been corrected. No neural outcome analysis has yet been run under the corrected model. Infrastructure, design-matrix rank, and data provenance do not establish a physical-to-phenomenal bridge.

## ds005684: acquisition and data provenance

| Item | Current defensible status | Boundary |
|---|---|---|
| Dataset identity | OpenNeuro ds005684 v1.0.1 pinned to source commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`; DOI/BIDSVersion, all 140 BOLD files, 140 event files, and 35 session-01 T1w inputs have provenance records | **PASS FOR PINNED INPUTS**; the original contrast workbook is unavailable, so exact reproduction of the original contrast matrix is not claimed |
| Event TSV files | 140/140 audited; 11,340 Stim/Eval pairs reconciled; source task and preprocessing scripts retrieved and hashed | BIDS `Eval` is the post-evaluation reminder, not the rating-screen onset; one delayed reminder event is retained. Original `regressors.xlsm` contrast workbook is unavailable |
| BOLD NIfTI payloads | 140/140 retrieved and SHA-256 hashed in clean GitHub-hosted jobs; 36.20 GiB; [full-cohort run 50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010) | Per-run hashes and geometry JSON/CSV are now committed under [ds005684 IR1.2 evidence](../experiments/replication/results/ds005684_ir1_2_evidence_2026-12-20/). Raw payloads are not committed to Git |
| T1w payloads | 35/35 session-01 run-01 T1w files retrieved, hashed and header-audited; all are 3-D 176×240×256 at 1-mm isotropic; [T1w provenance report](../experiments/replication/results/IR1.2-T1W-PROVENANCE-2026-12-20.md) | The session-01 selection is an independent, consistent input policy; it is not claimed to reproduce the investigators' undocumented exact T1 selection |
| Canonical BIDS validation | **BLOCKED** | Custom structural checks and path-pattern checks do not substitute for canonical dataset-level validation |
| BZ-248 behavioral statistics | **PROVISIONAL / NOT EXACTLY REPRODUCED** | Candidate reconstruction differs from target values; original estimand, pair set, aggregation, hue metric, split-half and bootstrap definitions remain unresolved |

\n\nThe session-01 T1w provenance audit [50630776866](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630776866) passed 35/35. Its JSON, CSV and SHA-256 manifest are committed under [the evidence directory](../experiments/replication/results/ds005684_ir1_2_evidence_2026-12-20/t1w/). This closes G1 for the pinned BOLD/event/T1w inputs used by the independent reconstruction; it does not close G6 preprocessing or G9 preregistration freeze.

## Superseding task-timing and event-design update — 2026-12-20

The 140-run task-timing reconciliation [50628450981](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628450981) passed: 140/140 event files, 11,340 paired Stim/Eval events, 11,339 nominal reminder offsets, and one delayed reminder retained (sub-15, run-03, pair 28; offset 8.324514 s). BIDS `Eval` is the post-evaluation reminder, not the rating-screen onset. The rating screen starts at inferred Stim+1.3 s; exact response-selection onset is not deposited.

The corrected 56-column condition-level event design was screened in [run 50629824769](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50629824769): 280/280 matrices full rank across 140 runs and two microtime bins, zero rank failures, normalized condition number 114.32–116.35. This is an outcome-blind event-design screen only; six actual motion regressors were not included. See [the corrected design report](../experiments/replication/results/IR1.2-CORRECTED-EVENT-DESIGN-SCREEN-2026-12-20.md) and [the task-timing addendum](../experiments/protocols/ds005684-IR1.2-task-timing-reconciliation-2026-12-20.md).

The SPM12 r7771 + GNU Octave installation and MEX compilation succeeded; the real sub-01 preprocessing job is now running on the pinned BOLD/T1w payloads ([workflow 50630521646](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630521646)). No preprocessing QC pass or neural outcome analysis is claimed yet. IR1.2 remains a design draft and the primary neural run remains unauthorized.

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
| G1 — Dataset/source identity | Pinned v1.0.1 snapshot; immutable BOLD, event/source, and T1w manifests; all declared input hashes verified | **PASS FOR PINNED INPUTS** — BOLD, event/source, and 35 session-01 T1w hashes are committed; exact original contrast workbook unavailable and not claimed |
| G2 — Source/timing | Physical display, GLM impulse duration, BIDS event timing, TR, single discard, and Stim/Eval semantics reconciled | **PASS WITH SEMANTIC CORRECTION**; exact response-selection onset and original contrast workbook unavailable |
| G3 — Geometry | All 140 current-snapshot BOLD headers audited; primary within-participant run-grid cohort fixed | **PASS FOR PRIMARY n=31; FOUR SECONDARY PARTICIPANTS BLOCKED** pending validated resampling |
| G4 — Leakage | Masking and all feature selection fit inside training folds, or an independently justified anatomical mask is frozen; adversarial leakage tests pass | OPEN |
| G5 — GLM design | Corrected 56-column condition-level event design rank/conditioning screened across all 140 runs | OPEN — 280/280 event-only matrices full rank; design-with-motion screen is implemented but awaits the SPM pilot motion files; beta-recovery tests remain pending |
| G6 — Confounds/preprocessing | Motion, slice timing, nuisance regressors, smoothing, normalization, censoring and QC fully specified and validated | OPEN — SPM12 r7771 + Octave setup passes; sub-01 real-data preprocessing is running, QC not yet passed |
| G7 — Statistics/outcome separation | Exchangeability, permutation unit/count, plus-one p-value, multiplicity family, intervals, type-I/power calibration, and confirmatory/exploratory boundaries fixed | OPEN |
| G8 — Software/end-to-end tests | Synthetic known-signal, null, timing, affine, leakage, rank/conditioning and reproducibility tests pass end to end | OPEN — geometry and event-design primitives pass; complete neural pipeline tests remain |
| G9 — Freeze/provenance | Protocol, code, environment, dataset manifest, seeds and analysis configuration hashed and frozen before outcomes | OPEN |
| G10 — Independent check | Clean-checkout rerun or genuinely independent implementation arranged and documented | OPEN |

No IR1.2 primary outcome should be computed, inspected, or reported before the gates are closed and the pre-outcome freeze is recorded.

### G3 implementation and real-payload result (2026-12-20)

The outcome-blind audit implementation and synthetic suite are complete:
- [Geometry audit implementation](../experiments/replication/ds005684_ir1_2_geometry_audit.py)
- [Nine synthetic geometry tests](../experiments/replication/test_ds005684_ir1_2_geometry_audit.py)
- [Implementation report](../experiments/replication/results/IR1.2-GEOMETRY-AUDIT-IMPLEMENTATION-2026-12-20.md)
- [Real-payload cohort report](../experiments/replication/results/IR1.2-REAL-PAYLOAD-GEOMETRY-COHORT-2026-12-20.md)
- [Full-cohort workflow](../.github/workflows/ds005684-full-cohort-geometry.yml)
- [Successful real-payload run 50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010)

All 140 BOLD payloads were retrieved and hashed. The final audit used a 0.01-mm affine tolerance; the earlier 0.0001-mm tolerance falsely flagged sub-12 and sub-35 for sub-micrometre qform/sform rounding. The final result is 31/35 participants passing within-participant run-grid consistency and four blocked (sub-02, sub-06, sub-13, sub-19) for multi-millimetre within-participant affine differences. No critical acquisition, header, or run-inventory failures occurred.

**Methodological correction:** affine equality across participants is not required for participant-level decoding followed by group inference on scalar participant metrics. The relevant direct voxelwise comparison is across runs within each participant, unless a separately validated within-participant transform is used. The four blocked participants remain excluded from direct voxelwise analysis until validated resampling is demonstrated.

G3 is **PASS FOR PRIMARY n=31; FOUR SECONDARY PARTICIPANTS BLOCKED**. This does not authorize neural outcome analysis.


## CI and repository checks

The 2026-12-19 audit recorded failures for Markdown Link Check and CSV Structure Validation on commit `d65b2606c3624568435b04f010021dd51640f9b5`. The precise defects have since been identified and the current checks rerun:
- **CSV Structure Validation #32:** success on current commit `f560187fb8af1989eef1453c5469a590d7ec2004`. The immediate failure on run #31 was an empty CSV record introduced between existing and appended rows; it has been removed. The older 19 December failures were caused by unquoted commas in bracketed dimension arrays in two replication-register fields; those rows are now quoted correctly in the current CSV.
- **Repository Consistency Check #184:** success on current commit `f560187fb8af1989eef1453c5469a590d7ec2004`.
- **Markdown Link Check #109:** success on commit `200ab979f82ed974402ceaa8a83609fb4b276b7b`; the subsequent change to the CSV file did not modify Markdown content.
- **ds005684 acquisition safety tests #114:** in progress at the time of this record update; the preceding run #112 succeeded.
- **PyPhi IIT 4.0 reference benchmark #27:** success on commit `bc5c41700ac8198d524a7016435059361e528cb2`.

The historical failures remain visible in the audit trail; they are not erased. The immediately preceding main revision `fdc1aa28a81ada9b05c24023a2f7fdb644b3467d` passed all three repository checks:
- **Markdown Link Check:** success, run [50631740565](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50631740565).
- **Repository Consistency Check:** success, run [50631740555](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50631740555).
- **ds005684 acquisition safety tests:** success, run [50631740684](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50631740684).

This canonical-status update triggers the next check set; its result must be verified separately.

Additional completed evidence workflows: full BOLD geometry [50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010), corrected event timing/design [50629824769](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50629824769), all-35 T1w provenance [50630776866](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630776866), and evidence persistence [50630982895](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630982895). The SPM12/Octave sub-01 preprocessing pilot [50630521646](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630521646) remains in progress; no preprocessing success is claimed yet.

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


## Formal-claim audit addendum (2026-12-20)

P.10's earlier alleged correction was found to be incomplete: the repository still contained the absorbing-state kernel $p_i=1-\varepsilon+\varepsilon x_j$. That family is now explicitly RETIRED. The adopted finite witness uses $p_1=1/2+\varepsilon(2x_2-1)$ and $p_2=1/2+\varepsilon(2x_1-1)$, with $0<\varepsilon<1/2$ and conditionally independent coordinate updates. Its exact transition matrix, stationary distribution, eigenvalues $1,0,4\varepsilon^2,-2\varepsilon$, absolute spectral gap $1-2\varepsilon$, directed influences $2\varepsilon$, and $J_{\mathrm{cut}}=2\varepsilon$ are recorded in P.10. An executable verifier and dedicated CI workflow have been added. P.13 and P.14 now expose their proofs in the repository; P.14 explicitly bounds coordinate-marginal conditional kernels, not full joint kernels. P.9's scope has been narrowed to model-theoretic non-entailment. The claim register and current-status ledger have been updated.

The P.10 workflow's result must be read from its actual GitHub Actions run; no success is claimed in this addendum. Even a passing run is only an automated mathematical consistency check, not independent replication, empirical validation, or support for the ISRI phenomenal identity. E1, E2, E3 and the hard problem remain unresolved.

## Verification result update

The dedicated P.10 GitHub Actions run completed successfully: [run #4](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50618519646). The job completed its `Verify finite two-bit kernel` step successfully. The related repository consistency check and acquisition-safety test also passed for the same source commit; CSV validation passed for the claim-register update, and Markdown link checks passed for the documentation updates. These are repository/infrastructure and finite-mathematical checks only. They are not independent replication, empirical validation, or evidence that ISRI is a correct theory of phenomenal consciousness.

## ds005684 version-integrity clarification (2026-12-20)

The OpenNeuro mirror's `CHANGES` file states that v1.0.1 (2026-04-14) replaced T1w images for all 35 participants because the earlier files were corrupted. The current dataset record and acquisition register pin v1.0.1. Do not mix v1.0.0 T1w with v1.0.1 BOLD/events, and do not accept a T1w payload unless its source version ID is pinned to v1.0.1. The dataset mirror README describes four BIDS sessions per participant; the file paths carry corresponding `run-01` through `run-04` labels (one run per session). These labels should not be collapsed into a single ambiguous "four runs" metadata field.


## Final formal, source, and provenance audit addendum (2026-12-20)

### Formal claims
- P.10's absorbing-state witness is retired. The symmetric noisy-copy finite witness is recorded with its exact matrix, stationary distribution, eigenvalues, absolute spectral gap, directed influences, and $J_{\mathrm{cut}}=2\varepsilon$. Its executable finite-model verifier passed in [GitHub Actions run #4](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50618519646). This is a mathematical consistency test, not independent replication or phenomenal evidence.
- P.13 cut-direction notation is corrected; $J_{\mathrm{cut}}$ now states finite alphabets, finite vertex set, and finite nonempty intervention family. P.14 explicitly requires a common finite nonempty intervention family and a uniform TV bound on coordinate-marginal conditional kernels.
- H.1 and P.9 now include full repository-visible model-theoretic proofs. They do not establish metaphysical zombie possibility or rule out an independently defended psychophysical bridge.
- T6 / BZ-022V.2 is now **PROVED-IN-FRAMEWORK, conditional on Libkin (2004), Theorem 4.24**. The complete proof text was present in the v1.5 PDF but missing from the repository stub; it is now exposed with the exact threshold-equivalence citation and a finite-grid construction regression. This is a finite-model-theoretic result, not a phenomenal bridge.
- The unrestricted Theorem 8.9 remains **OPEN / NOT PROVED**. BZ-048 refutes an attempted exhaustiveness step, not the theorem itself.
- BZ-014 and BZ-253 are **COMPUTED-UNVERIFIED**, not independently replicated.

### External sources and datasets
- The source register contains 103 records: 38 external bibliographic/data/software sources and 65 internal/recovered research artifacts.
- All 38 external records have current bibliographic-identity and access-level statuses. Thirteen full texts were accessed; 25 are abstract/metadata-only. Claim-support assessment is explicitly narrower: 12 checked-supports, one checked-partial, seven abstract-only, and 18 not assessed.
- The source register corrects the Frankish (2016) and Tsuchiya & van Boxtel (2010) titles, adds missing DOIs, separates source identity/access/support, and distinguishes COGITATE Experiment 2 fMRI BIDS, fMRI raw, MEEG BIDS, MEEG raw, analysis-repository, and acquisition-code sources. No COGITATE archive download or decoder rerun is claimed.
- OpenNeuro ds005684 v1.0.1 is the current pinned source. Its 2026-04-14 change log says T1w images for all 35 participants were replaced because v1.0.0 files were corrupted. Do not use v1.0.0 T1w payloads. The current acquisition record pins v1.0.1. The dataset has four BIDS sessions per participant with corresponding run labels.

### CI snapshot
Current main snapshot at this audit: `ac6378868a251f197b72ad04b48067c27011bcf2`.

- P.10 finite-model verifier: PASS — [run #4](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50618519646).
- CSV Structure Validation: PASS on the latest CSV-bearing commits — [source-register/COGITATE data rows](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50620467388), [claim register](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50620496908), and [replication register](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50620501337).
- Repository Consistency Check: PASS on current main — [run](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50620589058).
- Markdown Link Check: PASS on current main — [run](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50620588895).
- ds005684 acquisition-safety tests: PASS on current main — [run](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50620588925).

These CI results verify code execution for the finite P.10 witness and T6 finite construction regression, plus repository structure, links, CSV shape, and acquisition-safety tests. T6's regression passed in [run 50621549331](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621549331). None of these checks independently verifies every source claim, reproduces the COGITATE decoder, validates IR1.1 independently, or establishes E1, E2, E3, or a physical-to-phenomenal bridge.

No book or chapter files were changed. The hard problem remains **UNRESOLVED**.

## Internal artifact audit and final CI update

All 65 internal/recovered source-register records have now received an identity/presence/content-class/provenance assessment. See [INTERNAL_ARTIFACT_AUDIT_2026-12-20.md](INTERNAL_ARTIFACT_AUDIT_2026-12-20.md) and [internal-artifact-audit.csv](internal-artifact-audit.csv). This is not a full scientific claim audit; missing original source files and summary-only materials remain explicitly limited.

T6 is **PROVED-IN-FRAMEWORK, conditional on Libkin (2004), Theorem 4.24**. Its finite neighborhood construction regression passed [GitHub Actions run 50621549331](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621549331). The current main snapshot passed Repository Consistency [50621686079](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621686079), Markdown Link Check [50621686048](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621686048), and ds005684 acquisition safety [50621686024](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621686024).


## Final repository snapshot — 2026-12-20

Current `main` head at this snapshot: `551186d15fb713f22ea364cbc5e443a5669aecc6`.

- 65/65 internal records are classified in the machine-readable audit. The source register now records content-access classes and corrects the formerly overbroad BZ-266–350, BZ-281–286, and BZ-362–400 range statuses.
- CSV Structure Validation passed for the source register (run [50621901091](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621901091)); the claim register (run [50621601659](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621601659)); and the 65-row internal artifact audit (run [50621664131](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621664131)).
- The current main head passed Repository Consistency (run [50621994068](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621994068)), Markdown Link Check (run [50621994062](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621994062)), and ds005684 acquisition-safety tests (run [50621994093](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621994093)).
- T6's dedicated finite neighborhood-construction regression passed (run [50621549331](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621549331)).

These checks validate repository/process structure and the finite construction regression. They do not constitute full scientific review of all 65 internal artifacts, independent reproduction of BZ-014/BZ-253/BZ-293/BZ-298/BZ-301, COGITATE decoder reproduction, or a phenomenal bridge.

## IR1.2 synthetic preflight update — 2026-12-20

A new outcome-blind synthetic test layer was added for timing/discard primitives, LSS coefficient recovery, run-group separation, training-only mask/scaler behavior, and synthetic signal/null controls. The corrected suite passed 10/10 tests in [GitHub Actions run 50622503306](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622503306); repository consistency [50622503243](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622503243) and acquisition safety [50622503231](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50622503231) also passed.

This closes no full IR1.2 gate. G4 and G8 have only primitive-level synthetic tests; G3 geometry, final G5 design validation, G6 preprocessing, G7 exchangeability/calibration, G9 preregistration freeze and G10 independent review remain open or blocked. G2 timing provenance is now PASS for the primary convention. No participant-level data or neural outcomes were read in this preflight, and no primary outcome analysis is authorized. See [IR1.2 Synthetic Preflight](../experiments/replication/results/IR1.2-SYNTHETIC-PREFLIGHT-2026-12-20.md).


## IR1.2 event/design preflight update — 2026-12-20

The exact pinned OpenNeuro snapshot `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0` was fetched in [GitHub Actions run 50623107673](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50623107673). All 140 event TSVs were audited: 22,680 rows, 11,340 Stim, 11,340 Eval, 5,670 Report Stim and 5,670 No_Report Stim. Every Stim event has BIDS `duration=0`.

An outcome-blind candidate five-column LSS screen evaluated 11,340 designs using an SPM-like impulse HRF, nearest-TR onset rounding, convolution on the original clock and one 30-volume discard. It found zero rank failures and a maximum column-normalized condition number of 3.34677. The complete script, summary, per-run CSV and SHA-256 manifest are preserved by the workflow artifact; the aggregate summary is committed at [event-design-summary.json](../experiments/replication/results/ir1_2_event_design_audit/event-design-summary.json), with the methodological report at [IR1.2 Event Design Audit](../experiments/replication/results/IR1.2-EVENT-DESIGN-AUDIT-2026-12-20.md).

This is only a candidate design-feasibility screen. The primary paper separately establishes a 300-ms physical display and a 0-s original GLM regressor; all TSV Stim durations are 0. G2 timing provenance is now PASS for IR1.2's primary convention. The final nuisance model and participant-level design validation remain incomplete; G5 is only PARTIAL. No BOLD data or neural outcomes were analyzed, and IR1.2 remains unauthorized for primary outcome analysis.


## IR1.2 timing provenance resolution — 2026-12-20

The primary paper (Hirao et al., 2025, *Scientific Data* 12:389, [DOI 10.1038/s41597-025-04511-0](https://doi.org/10.1038/s41597-025-04511-0)) explicitly distinguishes a 300-ms physical target-color display from the original fMRI GLM, whose 40 event regressors each had duration 0 s. The 140-file v1.0.1 event audit independently found all 11,340 Stim TSV rows encoded with duration 0. Upstream acquisition configuration records TR=1 s, 862 volumes and 30 initial volumes discarded; first Stim events occur at approximately 35 s on the original clock.

Therefore **G2 timing provenance is PASS for IR1.2's primary convention**: use zero-duration impulse regressors, preserve original event onsets, convolve on the original run clock, and discard the first 30 BOLD samples exactly once. The former IR1.1 hard-coded 3.5-s duration is retired. The external `regressors.xlsm` contrast workbook is not deposited, so exact reproduction of original contrast definitions remains unavailable; IR1.2 remains an independent reconstruction, not an exact reproduction.

This closes G2 only. G1, G3, G4, final G5 design validation, G6, G7, full-pipeline G8, G9 and G10 remain open/partial. No primary neural outcome analysis is authorized.


> **Historical snapshot note:** The following implementation chronology records intermediate states before the successful full-cohort audit 50628726010. Any statements below that G3 was not yet run or wholly blocked are historical and superseded by the current status above.\n\n## IR1.2 geometry report reconciliation — 2026-12-20

The implementation report was corrected on main at commit `331920edd64f9f83783cd0ea299c23d7021f9e23`. The six-test verification reference [50625786393](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625786393) is historical and is superseded by the current eight-test run [50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897), with 8/8 passing.

The following checks completed successfully on the preceding main snapshot `9044965602403d234935e88a67ce53b764695825`: Markdown Link Check [50625863258](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863258), Repository Consistency Check [50625863274](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863274), and ds005684 acquisition safety tests [50625863357](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863357). These are prior-snapshot CI results; they are not represented as checks on the documentation-only correction commit.

At the time of this intermediate note, the full 140-run audit had not yet run. This historical status was superseded by the hosted full-cohort audit [50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010), which completed the real-payload audit and established G3 PASS for primary n=31. Neural outcome analysis remains NOT AUTHORIZED.


## IR1.2 exact session/run inventory hardening — 2026-12-20

A further code review identified a count-only inventory loophole in the initial geometry audit: four files per participant did not prove that the expected one-run-per-session pairs were present. The audit now requires `ses-01/run-01` through `ses-04/run-04` for each participant and records missing/unexpected pairs. A hostile synthetic fixture with all four run labels incorrectly placed in one session is correctly blocked. The updated geometry workflow [50626215103](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215103) passed **7/7 tests** (log: 7 passed in 0.23s). Acquisition safety [50626215014](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215014) and Repository Consistency [50626215049](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215049) also passed.

This strengthened inventory validation before the full-payload run. The later full-cohort audit [50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010) subsequently audited all 140 real BOLD headers and confirmed the primary n=31 cohort. The four geometry-blocked participants remain excluded from direct voxelwise analysis; no primary neural outcome analysis is authorized.


## IR1.2 dataset-version identity guard — 2026-12-20

The geometry audit now verifies the staged BIDS root's `dataset_description.json` against the exact ds005684 v1.0.1 DOI (`doi:10.18112/openneuro.ds005684.v1.0.1`) and BIDSVersion `1.9.0`, rather than merely checking that the metadata file exists. It scans compressed and uncompressed BOLD NIfTI candidates to prevent silent omission of unexpected `.nii` files. A hostile v1.0.0 metadata fixture is blocked. The updated synthetic suite passed **8/8** in [GitHub Actions run 50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897); the job log reports 8 passed in 0.24s. Repository Consistency Check [50626325853](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325853) passed. Acquisition safety tests for the same latest test commit also completed successfully in [run 50626325874](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325874).

This metadata guard did not independently prove payload byte provenance. The later full-cohort run [50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010) supplied the real payload and SHA-256 evidence; see the current G3 result above. No primary neural outcome analysis is authorized.
