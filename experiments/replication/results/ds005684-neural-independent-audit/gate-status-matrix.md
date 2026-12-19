# Gate Status Matrix — ds005684 Eight-Gate Protocol (CORRECTED)

**Date:** 2026-12-17 (corrects 2026-12-16 version)
**Protocol:** `experiments/protocols/ds005684-eight-gate.md`
**Audit:** `experiments/protocols/ds005684-next-execution-official-bids-and-neural-audit.md`

---

## Correction notice

This matrix corrects the 2026-12-16 version which (a) described `BIDSValidator.is_bids()` path checks as "official BIDS validation" and labeled Gate 3 as PARTIAL_PASS, and (b) described the unverified neural results as "methodologically sound" and "internally consistent." Both claims were unsupported.

---

## Current gate status (evidence-backed, 2026-12-17)

| Gate | Criterion | Status | Evidence |
|------|-----------|--------|----------|
| 1. Snapshot freeze & provenance | Pinned snapshot, complete manifest, verified hashes | **PASS** | ds005684:1.0.1 @ `87ac231e`; 642-file manifest; 140/140 BOLD SHA-256 verified; DOI recorded |
| 2. Payload acquisition | All required payloads present, readable, hash-verified (no pointers) | **PASS** | 140/140 BOLD verified (SHA-256 + size + gzip + NIfTI header + shape); 35 T1w present; 36.20 GiB. See `existing-payload-audit.json` |
| 3. BIDS & metadata validation | Pinned validator, all exceptions preserved | **BLOCKED** | Custom 15/15 structural checks COMPLETED (separate result); path pattern check COMPLETED (PATH_PATTERN_CHECK, not dataset validation); canonical Node.js `bids-validator@1.15.0` BLOCKED (npm timeout); bidsschematools schema validator BLOCKED (API). Gate 3 cannot be PASS until canonical validator runs. |
| 4. Event & trial integrity | All 140 TSVs audited, anomalies resolved or carried | **PASS** | 140/140 events.tsv audited; 22,680 rows; 11,340 pairs; sentinel audit complete; 4,000-ms rule not directly verifiable (carried) |
| 5. Behavioral estimand lock | Explicit executable estimand; reproduction or documented discrepancy | **PARTIAL** | BZ-248 remains PROVISIONAL / NOT REPRODUCED. Candidate reconstruction (Spearman 0.8251) is COMPUTED-UNVERIFIED. Original estimand unresolved. |
| 6. Preprocessing & QC | Pinned, deterministic/seeded, traceable outputs, prespecified QC | **NOT RUN** | No preprocessing pipeline has been executed or verified in this audit. Previous session claims execution but scripts not found. |
| 7. Model & estimand execution | Declared model executes on all eligible data; no post hoc substitution | **NOT RUN** | Previous session's analysis scripts not found. A new independent reconstruction is being built (see below). No neural result is currently verified. |
| 8. Robustness & reproducibility | Full package; independent rerun before REPLICATED label | **NOT RUN** | No REPLICATED label. Independent reproduction BLOCKED until new pipeline completes. |

## Reconciliation of historical status

### December 15 report (historical, unverified)
- Stated BOLD payloads were unavailable → **SUPERSEDED**: 140/140 now verified (Gate 2 PASS)
- Reported 21/21 structural BIDS checks → **SUPERSEDED**: custom checks re-confirmed, but these are NOT official validation
- Reported neural analysis executed → **UNVERIFIED**: summary JSON exists, but scripts not found; results cannot be independently confirmed; no claim of "methodologically sound" or "internally consistent" is justified without the scripts

### December 16 payload-integrity report
- 140/140 SHA-256 verified → **CONFIRMED** (re-audited)
- 15/15 custom BIDS checks → **CONFIRMED** as custom structural checks (NOT official validation)
- Previous neural analysis preserved → **CONFIRMED** as historical summary; scripts still missing

### evidence/replication-status.csv (updated)
- `REP-DS005684-NIFTI`: SUPERSEDED from NOT DONE to 140/140 VERIFIED
- `REP-DS005684-BIDS`: GATE 3 BLOCKED (canonical validator not run; path check is not dataset validation)
- `REP-DS005684-NEURAL`: COMPUTED-UNVERIFIED (scripts missing; new independent reconstruction in progress)

## Categories of evidence in this report

1. **Verified facts:** 140/140 BOLD SHA-256 hashes match git-annex keys; dataset is 36.20 GiB; 35 participants × 4 runs; events audited
2. **Completed computational checks:** custom 15/15 structural BIDS checks; path pattern check (639/644 BIDS-conforming paths)
3. **Independent new analyses:** new neural reconstruction pipeline being built (prespecified protocol, separate from the missing original)
4. **Historical but unverified claims:** the December 15 neural-analysis.json results (A1, A2, A3) — preserved for transparency, NOT treated as verified
5. **Blocked work:** canonical Node.js BIDS validator; recovery of original neural scripts; Gate 3 cannot advance to PASS; Gates 6-8 cannot advance until new pipeline completes

## What must happen before any gate advances

### Gate 3 → PASS
- Run canonical Node.js `bids-validator@1.15.0` on an unrestricted machine
- Preserve full JSON output, warnings, errors, exit code

### Gates 6-8 → PASS
- Complete the new independent neural reconstruction pipeline
- Run it on the verified 140 BOLD files
- Save per-participant results, logs, seeds, environment
- Independent rerun by a different analyst before REPLICATED label

### Gate 5 → PASS
- Recover the exact BZ-248 estimand specification
- Match the original behavioral reconstruction independently

## No consciousness claims

No gate status here advances any claim about phenomenal consciousness, intrinsic qualitative character, or subject unity. The hard problem remains UNRESOLVED. E1/E2/E3 remain OPEN. Theorem 8.9 remains OPEN/NOT PROVED. BZ-248 remains PROVISIONAL / NOT REPRODUCED.
