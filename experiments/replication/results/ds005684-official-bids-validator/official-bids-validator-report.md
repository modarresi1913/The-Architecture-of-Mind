# BIDS Validation Report — ds005684 v1.0.1 (CORRECTED)

**Date:** 2026-12-16 (corrected 2026-12-17)
**Dataset:** OpenNeuro ds005684 v1.0.1
**Dataset path:** `/tmp/my-project/ds005684/`
**Protocol:** `experiments/protocols/ds005684-next-execution-official-bids-and-neural-audit.md` Section B

---

## Correction notice

This report corrects the previous version (commit `146165a`) which incorrectly described the `BIDSValidator().is_bids(path)` result as "official BIDS dataset validation." That function only checks BIDS **path/name patterns** — it does NOT validate metadata, JSON sidecars, TSV contents, required files, or cross-file consistency. The previous PARTIAL_PASS label is withdrawn.

---

## Executive summary

| Check | Status | What it actually verifies |
|-------|--------|--------------------------|
| Custom 15/15 structural checks | **COMPLETED (separate result)** | Root files, counts, TR, dims, events structure — but NOT a substitute for the official validator |
| `BIDSValidator.is_bids()` path pattern check | **PATH_PATTERN_CHECK: COMPLETED** | File path/name conforms to BIDS entity naming — NOT dataset-level validity |
| Official Node.js `bids-validator` CLI (canonical) | **BLOCKED** | npm registry timeout; cannot install in this sandbox |
| Official `bidsschematools` schema validator | **BLOCKED** | API requires pre-built regex_schema; could not construct |
| **Gate 3 overall** | **BLOCKED** | Cannot be called PASS or PARTIAL_PASS until the canonical official validator runs successfully |

## What each check actually verifies

### Custom 15/15 structural checks — COMPLETED (separate result, NOT official validation)

These are project-defined structural checks (`ds005684_bids_validation.py`). They verify:
- Root files exist (dataset_description.json, README, CHANGES, participants.tsv)
- BIDSVersion = 1.9.0, License = CC0
- 35 participants = 35 subject directories
- 140 BOLD files, 35 T1w files, 140 events.tsv
- Events 1:1 with BOLD
- All bold.json sidecars are valid JSON with TaskName and RepetitionTime=1.0
- All BOLD dimensions = (70,70,45,862)
- All events.tsv have 162 rows

**These are useful structural checks but are NOT a substitute for the official BIDS Validator.** They do not verify: TSV column schemas, JSON sidecar required fields, cross-file consistency, entity ordering, or BIDS schema compliance.

### BIDSValidator.is_bids() path pattern check — PATH_PATTERN_CHECK: COMPLETED

| Item | Value |
|------|-------|
| Package | bids-validator v1.14.7.post0 (Python pip) |
| Method | `BIDSValidator().is_bids(path)` for all 644 files |
| Total files checked | 644 |
| BIDS-conforming paths | 639 |
| Non-conforming paths | 5 (all expected config files: .bidsignore, .gitattributes, .datalad/config, .acquisition-log.txt, .acquisition-state.json) |
| Truly invalid BIDS paths | 0 |

**What this checks:** Whether a file path matches BIDS entity naming patterns (e.g., `sub-XX/ses-YY/func/sub-XX_ses-YY_task-ZZ_run-W_bold.nii.gz`).

**What this does NOT check:** Metadata content, JSON sidecar fields, TSV column schemas, required file presence, cross-file consistency, NIfTI header validity, or any dataset-level BIDS rule.

**This result is NOT dataset-level BIDS validation and must not be described as such.**

### Official Node.js bids-validator CLI (canonical) — BLOCKED

| Item | Value |
|------|-------|
| Package | bids-validator@1.15.0 (npm) |
| Status | **BLOCKED** — npm registry timeout in sandbox |
| Error | `npm error npx canceled due to missing packages` |
| Installed | No |

**To unblock:** Run on an unrestricted machine:
```bash
npm install -g bids-validator@1.15.0
bids-validator --version
bids-validator --json /tmp/my-project/ds005684 > bids-validator-node-output.json
```

### Official bidsschematools schema validator — BLOCKED

| Item | Value |
|------|-------|
| Package | bidsschematools v2.0.1 (pip) |
| Status | **BLOCKED** — `validate_all()` requires pre-built `regex_schema` |
| Error | `validate_all() missing 1 required positional argument: 'regex_schema'` |

## Gate 3 status

**Gate 3: BLOCKED.**

The custom structural checks and path pattern check are completed and useful, but they do NOT constitute official BIDS validation. The canonical Node.js `bids-validator` CLI must run successfully before Gate 3 can be marked PASS or PARTIAL_PASS. Until then, Gate 3 remains BLOCKED.

## Artifacts

| File | Description |
|------|-------------|
| `official-bids-validator-report.json` | Full machine-readable report (corrected labels) |
| `environment-lock.txt` | Package versions |
| `commands.log` | Exact commands and exit status |
| `validator-stdout.txt` | Captured stdout |
