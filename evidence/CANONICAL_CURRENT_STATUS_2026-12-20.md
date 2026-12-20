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
| Dataset identity | OpenNeuro ds005684 v1.0.1; source mirror commit and event-file manifest are recorded in the dataset record | v1.0.0 T1w files were reported corrupted upstream; v1.0.1 replaces T1w for all 35 subjects. Current T1w payloads must be version-pinned to v1.0.1. Metadata identity is not analysis validation |
| Event TSV files | 140/140 acquired and audited; per-file hashes and summaries are committed | Event QA is not a reproduction of published behavioral statistics |
| BOLD NIfTI payloads | 140/140 recorded as SHA-256 verified against git-annex keys; 36.20 GiB | Verified on scratch storage; payloads are not committed to this repository; a clean independent rerun of the full acquisition/hash audit is not documented |
| T1w payloads | 35 reported present in the acquisition audit; current source version is v1.0.1 | v1.0.1 contains the upstream replacement T1w files; v1.0.0 T1w payloads are invalidated. Same scratch-storage and independent-rerun limitations |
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
| G2 — Timing provenance | 300-ms physical display, 0-s GLM regressor, 0-s BIDS duration, TR and single 30-volume discard reconciled | **PASS FOR IR1.2 TIMING**; original contrast workbook unavailable |
| G3 — Spatial alignment | All 140 current-snapshot NIfTI headers audited; qform/sform and within-participant run-grid consistency established; any transform validated before use | **BLOCKED — implementation ready, real-payload audit not run** |
| G4 — Fold-local construction | Masking and all feature selection fit inside training folds, or an independently justified anatomical mask is frozen; adversarial leakage tests pass | OPEN |
| G5 — Preprocessing | Full pipeline specified, including motion, slice timing, nuisance regressors, smoothing, normalization, censoring and QC; unavailable tools declared | OPEN |
| G6 — Inference calibration | Exchangeability, permutation unit/count, plus-one p-value, multiplicity family, intervals and synthetic type-I/power calibration fixed | OPEN |
| G7 — Outcome separation | Confirmatory decoding distinguished from exploratory RSA; RSA remains exploratory unless a validated behavioral DSM is available | OPEN |
| G8 — End-to-end tests | Synthetic known-signal, null, timing, affine, leakage, rank/conditioning and reproducibility tests pass | OPEN |
| G9 — Freeze and provenance | Protocol, code, environment, dataset manifest, seeds and analysis configuration hashed and frozen before outcomes | OPEN |
| G10 — Independent check | Clean-checkout rerun or genuinely independent implementation arranged and documented | OPEN |

No IR1.2 primary outcome should be computed, inspected, or reported before the gates are closed and the pre-outcome freeze is recorded.

### G3 implementation update (2026-12-20)

An outcome-blind NIfTI header audit, adversarial synthetic tests, and a GitHub Actions workflow have been added:
- [Geometry audit implementation](../experiments/replication/ds005684_ir1_2_geometry_audit.py)
- [Synthetic geometry tests](../experiments/replication/test_ds005684_ir1_2_geometry_audit.py)
- [Implementation and synthetic verification report](../experiments/replication/results/IR1.2-GEOMETRY-AUDIT-IMPLEMENTATION-2026-12-20.md)
- [GitHub Actions workflow](../.github/workflows/ds005684-ir1.2-geometry-audit.yml)

The current synthetic workflow passed 8/8 adversarial tests in [run 50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897), including within-subject affine, qform/sform, exact session/run inventory, TR-consistency, and pinned dataset-identity checks. The workflow's manual full-payload job remains unexecuted. It checks that within-participant grid mismatches, coded qform/sform disagreement, and incomplete run inventories are detected. This is implementation evidence only; it is not a real-data G3 pass. The full 140-run audit was not run because it requires the pinned BOLD payloads staged on the designated self-hosted runner.

**Methodological correction:** affine equality across participants is not required for participant-level decoding followed by group inference on scalar participant metrics. The relevant direct voxelwise comparison is across runs within each participant, unless a separately validated within-participant transform is used. Do not exclude a participant solely because their affine differs from another participant's. The historical IR1.1 summary's four within-participant inconsistencies remain flags to recheck, not newly confirmed IR1.2 exclusions.

G3 therefore remains **BLOCKED**. No IR1.2 participant inclusion/exclusion decision is newly confirmed, and no primary neural outcome analysis is authorized.


