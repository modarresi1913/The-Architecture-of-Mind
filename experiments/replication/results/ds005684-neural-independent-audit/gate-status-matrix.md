# Gate Status Matrix — ds005684 Eight-Gate Protocol

**Date:** 2026-12-16
**Protocol:** `experiments/protocols/ds005684-eight-gate.md`
**Audit:** `experiments/protocols/ds005684-next-execution-official-bids-and-neural-audit.md`

---

## Current gate status (evidence-backed, 2026-12-16)

| Gate | Criterion | Status | Evidence |
|------|-----------|--------|----------|
| 1. Snapshot freeze & provenance | Pinned snapshot, complete manifest, verified hashes | **PASS** | ds005684:1.0.1 @ `87ac231e`; 642-file manifest; 140/140 BOLD SHA-256 verified; DOI recorded |
| 2. Payload acquisition | All required payloads present, readable, hash-verified (no pointers) | **PASS** | 140/140 BOLD verified (SHA-256 + size + gzip + NIfTI header + shape); 35 T1w present; 36.20 GiB total. See `existing-payload-audit.json` |
| 3. BIDS & metadata validation | Pinned validator, all exceptions preserved | **PARTIAL_PASS** | Custom 15/15 structural checks PASS; official BIDSValidator path-based: 639/644 valid (0 truly invalid); canonical Node.js CLI BLOCKED (npm timeout); bidsschematools schema validator BLOCKED (API). See `official-bids-validator-report.json` |
| 4. Event & trial integrity | All 140 TSVs audited, anomalies resolved or carried | **PASS** | 140/140 events.tsv audited; 22,680 rows; 11,340 pairs; sentinel audit complete; 4,000-ms rule not directly verifiable (carried, not resolved) |
| 5. Behavioral estimand lock | Explicit executable estimand; reproduction or documented discrepancy | **PARTIAL** | BZ-248 remains PROVISIONAL / NOT REPRODUCED. Candidate reconstruction (Spearman 0.8251) is COMPUTED-UNVERIFIED. Original estimand unresolved. |
| 6. Preprocessing & QC | Pinned, deterministic/seeded, traceable outputs, prespecified QC | **UNVERIFIED** | Previous session reports execution with documented deviations, but scripts not found for independent audit |
| 7. Model & estimand execution | Declared model executes on all eligible data; no post hoc substitution | **UNVERIFIED** | Previous session reports A1/A2/A3 execution, but analysis scripts not found. Results are COMPUTED-UNVERIFIED. |
| 8. Robustness & reproducibility | Full package; independent rerun before REPLICATED label | **UNVERIFIED** | Independent reproduction BLOCKED — scripts missing. No REPLICATED label. |

## Reconciliation of historical status

### December 15 report (stale)
- Stated BOLD payloads were unavailable → **SUPERSEDED**: 140/140 now verified (Gate 2 PASS)
- Reported 21/21 structural BIDS checks → **SUPERSEDED**: now 15/15 re-confirmed + official BIDSValidator path-based PASS, canonical CLI still BLOCKED
- Reported neural analysis executed → **QUALIFIED**: summary JSON exists, but scripts not found; results are COMPUTED-UNVERIFIED, not independently reproduced

### December 16 payload-integrity report
- 140/140 SHA-256 verified → **CONFIRMED** (re-audited this session)
- 15/15 custom BIDS checks → **CONFIRMED** (re-run this session)
- Previous neural analysis preserved → **CONFIRMED** but scripts still missing

### evidence/replication-status.csv (updated)
- `REP-DS005684-NIFTI`: updated from "NOT DONE" to "140/140 VERIFIED" with SUPERSEDED note
- `REP-DS005684-BIDS`: new row, GATE 3 PARTIAL_PASS
- `REP-DS005684-NEURAL`: new row, COMPUTED-UNVERIFIED (scripts missing)
- `REP-BZ248-BEHAVIORAL`: unchanged, remains PROVISIONAL

## What must happen before any gate advances

### Gate 3 → full PASS
- Run canonical Node.js `bids-validator@1.15.0` on an unrestricted machine
- Or successfully install and run bidsschematools schema validator

### Gates 6-8 → PASS
- Commit the analysis scripts (`ds005684_neural_analysis.py`, `ds005684_neural_assemble.py`)
- Commit preprocessing outputs and per-subject CSVs
- Perform independent rerun by a different analyst
- Only then can results move from COMPUTED-UNVERIFIED to REPLICATED

### Gate 5 → PASS
- Recover the exact BZ-248 estimand specification
- Match the original behavioral reconstruction independently

## No consciousness claims

No gate status here advances any claim about phenomenal consciousness, intrinsic qualitative character, or subject unity. The hard problem remains UNRESOLVED. E1/E2/E3 remain OPEN. Theorem 8.9 remains OPEN/NOT PROVED. BZ-248 remains PROVISIONAL / NOT REPRODUCED.
