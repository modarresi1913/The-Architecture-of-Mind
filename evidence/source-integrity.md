# Source Integrity Policy

This document records the known limitations of the source corpus and the policies governing the import, labeling, and use of source material.

---

## 1. Source categories

Every imported document must be classified as one of:

| Category | Label | Description |
|---|---|---|
| RECOVERED | `RECOVERED` | Full text recovered from original archive; verbatim or near-verbatim. |
| CORRECTED | `CORRECTED` | Recovered text with documented corrections. |
| SUMMARY-ONLY | `SUMMARY-ONLY` | Only a summary or abstract is available; full text not located. |
| MISSING | `MISSING` | Source listed in inventory but full text not located. |
| SYNTHESIS | `SYNTHESIS` | New research developed after the recovered text ends; not recovered original content. |
| RETIRED | `RETIRED` | Withdrawn after audit; preserved with defect record. |

---

## 2. Known source limitations

The following source limitations are recorded and must be respected:

### BZ-414

- **Status:** Incomplete in the original archive.
- **Implication:** Any new completion must be labelled SYNTHESIS, not recovered original content.
- **Current handling:** A SYNTHESIS completion analysis is delivered in Technical Appendix G (December 2026). It extends the recovered framework with two newly separated alternatives (H4, H5) and addresses eight specific questions. It does not reconstruct missing BZ-414 content.

### BZ-281–BZ-286

- **Status:** Historical original source texts are not located. The v1.5 derivative PDF contains full reconstructed text for BZ-281 and a newly authored one-page formal supplement for BZ-282; BZ-283–BZ-286 appear only as summaries in the v1.5 integration register.
- **Implication:** Do not treat the BZ-281/282 derivative text as byte-verified historical originals; do not promote BZ-283–286 summaries into full chapters.
- **Current handling:** The aggregate source-register row is `MIXED`; see `internal-artifact-audit.csv`.

### BZ-415

- **Status:** Missing full text.
- **Implication:** No content is attributed to BZ-415.

### BZ-350

- **Status:** Available only as a title/opening question.
- **Implication:** Not reconstructed.

### BZ-351R–BZ-360

- **Status:** Available as summaries only.
- **Implication:** Used at summary level; flagged at each use.

### BZ-361

- **Status:** No reliable content.
- **Implication:** Not used.

### BZ-266–BZ-350 (block, 76 identifiers)

- **Status:** Mixed. The v1.5 derivative PDF includes BZ-281/282 text, summaries for BZ-283–286 and BZ-290–306, full BZ-307, recovered BZ-313 and BZ-349 transcripts, and only the title/opening for BZ-350. Most historical full source chapters in this range remain unavailable.
- **Implication:** Do not describe the entire range as uniformly missing, and do not treat summaries as recovered chapters.
- **Current handling:** `MIXED` in the source register; all known exceptions are listed in `internal-artifact-audit.csv`.

### BZ-362–BZ-400 (block, 39 identifiers)

- **Status:** Mixed unresolved recovery. BZ-365/366 are reported in conversation history but verbatim bodies were not materialized; BZ-367R is partial design material; BZ-393 is cross-reference only; BZ-399 has conflicting retrieval evidence; BZ-400 is partial; remaining identifiers were not retrieved.
- **Implication:** Do not treat the entire range as 39 verified missing chapters, and do not infer nonexistence from non-retrieval.
- **Current handling:** `MIXED-RECOVERY` in the source register; see `internal-artifact-audit.csv`.

### BZ-406–BZ-415 recovery notes

- **BZ-406:** Full recovered text is present in the v1.6 addendum and historical 947-page consolidation; it is absent from the v1.5 master. Its proposals are not completed validation.
- **BZ-407:** Only a next-step/title reference was found; full body not retrieved.
- **BZ-409–BZ-411:** Full theoretical drafts are present in the historical 947-page consolidation, not established chapters of the v1.5 master; proposed tests were not executed.
- **BZ-412–BZ-413:** Complete conversation-recovery reconstructions, not primary-source originals.
- **BZ-414:** Partial recovery only; subsequent completion is synthesis, not recovered original text.
- **BZ-415:** No completed chapter text recovered.

### BZ-263R version reconciliation

- **Status:** Three versions exist (112-page BZ-263 PDF, 94-page Rewritten Integrated Edition, BZ-263R corrected revision).
- **Implication:** BZ-263R is a corrected revision of the latter with BZ-260–263 material integrated; not a byte-for-byte repair of the 112-page PDF.
- **Open task:** Reconcile versions; document lineage and disagreements.

