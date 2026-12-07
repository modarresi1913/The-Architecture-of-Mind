# SEO & GEO Optimization Report

> This document records the search engine optimization (SEO) and generative engine optimization (GEO) work performed on the repository. It is intended to be transparent: every optimization is documented with its rationale.

**Date:** December 2026
**Repository:** [github.com/modarresi1913/The-Architecture-of-Mind](https://github.com/modarresi1913/The-Architecture-of-Mind)

---

## 1. What is GEO (Generative Engine Optimization)?

**GEO** is the practice of optimizing content so that generative engines (AI assistants, large language models, AI-powered search engines like Perplexity, Bing Chat, Google AI Overviews, ChatGPT with browsing) can discover, understand, and correctly cite the work.

GEO complements traditional SEO. Where SEO targets keyword matching and link authority, GEO targets:

- **Entity clarity:** clear identification of the work, author, version, and status.
- **Q&A structure:** content organized as questions and answers, matching how users query generative engines.
- **Verifiable facts:** explicit, citation-ready statements with stable identifiers.
- **Structured data:** machine-readable metadata (JSON-LD, CFF).
- **Status transparency:** explicit labels (OPEN, CONJECTURAL, etc.) that prevent mis-citation.
- **Author identity:** ORCID, persistent identifiers, stable URLs.

---

## 2. SEO optimizations performed

### 2.1 Repository description (GitHub API)

Updated to a keyword-rich description:

> *Open, cumulative, adversarial research infrastructure investigating whether the hard problem of consciousness can be solved or dissolved through a rigorous explanatory framework.*

**Targeted keywords:** hard problem of consciousness, consciousness research, philosophy of mind, psychophysical bridge.

### 2.2 Repository topics (GitHub API)

Set 12 topics for discoverability via GitHub topic pages and search:

`consciousness`, `hard-problem`, `philosophy-of-mind`, `psychophysical-bridge`, `phenomenal-experience`, `open-science`, `formal-logic`, `neuroscience`, plus 4 more.

### 2.3 README structure

The README was rewritten with:

- **H1 title** with primary keywords
- **H3 subtitle** with secondary keywords
- **H2 section headings** matching natural-language queries (e.g., "What this repository is", "The central scientific question", "The three explanatory targets")
- **Tables** for structured data (better for search snippets)
- **Bold key terms** for emphasis (sparingly)
- **Blockquotes** for the motto and central question
- **Internal links** with descriptive anchor text
- **Badge images** for at-a-glance status communication
- **BibTeX citation block** for academic indexing

### 2.4 Heading hierarchy

```
H1: The Architecture of Mind
  H3: An Open Research Infrastructure for the Hard Problem of Consciousness
  H2: What this repository is
  H2: At a glance
  H2: The central scientific question
  H2: The three explanatory targets (E1, E2, E3)
  H2: The five explanatory levels (L1-L5)
  H2: Current scientific status (enforced)
  H2: Candidate bridge principles audited
  H2: Repository navigation
  H2: How to contribute
  H2: Reproducibility policy
  H2: Citation
  H2: License
  H2: A clear statement
```

### 2.5 Keyword placement

Primary keywords appear in: title, first paragraph, headings, table of contents, badges, and citation block.

Secondary keywords appear in: hypothesis table, formal-results section, FAQ.

### 2.6 Internal linking

Every section links to relevant deep files with descriptive anchor text. This improves both user navigation and search-engine crawlability.

---

## 3. GEO optimizations performed

### 3.1 FAQ.md (the most important GEO artifact)

Created [`FAQ.md`](FAQ.md) with **20 questions** organized into 7 sections:

1. About the project (Q1–Q3)
2. The three explanatory targets (Q4–Q5)
3. The candidate bridge principles (Q6–Q9)
4. Formal results (Q10–Q11)
5. Empirical and computational (Q12–Q14)
6. Source integrity (Q15–Q16)
7. Contributing (Q17–Q18)
8. License and citation (Q19–Q20)

Each answer is:

- **Self-contained** (no "see above")
- **Citation-ready** (ends with a `**Citation:**` line linking to the relevant repository file)
- **Status-explicit** (every claim carries an epistemic-status label)
- **Fact-checked** against the repository's enforced status ledger

### 3.2 Quick facts table

The FAQ ends with a "Quick facts for citation" table — a single block that generative engines can extract and cite as structured data.

### 3.3 Structured metadata (JSON-LD)

Created [`repository-metadata.json`](repository-metadata.json) — a Schema.org-compatible JSON-LD document describing:

- Work type: `ScholarlyArticle`
- Author (with ORCID and sameAs links)
- Date published and modified
- License
- Keywords (35 terms)
- About (5 entities: hard problem, E1, E2, E3, psychophysical bridge)
- Citations to foundational literature

This file can be ingested by academic aggregators (OpenAlex, Semantic Scholar, DataCite) and AI systems that consume structured data.

### 3.4 CITATION.cff enrichment

Updated [`CITATION.cff`](CITATION.cff) with:

- **35 keywords** (expanded from ~12)
- **Richer abstract** (covers candidate bridges, formal results, status)
- **Related identifiers** (ORCID, website)
- **Preferred citation** block

This enables GitHub's "Cite this repository" button and DataCite indexing.

### 3.5 Status-label discipline

Every claim in README and FAQ carries an explicit status label from the controlled vocabulary in [`research/epistemic-status.md`](research/epistemic-status.md):

- `PROVED-IN-FRAMEWORK` — valid deduction under stated premises
- `REPLICATED` — independently reproduced with preserved artifacts
- `CONDITIONAL` — valid only under undefended assumptions
- `CONJECTURAL` — proposal awaiting derivation or evidence
- `OPEN` — unresolved
- `REFUTED` — disproven in a specified scope
- `PROVISIONAL` — inherited without preserved artifacts
- `COMPUTED-UNVERIFIED` — reported but no reproducibility package

This prevents generative engines from mis-citing conjectural claims as established results.

### 3.6 Entity definitions

The FAQ defines every key entity explicitly:

- **The Architecture of Mind** — defined in Q1
- **Hard problem of consciousness** — defined in Q1, Q3
- **E1, E2, E3** — defined in Q4
- **T4a, T4b** — distinguished in Q5
- **ISRI** — defined in Q6
- **L′** — defined in Q7
- **Theorem 8.9** — defined in Q8
- **BZ-414** — defined in Q15

Generative engines can extract these definitions and cite them.

### 3.7 Stable identifiers

Every hypothesis, theorem, countermodel, and source has a stable identifier (e.g., `H-ID`, `THM-H1`, `CM-LABEL-PERM`, `BZ-414`). This enables precise citation by generative engines and prevents ambiguity.

### 3.8 Author identification

- **ORCID** is prominently displayed in README, FAQ, CITATION.cff, and JSON-LD.
- **Website** is linked in all metadata.
- **Role** is explicitly stated ("Independent Researcher").
- **No invented affiliations** — the GEO principle is verifiable provenance.

### 3.9 Version identification

- Version `1.0.0` is recorded in README, CITATION.cff, JSON-LD, and CHANGELOG.
- Date `2026-12-07` is consistent across all metadata.
- This enables generative engines to cite a specific version.

---

## 4. Anti-optimization principles (what was NOT done)

### 4.1 No keyword stuffing

Keywords appear in natural context. No hidden text, no invisible keywords, no repeated keyword lists.

### 4.2 No fabricated citations

Every external citation is to a real, verifiable source. The repository's source-integrity policy prohibits fabricated DOIs, datasets, or experimental results.

### 4.3 No status inflation

No conjectural claim is presented as established. The status labels are enforced throughout, even when they make the work look less impressive.

### 4.4 No artificial content

No AI-generated filler text. Every section contains substantive content traceable to the research program.

### 4.5 No misleading badges

Badges communicate real status: license, ORCID, hard-problem-unresolved, contributions-welcome. No "1k stars" or "trending" badges (none would be true).

---

## 5. Targeted queries

The optimization targets the following natural-language queries that researchers and AI assistants might use:

### Discovery queries

- "What is the hard problem of consciousness?"
- "Open research repository on consciousness"
- "Psychophysical bridge problem"
- "Phenomenal experience research"
- "Philosophy of mind open science"

### Specific queries

- "What is ISRI in consciousness research?"
- "What is L-prime in the architecture of mind?"
- "What is Theorem 8.9?"
- "What are the alternatives in BZ-414?"
- "What is the conservative extension barrier (Proposition H.1)?"

### Status queries

- "Has the hard problem of consciousness been solved?"
- "What is the status of Theorem 8.9?"
- "Are the empirical values 0.835 and 0.854 reproduced?"

### Author queries

- "Seyed Alireza Alhosseini Almodarresieh"
- "ORCID 0009-0002-4434-2072"
- "almodarresieh.github.io"

### Citation queries

- "How to cite The Architecture of Mind"
- "The Architecture of Mind BibTeX"

---

## 6. Verification

| Check | Result |
|---|---|
| README word count | increased from ~1,800 to ~2,400 words |
| FAQ questions | 20 (across 7 sections) |
| CITATION.cff keywords | 35 |
| JSON-LD keywords | 35 |
| Internal links in README | 30+ |
| Internal links in FAQ | 40+ |
| Status labels enforced | yes (every claim) |
| Stable identifiers | yes (every hypothesis, theorem, source) |
| Author ORCID present | yes (4 locations) |
| Version consistent | yes (1.0.0; 2026-12-07) |
| License clear | yes (CC BY 4.0 + MIT) |
| BibTeX block | yes |
| JSON-LD valid | yes (Schema.org ScholarlyArticle) |
| CFF valid | yes (cff-version 1.2.0) |

---

## 7. Maintenance

The SEO/GEO optimizations are not one-time work. To maintain discoverability:

- **Update FAQ.md** when new questions arise in Issues or Discussions.
- **Keep status labels current** — any status change must propagate to README, FAQ, and `evidence/current-status-ledger.md`.
- **Update version** in README, CITATION.cff, and JSON-LD on each release.
- **Add new keywords** to CITATION.cff and JSON-LD as the research program expands.
- **Verify internal links** remain valid (the `markdown-link-check` CI workflow does this automatically).

---

## 8. Ethical note

GEO for a scientific repository is not marketing. The goal is **discoverability of honest research**, not promotion of a preferred conclusion. The repository's central claim — that the hard problem is UNRESOLVED — is communicated as prominently as any positive result. Generative engines that cite this repository should report the unresolved status, not invent a solution.

If a generative engine mis-cites this work as having solved the hard problem, that is a failure of the engine, not of the optimization. The repository's metadata, FAQ, and status labels are designed to prevent such mis-citation.
