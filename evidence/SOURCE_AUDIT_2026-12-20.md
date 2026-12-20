# Source Audit — 2026-12-20

## Scope and method

This is a **targeted sample audit**, not a full verification of all entries in `source-register.csv`. Seven external records were checked against publisher or PubMed metadata; two open full-text articles were read at the level needed for the limited descriptive claims recorded below. A bibliographic match is not treated as proof that a source supports every claim to which it is linked.

The source register now separates:
1. bibliographic identity;
2. primary-source access level; and
3. claim-support assessment.

The old `legacy_status_label` column is retained only for provenance. Its historical value `VERIFIED` is not a current verification conclusion. All sources not explicitly discussed below remain `NOT_ASSESSED` in the current dimensions.

## Findings and corrections

### SRC-TSUCHIYA2010 — bibliographic title error corrected

The previous register title, “Recurrent processing and consciousness,” did not match the DOI record. The correct title is **“Is recurrent processing necessary and/or sufficient for consciousness?”**, by Naotsugu Tsuchiya and Jeroen J. A. van Boxtel, *Cognitive Neuroscience* 1(3), 230–231 (2010), DOI 10.1080/17588928.2010.497582.

- Bibliographic identity: `CONFIRMED` against PubMed metadata.
- Primary-source access: `METADATA_ONLY`; the primary full text was not accessed.
- Claim support: `NOT_ASSESSED`; do not use this metadata check as evidence for substantive claims about recurrent processing.

### SRC-ADVERSARIAL2025 — bibliographic and descriptive scope checked

The publisher record confirms the title, journal, volume 642, issue 8066, pages 133–142, publication date 30 April 2025, and DOI 10.1038/s41586-025-08888-1. The article reports an adversarial comparison of IIT and GNWT in 256 participants across fMRI, MEG, and iEEG. The article's reported modality sample sizes are 120, 102, and 34 respectively.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the descriptive record that this was a 256-participant multimodal adversarial comparison. This does not imply that the study validates or refutes every version of either theory.

### SRC-OIZUMI2014 — open full text checked

The PLOS full text confirms the title, authors, journal, volume/issue, article number, date, and DOI. It presents IIT 3.0 as a theory deriving physical postulates from phenomenological axioms.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the limited descriptive claim that this paper presents IIT 3.0.

### SRC-TONONI2016 — metadata and abstract only

The Nature Reviews Neuroscience publisher page and PubMed record agree on the title, authors, journal, volume/issue, pages, date, and DOI. The publisher page identifies the contribution as an Opinion article; the full article text was not accessed in this audit.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `ABSTRACT_OR_METADATA_ONLY`.
- Claim support: `ABSTRACT_LEVEL_ONLY`; do not attribute details beyond the abstract to this check.

### SRC-LAMME2006 and SRC-DEHAENE2011 — metadata and abstract only

Publisher/PubMed records confirm the bibliographic identity and DOI for both entries:
- Lamme (2006), “Towards a true neural stance on consciousness,” *Trends in Cognitive Sciences* 10(11), 494–501, DOI 10.1016/j.tics.2006.09.001.
- Dehaene and Changeux (2011), “Experimental and theoretical approaches to conscious processing,” *Neuron* 70(2), 200–227, DOI 10.1016/j.neuron.2011.03.018.

For both, this audit accessed publisher/PubMed metadata and abstracts, not the complete primary text. Their current claim-support level is therefore `ABSTRACT_LEVEL_ONLY`.

### SRC-LIBKIN2004 — general reference added; T6 not thereby proved

The Springer publisher record confirms Leonid Libkin's *Elements of Finite Model Theory* (2004), DOI 10.1007/978-3-662-07003-1. Chapter 4 is titled “Locality and Winning Games” (pages 45–65). This is a relevant general reference for finite-model-theoretic locality.

However, this does **not** identify the exact bounded-degree Hanf theorem variant used by T6, establish that the T6 structures satisfy its hypotheses, or prove the reduction from the operational cycle property to a first-order definability contradiction. T6 remains **OPEN / NOT AUDITABLE FROM THE REPOSITORY** until those steps are supplied.

## Register policy after this audit

- `CONFIRMED` means bibliographic identity only.
- `FULL_TEXT_ACCESSED` and `ABSTRACT_OR_METADATA_ONLY` report access level, not claim validity.
- `CHECKED_SUPPORTS`, `CHECKED_PARTIAL`, `CHECKED_CONTRADICTS`, and `ABSTRACT_LEVEL_ONLY` report the scope of the claim-support check.
- `NOT_ASSESSED` means no claim of verification is made.
- The legacy label `VERIFIED` must not be used as a substitute for these current fields.

## Remaining work

1. Audit every remaining source row against authoritative bibliographic metadata.
2. For each claim-bearing citation, check the exact cited passage, not merely title/abstract/DOI.
3. For T6, supply the canonical structure definition, the cycle property, the exact Hanf locality theorem statement and hypotheses, and a complete reduction.
4. Keep source identity, source access, and claim support as separate audit dimensions.

## External records consulted

- [PubMed: Tsuchiya & van Boxtel (2010)](https://pubmed.ncbi.nlm.nih.gov/24168345/)
- [Nature: Cogitate Consortium et al. (2025)](https://www.nature.com/articles/s41586-025-08888-1)
- [PLOS: Oizumi, Albantakis & Tononi (2014)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003588)
- [Nature Reviews Neuroscience: Tononi et al. (2016)](https://www.nature.com/articles/nrn.2016.44)
- [PubMed: Lamme (2006)](https://pubmed.ncbi.nlm.nih.gov/16997611/)
- [PubMed: Dehaene & Changeux (2011)](https://pubmed.ncbi.nlm.nih.gov/21521609/)
- [Springer: Libkin, *Elements of Finite Model Theory* (2004)](https://link.springer.com/book/10.1007/978-3-662-07003-1)