---

## 3. Import policy

When importing or referencing source material:

1. **Source identifier.** Provide a BZ ID or other stable identifier.
2. **Provenance.** Record which archive, which version, which page range.
3. **Version and date.** Record if known.
4. **Integrity status.** Use one of the labels in §1.
5. **No redistribution of uncertain-rights files.** If the legal status of an imported file is uncertain, do not redistribute it; only references and metadata are recorded.

---

## 4. Fabrication prohibition

- **Never fabricate** missing source documents.
- **Never reconstruct** unavailable chapters from titles or summaries and present them as recovered original material.
- **Never silently merge** different versions.
- **Never invent** DOIs, citations, experimental results, or participant counts.

---

## 5. Source register

The full source register is at [`source-register.csv`](source-register.csv). The external-source bibliography audit is recorded in [`SOURCE_AUDIT_2026-12-20.md`](SOURCE_AUDIT_2026-12-20.md): all 38 external entries have bibliographic-identity and access-level statuses, while claim-support assessment remains partial. The 65 internal/recovered artifact rows have a separate identity/presence/content-class audit in [`INTERNAL_ARTIFACT_AUDIT_2026-12-20.md`](INTERNAL_ARTIFACT_AUDIT_2026-12-20.md) and [`internal-artifact-audit.csv`](internal-artifact-audit.csv); that is not a full scientific claim audit or byte-level source verification. Each source has three current verification dimensions; `legacy_status_label` is retained only as a historical mixed-status field. It may contain values such as VERIFIED, RECOVERED, SUMMARY-ONLY, or MISSING, and must not be read as a current source-verification verdict.

- `bibliographic_identity_status`: `CONFIRMED`, `MISMATCH`, or `NOT_ASSESSED`; checks author/title/publication/year/DOI against authoritative metadata.
- `primary_source_access_status`: for external sources, `FULL_TEXT_ACCESSED`, `ABSTRACT_OR_METADATA_ONLY`, `METADATA_ONLY`, `NOT_ACCESSED`, or `MISSING`; for internal BZ artifacts, the field records the inspected content class (for example `FULL_TEXT_IN_RECONSTRUCTED_V1_5`, `SUMMARY_ONLY_IN_V1_5`, `RECOVERED_FULL_TRANSCRIPT`, `PARTIAL_RECOVERY_IN_HISTORICAL_947PDF`, `MIXED_RANGE_WITH_PARTIAL_AND_SUMMARY_EXCEPTIONS`, or `NOT_RECOVERED`). These internal labels describe the available derivative/recovery material, not proof that the original primary source was obtained.
- `claim_support_status`: `CHECKED_SUPPORTS`, `CHECKED_PARTIAL`, `CHECKED_CONTRADICTS`, `ABSTRACT_LEVEL_ONLY`, or `NOT_ASSESSED`.

New or migrated rows default to `NOT_ASSESSED` until each dimension is actually checked. A DOI lookup alone does not establish claim support. `ABSTRACT_LEVEL_ONLY` licenses only claims directly supported by the abstract, not details found only in the full text. A row is not fully source-verified unless its identity, access level, and claim-support status are all explicitly assessed at the level required by the attached claim.

---

## 6. Crosswalk

The source-to-destination crosswalk is at [`../evidence/source-register.csv`](source-register.csv) and the project's full crosswalk (mapping source chapters to book destinations) is maintained alongside the book edition.

---

## 7. Recovery protocol

When a missing source is recovered:

1. Update `source-register.csv` with the recovered source.
2. Update the source-integrity entry above (move from MISSING to RECOVERED).
3. Update any hypothesis records, countermodels, or proofs that depend on the recovered source.
4. Record the recovery in `community/decision-log.md`.
5. If the recovered content changes a status label, update `current-status-ledger.md`.

---

## 8. Verification standards

The historical word `VERIFIED` is not a controlled current status. Current verification is reported dimension by dimension:

- Bibliographic identity is `CONFIRMED` only after authoritative metadata checks.
- Primary-source access records whether full text, abstract/metadata, or no primary source was accessed.
- Claim support is assessed against the exact claim, with the access level disclosed.

A source with `NOT_ASSESSED` in any required dimension must not be presented as fully verified. An abstract-only check may support only a claim that is itself stated in the abstract. Bibliographic identity alone does not support a scientific or theoretical claim.
