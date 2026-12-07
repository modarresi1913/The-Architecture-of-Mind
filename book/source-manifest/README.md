# Source Manifest

This directory holds the manifest of source files used in the current edition of the book.

## Source archives

| Archive | Description | SHA-256 (partial) |
|---|---|---|
| 4.zip | Reconstructed volumes V1–V8 | (recorded in build) |
| 6.zip | BZ-281 + BZ-282, BZ-307, register, synthesis | (recorded in build) |
| Expanded archive (S002) | BZ-012..265, BZ-263R, BZ-313, BZ-349, BZ-350..361 | 7b708c95... |

## Source chapters used

The current edition uses source chapters from the following identifiers:

- BZ-012, BZ-014, BZ-018, BZ-022 (incl. V.2), BZ-023–BZ-041
- BZ-042, BZ-043, BZ-044, BZ-045, BZ-046, BZ-047, BZ-048, BZ-053
- BZ-063, BZ-096, BZ-130, BZ-191, BZ-235, BZ-237, BZ-248, BZ-252, BZ-253
- BZ-260–BZ-263R
- BZ-281–BZ-286 (partial; see source-integrity)
- BZ-282, BZ-293, BZ-298, BZ-301, BZ-307, BZ-313, BZ-349, BZ-350
- BZ-351R–BZ-360 (summary-level)
- BZ-406, BZ-409, BZ-410, BZ-411, BZ-412, BZ-413, BZ-414 (partial; SYNTHESIS in App. G)

## Missing source chapters (not used)

- BZ-266–BZ-350 (block, 76 identifiers) — NOT LOCATED
- BZ-362–BZ-400 (block, 39 identifiers) — NOT LOCATED
- BZ-407 — REPORTED BUT NOT RETRIEVED
- BZ-415 — MISSING FULL TEXT
- BZ-361 — NO RELIABLE CONTENT

See [`../../evidence/source-integrity.md`](../../evidence/source-integrity.md) for the full source-integrity policy.

## Verification

Each source chapter used in the current edition has a verification status in [`../../evidence/source-register.csv`](../../evidence/source-register.csv). The statuses are:

- RECOVERED — full text recovered from original archive.
- CORRECTED — recovered text with documented corrections.
- SUMMARY-ONLY — only a summary is available.
- MISSING — listed but not located.
- SYNTHESIS — new research developed after the recovered text ends.
- RETIRED — withdrawn after audit.
