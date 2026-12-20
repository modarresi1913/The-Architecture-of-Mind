# Internal Artifact Audit — 2026-12-20

## Scope and method

This audit covers all **65 internal/recovered artifact records** in `evidence/source-register.csv`. It reconciles each record against the v1.5 integrated master PDF (857 pages; the file-level audit records 857 pages), the separate historical `z.ai2.zip` 947-page consolidation, the v1.8 recovery dossier, the v1.5 chapter-identity/page map, the missing-source report, the source-to-destination comparison report, and current repository files.

The audit is an **identity, presence, content-class, and provenance reconciliation**. It is not a claim that all 65 artifacts have passed a full scientific or mathematical review. A PDF page-map occurrence is a locator, not a chapter boundary or proof of source fidelity. The v1.5 master is a derivative reconstruction; the original Expanded Archive S002 source package and S001–S003 primary PDFs were not present as independently inspectable source files in the supplied corpus. The prior Stage 5 comparison found only three separately recoverable source texts in the v1.5 source folders (BZ-313, BZ-349, BZ-406), with normalized matching-block coverage 79.9%, 89.8%, and 96.0%, respectively; these are triage measures, not verbatim certificates.

## Executive outcome

- 65/65 internal register rows classified.
- No internal record was promoted to fully scientifically verified merely because its text appears in a PDF.
- The previous labels for the grouped ranges were too coarse: BZ-266–BZ-350 is **mixed**, not uniformly missing; BZ-281–BZ-286 is **mixed**; BZ-362–BZ-400 is **mixed unresolved recovery**, not one homogeneous missing artifact.
- BZ-281 has a two-page full chapter in the v1.5 reconstruction; BZ-282 has a one-page newly authored formal supplement. Their presence does not establish recovery of their historical originals.
- BZ-283–BZ-286 and much of BZ-290–BZ-306 appear as an explicitly newly authored integration register/summaries, not as the original full chapter texts. BZ-293, BZ-298, and BZ-301 numerical values are carried forward and not newly rerun; the current repository contains only status stubs for these simulations.
- BZ-307 is a full methodological chapter (v1.5 PDF pp.745–752), but reports no new human data and establishes no phenomenal bridge.
- BZ-248, BZ-252, and BZ-253 are summarized in BZ-263R Chapter 9a (pp.614–616). BZ-248 remains provisional; BZ-252 is a reported code specification, not author-GLM replication; BZ-253 is design-feasibility only, not a fitted neural result.
- BZ-313 and BZ-349 have recovered full transcripts, but matching-block coverage is not verbatim verification.
- BZ-406 is present in the v1.6 addendum and historical 947-page PDF, not the v1.5 857-page master.
- BZ-409–BZ-411 are full theoretical drafts in the historical 947-page consolidation, not established chapters of the v1.5 master; BZ-412 and BZ-413 are complete conversation-recovery reconstructions; BZ-414 is partial; BZ-415 is absent.
- BZ-365/366 are reported in conversation history but their verbatim bodies were not materialized; BZ-367R is partial design material; BZ-393 is cross-reference only; BZ-399 has conflicting retrieval evidence; BZ-400 is partial. None of these is a verified full chapter.

## Important correction: grouped range records

### SRC-BZ266_350
Do not retain a blanket “not located” description. The range includes:
- BZ-281: full reconstructed text.
- BZ-282: newly authored full text.
- BZ-283–BZ-286 and BZ-290–BZ-306: summaries/integration register, not original full chapter texts.
- BZ-307: full methodological chapter.
- BZ-313 and BZ-349: recovered transcripts.
- BZ-350: title/opening only.
The range remains incomplete as a historical source corpus, but is not uniformly empty.

### SRC-BZ281_286
- BZ-281: full text present in v1.5 PDF pp.315–316.
- BZ-282: newly authored one-page formal supplement present at p.242; historical source identity remains unlocated.
- BZ-283–BZ-286: summary-level integration at pp.753–754, not full source texts.
Thus the aggregate status must be mixed.

