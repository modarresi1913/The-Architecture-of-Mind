# Empirical baseline audit — 2026-12-12

**Audit status:** V0 initial inventory completed; remediation items opened below.  
**Scope:** Repository claim register, replication register, evidence policy, current-status ledger, dataset records, and publicly accessible ds005684 snapshot metadata.  
**No participant-level neural analysis was performed in this audit.**

## 1. Baseline sources inspected

- `evidence/claim-register.csv`
- `evidence/replication-status.csv`
- `evidence/evidence-policy.md`
- `evidence/current-status-ledger.md`
- `evidence/source-register.csv`
- `evidence/source-integrity.md`
- `research/research-roadmap.md`
- `experiments/datasets/ds005684.md`
- `experiments/datasets/COGITATE-EXP2.md`
- `experiments/protocols/ds005684-eight-gate.md`
- `experiments/README.md`

The audit preserved the distinction between formal, computational, empirical, conceptual, and hypothetical claims.

## 2. Material consistency finding: replication-tier misuse

The evidence policy defines **REPLICATED** as an independent rerun by a party other than the original analyst, with preserved artifacts. The current register describes the following as in-edition computations, not independent reruns:

- `CLM-BZ253` / `REP-BZ253`: BIDS event-file design-matrix rank and condition calculation; 140/140 full-rank and median condition number 4.39. The replication row says “computed in this edition,” not independent replication.
- `REP-BZ014`: the row says “script recompute,” without evidence that a different analyst independently reran it.

Accordingly, both BZ-253 and BZ-014 have been demoted from **REPLICATED** to **COMPUTED-UNVERIFIED** pending the required preserved execution package and independent rerun. The replication register and current-status ledger now explicitly record that independent replication has not been demonstrated. These are status corrections, not claims that either numerical result is false.

This is a status correction, not a claim that the numerical result is false.

## 3. ds005684 data availability — corrected understanding

The repository previously stated that participant-level NIfTI files had never been acquired. The public OpenNeuro mirror provides a more precise picture:

- Dataset identifier: `ds005684`.
- Current snapshot described by its dataset metadata: v1.0.1.
- Dataset DOI: `10.18112/openneuro.ds005684.v1.0.1`.
- License field: CC0.
- Public GitHub mirror tree SHA: `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`.
- Mirror tree inventory: 996 entries; 140 `*_events.tsv` files (759,264 bytes in the Git tree); 140 `*_bold.nii.gz` entries.
- The BOLD NIfTI entries in the Git mirror are Git-annex/DataLad pointer entries (mode `120000`), not the imaging payloads. Therefore, the tree listing does **not** prove that the imaging files have been downloaded or locally verified.
- A representative events file and its JSON sidecar were inspected. The sidecar defines `9000` as cursor movement without a submitted response, and `9999` as a No_Report trial with no rating required. These codes must not be collapsed into one generic missing-value category.
- The dataset README states that a 30-second wait precedes stimulus presentation of the first trial in each session. This is a timing fact; it does not, by itself, justify dropping the first trial.
- Dataset CHANGES records v1.0.1 on 2026-04-14 and replacement of T1w images for all 35 subjects due to corruption in the earlier release, plus event/participant metadata-description fixes.

**Implication:** Behavioral event files are publicly discoverable and individually retrievable; full NIfTI payload acquisition and hash verification remain outstanding. The earlier blanket statement “NIfTI never acquired” should be interpreted as “not acquired into this project’s preserved analysis workspace,” not “not publicly available.”

## 4. BZ-248 reproduction blocker

The current repository record gives approximate target values (Spearman 0.835, Pearson 0.854, split-half 0.891), but does not preserve the exact BZ-248 analysis script, full estimand definition, participant/trial inclusion table, or an executable mapping from raw events to those statistics.

The event schema now clarifies two special codes, but that alone does not determine:
- which rows/columns were used to form the compared vectors;
- whether scores were aggregated within participant, color pair, run, or another unit;
- the exact split-half partition and aggregation;
- whether missing/non-response trials were excluded, separately modeled, or handled otherwise;
- the effective N for each statistic.

Therefore, the three target statistics cannot responsibly be recomputed from one sample events file or by guessing the analysis unit. They remain **PROVISIONAL / NOT REPRODUCED** until the original BZ-248 estimand and code path are recovered or independently specified from primary sources.

## 5. Eight-gate protocol readiness

The existing `ds005684-eight-gate.md` is currently only a placeholder. It names an eight-gate program but does not define eight operational gates, pass/fail criteria, or required artifacts. It is not execution-ready. The protocol must be expanded and reviewed before neural analysis begins.

## 6. Other empirical items

- COGITATE EXP2: full-data archive remains recorded as not acquired; no participant-level decoder rerun is documented. Metadata/sample DOI is not full-data acquisition.
- BZ-409 S1–S4, BZ-410 A–D, and BZ-307/BZ-406 EDS remain proposals, not executed studies.
- BZ-293, BZ-298, BZ-301 and the 16×16 computation lack the complete preserved code/seed/output package described by the evidence policy.
- The hard problem targets E1, E2, and E3 remain OPEN. Nothing in this audit changes that status.

## 7. Action register

| ID | Action | Status |
|---|---|---|
| AUD-01 | Reconcile BZ-253 tier with evidence policy | Corrected in this commit |
| AUD-02 | Review BZ-014 “REPLICATED” label against independent-rerun rule | Corrected in this commit |
| AUD-03 | Update ds005684 metadata and availability record | Corrected in this commit |
| AUD-04 | Recover BZ-248 analysis definition/source and identify estimands | Open |
| AUD-05 | Acquire the exact v1.0.1 events snapshot, preserve all file hashes, and run complete behavioral data audit | Open |
| AUD-06 | Acquire NIfTI payloads and verify hashes before any neural analysis | Open |
| AUD-07 | Expand and independently review the eight-gate neural protocol | Open |
| AUD-08 | Acquire COGITATE EXP2 full data under the applicable data-use terms | Open |

## 8. Sources consulted

- OpenNeuro dataset mirror: https://github.com/OpenNeuroDatasets/ds005684
- OpenNeuro v1.0.1 dataset DOI: https://doi.org/10.18112/openneuro.ds005684.v1.0.1
- Dataset paper: https://doi.org/10.1038/s41597-025-04511-0
- OpenNeuro download/version guidance: https://docs.openneuro.org/user-guide/

## 9. Reproducibility boundary

The Git mirror tree SHA and per-file Git blob IDs are inventory identifiers, not SHA-256 hashes of downloaded dataset payloads. No full dataset SHA-256 manifest, local NIfTI acquisition, or complete BZ-248 statistical rerun is claimed here.