## CI and repository checks

The 2026-12-19 audit recorded failures for Markdown Link Check and CSV Structure Validation on commit `d65b2606c3624568435b04f010021dd51640f9b5`. The precise defects have since been identified and the current checks rerun:
- **CSV Structure Validation #32:** success on current commit `f560187fb8af1989eef1453c5469a590d7ec2004`. The immediate failure on run #31 was an empty CSV record introduced between existing and appended rows; it has been removed. The older 19 December failures were caused by unquoted commas in bracketed dimension arrays in two replication-register fields; those rows are now quoted correctly in the current CSV.
- **Repository Consistency Check #184:** success on current commit `f560187fb8af1989eef1453c5469a590d7ec2004`.
- **Markdown Link Check #109:** success on commit `200ab979f82ed974402ceaa8a83609fb4b276b7b`; the subsequent change to the CSV file did not modify Markdown content.
- **ds005684 acquisition safety tests #114:** in progress at the time of this record update; the preceding run #112 succeeded.
- **PyPhi IIT 4.0 reference benchmark #27:** success on commit `bc5c41700ac8198d524a7016435059361e528cb2`.

The historical failures remain visible in the audit trail; they are not erased. The current CSV and Markdown checks have passed, and repository consistency has passed on the current main commit. Acquisition safety is not to be called green until its current run completes.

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


## IR1.2 geometry report reconciliation — 2026-12-20

The implementation report was corrected on main at commit `331920edd64f9f83783cd0ea299c23d7021f9e23`. The six-test verification reference [50625786393](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625786393) is historical and is superseded by the current eight-test run [50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897), with 8/8 passing.

The following checks completed successfully on the preceding main snapshot `9044965602403d234935e88a67ce53b764695825`: Markdown Link Check [50625863258](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863258), Repository Consistency Check [50625863274](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863274), and ds005684 acquisition safety tests [50625863357](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50625863357). These are prior-snapshot CI results; they are not represented as checks on the documentation-only correction commit.

The full 140-run current-snapshot NIfTI header audit remains NOT RUN. G3 remains BLOCKED, participant inclusion/exclusion is not newly confirmed, and primary neural outcome analysis remains NOT AUTHORIZED. The geometry workflow still requires manual dispatch on the designated self-hosted runner with the pinned v1.0.1 BIDS payloads staged. No such dispatch capability is exposed by the currently available GitHub actions here.


## IR1.2 exact session/run inventory hardening — 2026-12-20

A further code review identified a count-only inventory loophole in the initial geometry audit: four files per participant did not prove that the expected one-run-per-session pairs were present. The audit now requires `ses-01/run-01` through `ses-04/run-04` for each participant and records missing/unexpected pairs. A hostile synthetic fixture with all four run labels incorrectly placed in one session is correctly blocked. The updated geometry workflow [50626215103](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215103) passed **7/7 tests** (log: 7 passed in 0.23s). Acquisition safety [50626215014](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215014) and Repository Consistency [50626215049](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626215049) also passed.

This strengthens inventory validation only. The full 140-run NIfTI payload audit remains NOT RUN; G3 remains BLOCKED; no cohort inclusion/exclusion decision is confirmed and no primary neural outcome analysis is authorized. The workflow's full-payload job was skipped on the push-triggered run as designed; manual dispatch on the designated self-hosted runner with the pinned v1.0.1 payloads is still required.


## IR1.2 dataset-version identity guard — 2026-12-20

The geometry audit now verifies the staged BIDS root's `dataset_description.json` against the exact ds005684 v1.0.1 DOI (`doi:10.18112/openneuro.ds005684.v1.0.1`) and BIDSVersion `1.9.0`, rather than merely checking that the metadata file exists. It scans compressed and uncompressed BOLD NIfTI candidates to prevent silent omission of unexpected `.nii` files. A hostile v1.0.0 metadata fixture is blocked. The updated synthetic suite passed **8/8** in [GitHub Actions run 50626325897](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325897); the job log reports 8 passed in 0.24s. Repository Consistency Check [50626325853](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325853) passed. Acquisition safety tests for the same latest test commit also completed successfully in [run 50626325874](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50626325874).

This metadata guard does not independently prove payload byte provenance against the source commit. The full 140-run current-snapshot NIfTI audit remains NOT RUN; G3 remains BLOCKED; no cohort inclusion/exclusion decision is confirmed and no primary neural outcome analysis is authorized.