### SRC-BZ362_400
The v1.8 dossier is explicit that this range contains a mixture of not-retrieved IDs, reported-but-unmaterialized full chapters, partial material, cross-references, and conflicting evidence. Do not treat 39 identifiers as 39 missing complete chapters, nor infer nonexistence from non-retrieval.

## Scientific status locks retained

- BZ-012–BZ-041 and BZ-063 etc. being present in a derivative reconstructed PDF does not make them independently source-verified.
- BZ-014 remains internally recomputed, not independently rerun.
- BZ-048 refutes the attempted exhaustiveness step for unrestricted Theorem 8.9; it does not refute the theorem in all narrowed forms or prove the unrestricted theorem.
- BZ-248 behavioral statistics remain provisional; no raw behavioral/code/output package is available for independent rerun.
- BZ-253 is a design feasibility computation, not neural estimation.
- BZ-293, BZ-298, and BZ-301 remain unverified in source; original code/seeds/outputs are absent.
- BZ-307 is methodological; it does not establish a report-free phenomenal calibration target.
- BZ-406 proposes an empirical discriminability standard; it was not executed as a completed validation.
- BZ-409/410 tests remain proposed, not executed; BZ-411 is conditional; BZ-412/413 do not establish an identity warrant; BZ-414 is incomplete.
- E1, E2, E3 and the hard problem remain unresolved.

## T6 / BZ-022V.2: newly surfaced proof-text audit

The v1.5 PDF contains the complete proof text in BZ-045 Appendix G (PDF pp.16–17; source BZ-044 pp.60–62). The repository's standalone T6 file had only a stub and incorrectly said the proof was not supplied. The proof uses a bounded-degree **threshold-Hanf equivalence** argument, not merely the exact-multiplicity version of Hanf locality. The appropriate reference is Libkin (2004), *Elements of Finite Model Theory*, Chapter 4, §4.5, Theorem 4.24, pp.58–59. The theorem supplies a radius and threshold for each fixed FO quantifier rank and degree bound. The proof's two colored functional digraphs have Gaifman degree at most three; their rooted neighborhood-type counts are either equal (the chain neighborhoods) or exceed the selected threshold in both structures. The property R differs because one structure has a mixed-observation directed cycle and the other does not.

**Audit disposition:** the proof is now repository-visible and its strategy is consistent with the cited threshold-Hanf theorem under the stated finite relational encoding. A pure-Python regression script constructs the pair and checks rooted colored directed-neighborhood multiplicities over 24 finite parameter cases; the dedicated CI run passed (GitHub Actions run [50621549331](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50621549331)). This is a conditional finite-model-theoretic result, not a theorem about consciousness. Independent formal review remains desirable; no phenomenal inference follows.

## Files and references

- Machine-readable 65-row audit: `internal-artifact-audit.csv`.
- Canonical chapter map: `chapter_identifier_page_map.csv` (its note warns that page occurrences are raw identifier mentions, not verified chapter boundaries).
- Stage 1 register audit: 364 master-register rows; 94 missing-source records; 372 status-ledger rows are explicitly not claim extraction.
- Stage 3 identity/presence audit: 250 mapped rows, 114 unmapped; classifications are archival, not scientific.
- Stage 5 source/destination audit: only BZ-313, BZ-349, and BZ-406 had recoverable standalone source texts in the supplied v1.5 source folders; original source PDFs S001–S003 absent.
- v1.8 recovery dossier: BZ-362–BZ-408 statuses distinguish full text reported, partial, summaries, cross-reference, stub, and not retrieved.

## Final verdict

**PASS for a 65/65 internal artifact identity/presence/content-class reconciliation. NOT PASS for a complete scientific audit of all 65.** The source corpus remains incomplete, several artifacts are derivative or summary-only, and claim-level support is not established merely by archival presence. No book files were changed.
