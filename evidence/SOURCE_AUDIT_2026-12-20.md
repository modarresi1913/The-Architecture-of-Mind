# Source Audit — 2026-12-20

## Scope and method

This audit covers the full external-source subset of `source-register.csv`: all 38 external records were checked for bibliographic identity and assigned an explicit primary-source access level. Thirteen full texts were accessed. Across all 38 external records, claim-support statuses are 12 `CHECKED_SUPPORTS`, one `CHECKED_PARTIAL`, seven `ABSTRACT_LEVEL_ONLY`, and 18 `NOT_ASSESSED`; one full-text-accessed record (Russell 1927) remains `NOT_ASSESSED` for its attached claim. This is not a full claim-by-claim support audit. The 65 internal/recovered records have a separate identity/presence/content-class audit in [INTERNAL_ARTIFACT_AUDIT_2026-12-20.md](INTERNAL_ARTIFACT_AUDIT_2026-12-20.md); that separate audit is not a full scientific claim audit or byte-level source verification. A bibliographic match is not treated as proof that a source supports every claim to which it is linked.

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

### SRC-LIBKIN2004 — full text and exact theorem checked for T6

The author-hosted full text of Libkin's *Elements of Finite Model Theory* (2004), DOI 10.1007/978-3-662-07003-1, was accessed. Chapter 4, §4.5, Theorem 4.24, pp.58–59, gives the bounded-degree threshold-equivalence result used by T6. The proof text in the v1.5 PDF was inspected; its finite relational encoding has Gaifman degree at most three, and its neighborhood-type counts are equal or both above the selected threshold. The complete proof is now repository-visible in `research/proofs-and-propositions/BZ-022V.2-definability.md`, with a finite-grid regression verifier.

T6 is therefore now **PROVED-IN-FRAMEWORK, conditional on Theorem 4.24**. The regression checks a finite parameter grid and is not independent formal verification. The result is a finite-model-theoretic expressibility limit, not a result about consciousness.


### SRC-CHALMERS1995 — author-hosted full text checked

The author-hosted paper confirms the title, author, journal, volume/issue, and pages (*Journal of Consciousness Studies* 2(3), 200–219, 1995). The full text was checked for the paper's distinction between the hard problem and more tractable problems.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the limited historical/conceptual description of Chalmers's formulation of the hard problem.

### SRC-LEVINE1983 — DOI added and metadata corrected

Wiley's publisher record confirms Joseph Levine's “Materialism and Qualia: The Explanatory Gap,” *Pacific Philosophical Quarterly* 64(4), 354–361 (1983), DOI 10.1111/j.1468-0114.1983.tb00207.x. The DOI was absent from the source register.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY`.
- Claim support: `NOT_ASSESSED`; the full article was not read in this audit.

### SRC-LOAR1990 — DOI added

JSTOR's issue contents confirm Brian Loar's “Phenomenal States,” *Philosophical Perspectives* 4 (1990), pages 81–108, DOI 10.2307/2214188. The DOI was absent from the register.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY`.
- Claim support: `NOT_ASSESSED`.

### SRC-PERRY1979 — DOI added and full text checked

The article record and accessible paper confirm John Perry's “The Problem of the Essential Indexical,” *Noûs* 13(1), 3–21 (1979), DOI 10.2307/2214792. The full text was checked for its treatment of first-person indexical belief.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the descriptive claim that the paper argues for the explanatory importance of essential indexicals.

### SRC-TONONI2004 — DOI added and open full text checked

The publisher and PubMed records confirm Giulio Tononi's “An Information Integration Theory of Consciousness,” *BMC Neuroscience* 5, article 42 (2004), DOI 10.1186/1471-2202-5-42. The DOI was absent from the register. The open-access full text was checked for the limited description of the original IIT proposal.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the descriptive claim that the article presents an information-integration theory of consciousness; not for the theory's truth.

### SRC-FRANKISH2016 — second bibliographic title error corrected

The register's previous title, “Illusionism as a problem about phenomenal consciousness,” was incorrect. The correct title is **“Illusionism as a Theory of Consciousness”**, by Keith Frankish, *Journal of Consciousness Studies* 23(11–12), 11–39 (2016). The author's publication list and the publisher's issue contents agree; an author eprint of the full target article was checked. The title correction is substantive because the previous title did not identify the cited article.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the descriptive characterization of Frankish's 2016 target article as a presentation of illusionism.

### SRC-CHALMERS2018 — author-hosted full text checked

The author-hosted full text and institutional bibliographic record confirm “The Meta-Problem of Consciousness,” *Journal of Consciousness Studies* 25(9–10), 6–61 (2018). The full text was checked for the limited description of the meta-problem as explaining why we think consciousness poses a hard problem.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for that descriptive characterization.

### SRC-SHOEMAKER1982 — DOI added

JSTOR's bibliographic record confirms Sydney Shoemaker's “The Inverted Spectrum,” *The Journal of Philosophy* 79(7), 357–381 (1982), DOI 10.2307/2026213. The DOI was absent from the source register.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY`.
- Claim support: `NOT_ASSESSED`; the full article was not checked.

### SRC-IOANNOU2026 — open full text checked

Springer's record confirms Savvas Ioannou's “Monadic Panmentalism, the Hard Problem of Consciousness, and the Ingredient Problem,” *Synthese* 208, article 41 (2026), DOI 10.1007/s11229-026-05697-5. The open-access full text was checked for the limited descriptive claim that the paper proposes monadic panmentalism as a response to the hard problem and ingredient problem.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for the paper's stated proposal, not for its success or truth.


### SRC-HIRAO2025 — dataset paper checked against the current data mirror

The full *Scientific Data* article, “A neuroimaging dataset during sequential color qualia similarity judgments with and without reports” (DOI 10.1038/s41597-025-04511-0), reports 35 participants and four sessions, and cites the original OpenNeuro dataset DOI v1.0.0. The current OpenNeuro mirror has advanced to v1.0.1.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `FULL_TEXT_ACCESSED`.
- Claim support: `CHECKED_SUPPORTS` for dataset description and published task/data-collection details; not for any project-specific neural analysis or reanalysis.

### SRC-OPENNEURO-DS005684 — version and manifest provenance corrected

The OpenNeuro mirror's `dataset_description.json`, `CHANGES`, README, and recursive Git tree were checked. The initial v1.0.0 upload is dated 2024-12-03. Version v1.0.1 (2026-04-14) replaces T1w images for all 35 subjects because the earlier files were corrupted. The current mirror README reports 35 subjects, four sessions, 635 files, and 36.5 GB. The pinned tree contains 140 BOLD NIfTI entries, 35 T1w NIfTI entries, and 140 events TSV entries; NIfTI tree entries are git-annex/DataLad pointers, not proof of local payload presence.

- Bibliographic identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY` (dataset metadata, change log, README, and tree inventory; this audit did not download all imaging payloads).
- Claim support: `CHECKED_PARTIAL` for the dataset identity, 35 participants, four BIDS sessions, and file inventory.
- **Critical version rule:** do not use v1.0.0 T1w payloads. The current project acquisition record pins v1.0.1; the 35 T1w files must be version-ID pinned to v1.0.1. The published 2025 data paper cites v1.0.0 because that was the version available at publication.

### SRC-ARC-COGITATE and SRC-COGITATE-FMRI-RAW2026 — data DOIs separated from code

The ARC-Cogitate data-bundles page identifies:
- DOI 10.17617/1.nnma-zh62 as the Experiment 2 fMRI BIDS data bundle (sample and all-data access).
- DOI 10.17617/1.2hd2-sa80 as the Experiment 2 raw fMRI + behavior + eye-tracking bundle.

These are dataset DOIs, not software-repository DOIs. The source register's previous entry incorrectly combined the BIDS data DOI with a description of a code repository. The row has been corrected, and the raw-data DOI is now a separate record. The same official page also lists Experiment 2 MEEG BIDS data DOI 10.17617/1.3xq4-kr38 (32 GB sample; 794 GB all data) and MEEG raw data DOI 10.17617/1.9hss-a260 (891 GB all data); both are now separate metadata-only records.

- Bibliographic identity: `CONFIRMED` from the official ARC-Cogitate data-bundles page.
- Primary-source access: `METADATA_ONLY`; neither archive was downloaded in this audit.
- Claim support: `NOT_ASSESSED` for the COGITATE decoding claim; the archive has not been downloaded and the decoder has not been rerun.

### SRC-COGITATE-MSP2-REPO — repository scope discrepancy retained

The GitHub repository metadata describes `Cogitate-consortium/cogitate-msp2` as “Cogitate Main Scientific Publication Experiment 2,” and the main tree at commit `a0137e6e7da267697393b195fdfbbeddf640bea4` contains E2-labelled analysis scripts. However, the README still says it contains code for “Main Scientific Paper 1 (MSP1),” names an older paper title, and says the publication DOI and dataset are not yet available. A commit cited in the project replication register (`ff0a7dc601b44495181941f208f09b542924eafb`) exists in this repository, but that does not resolve the README/metadata scope conflict.

- Repository identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY` (repository metadata, README, branch list, and tree listing).
- Claim support: `NOT_ASSESSED`; no code execution or independent analysis review was performed.

### SRC-COGITATE-EXPCODE-REPO — Experiment 2 branches exist, but no execution is claimed

The repository `Cogitate-consortium/cogitate-experiment-code` has branches `Exp2-Source` (commit `8cfa3e3a1a0616e5b1e61800335a4262a5d8b4ba`) and `Exp2-Release` (commit `09f8b206ba0b792a6da7e24553c57e005761ba4e`). The README still describes Experiment 2 branches as upcoming. The release tree contains a Unity release project; the source tree contains the corresponding project assets. This is acquisition/task software, not proof that the COGITATE decoding pipeline has been executed or reproduced.

- Repository identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY` (README, branches, and tree listings).
- Claim support: `NOT_ASSESSED`; no source execution or decoder reproduction was performed.


### Remaining external sources: metadata and access-level audit

The following records complete the bibliographic identity review of the external-source subset. Their bibliographic identities are confirmed; access levels and claim-support scope are stated individually.

- **SRC-CHALMERS1996:** *The Conscious Mind: In Search of a Fundamental Theory* (Oxford University Press, 1996). Author bibliographic page and Google Books metadata checked; `METADATA_ONLY`; claim support `NOT_ASSESSED`.
- **SRC-PAPINEAU2002:** *Thinking about Consciousness* (Oxford University Press, 2002), DOI 10.1093/0199243824.001.0001. Oxford Academic metadata/abstract checked; `ABSTRACT_OR_METADATA_ONLY`; support `ABSTRACT_LEVEL_ONLY`.
- **SRC-KRIPKE1980:** *Naming and Necessity* (Harvard University Press, 1980). Google Books and library catalogue metadata checked; `METADATA_ONLY`; support `NOT_ASSESSED`.
- **SRC-GOFF2017:** *Consciousness and Fundamental Reality* (Oxford University Press, 2017), DOI 10.1093/oso/9780190677015.001.0001. Oxford Academic metadata/abstract checked; `ABSTRACT_OR_METADATA_ONLY`; support `ABSTRACT_LEVEL_ONLY`.
- **SRC-RUSSELL1927:** *The Analysis of Matter* (1927). Project Gutenberg full-text edition and original title page checked; `FULL_TEXT_ACCESSED`; claim support remains `NOT_ASSESSED` because no specific attached passage was audited.
- **SRC-BAARS1988:** *A Cognitive Theory of Consciousness* (Cambridge University Press, 1988). Author bibliography and national-library/Google Books metadata checked; `METADATA_ONLY`; support `NOT_ASSESSED`.
- **SRC-KIM1998:** *Mind in a Physical World: An Essay on the Mind-Body Problem and Mental Causation* (MIT Press, 1998). MIT Press publisher metadata checked; `METADATA_ONLY`; support `NOT_ASSESSED`.
- **SRC-LEWIS1966:** “An Argument for the Identity Theory,” *The Journal of Philosophy* 63(1), 17–25 (1966), DOI 10.2307/2024524. JSTOR issue contents and accessible full-text scan checked; `FULL_TEXT_ACCESSED`; support `CHECKED_SUPPORTS` for the descriptive identity-theory claim.
- **SRC-BLOCK1995:** “On a Confusion about a Function of Consciousness,” *Behavioral and Brain Sciences* 18(2), 227–247 (1995), DOI 10.1017/S0140525X00038188. Cambridge publisher metadata/abstract checked; `ABSTRACT_OR_METADATA_ONLY`; support `ABSTRACT_LEVEL_ONLY`.
- **SRC-FINE1994:** “Essence and Modality: The Second Philosophical Perspectives Lecture,” *Philosophical Perspectives* 8, 1–16 (1994), DOI 10.2307/2214160. JSTOR issue contents checked; `METADATA_ONLY`; support `NOT_ASSESSED`.
- **SRC-LEWIS1986:** *On the Plurality of Worlds* (Blackwell, 1986). WorldCat, OBNB, and Open Library metadata checked; `METADATA_ONLY`; support `NOT_ASSESSED`.
- **SRC-SHOEMAKER2007:** *Physical Realization* (Oxford University Press, 2007), DOI 10.1093/acprof:oso/9780199214396.001.0001. Oxford Academic metadata/abstract checked; `ABSTRACT_OR_METADATA_ONLY`; support `ABSTRACT_LEVEL_ONLY`.
- **SRC-BAKER2000:** *Persons and Bodies: A Constitution View* (Cambridge University Press, 2000), DOI 10.1017/CBO9781139173124. Cambridge publisher record and front matter checked; `METADATA_ONLY`; support `NOT_ASSESSED`.
- **SRC-LEWIS1988:** “What Experience Teaches,” *Proceedings of the Russellian Society*, University of Sydney, 13, 29–57 (1988). University of Cambridge repository record and paper PDF checked; `FULL_TEXT_ACCESSED`; support `CHECKED_SUPPORTS` for the descriptive claim that Lewis treats knowing what an experience is like as an ability rather than possession of a phenomenal fact.

## Complete external-source identity coverage

The source register contains 103 records: 38 external bibliographic/data/software sources and 65 internal research or project-artifact records. All **38 external records** now have a current bibliographic-identity status and a recorded primary-source access level. Across those 38 records, 13 have accessible full texts, seven are abstract/metadata-only, and 18 are metadata-only. Claim-support assessment is narrower: 12 are marked `CHECKED_SUPPORTS`, one `CHECKED_PARTIAL`, seven `ABSTRACT_LEVEL_ONLY`, and 18 remain `NOT_ASSESSED`. The latter must not be used as if their attached claims had been checked against the source.

This completes the **bibliographic identity and access-level pass** over the external-source subset. It does not complete claim-by-claim verification. The separate internal-artifact audit completes identity/presence classification for 65/65 internal records, but not scientific claim validation.


## Register policy after this audit

- `CONFIRMED` means bibliographic identity only.
- `FULL_TEXT_ACCESSED` and `ABSTRACT_OR_METADATA_ONLY` report access level, not claim validity.
- `CHECKED_SUPPORTS`, `CHECKED_PARTIAL`, `CHECKED_CONTRADICTS`, and `ABSTRACT_LEVEL_ONLY` report the scope of the claim-support check.
- `NOT_ASSESSED` means no claim of verification is made.
- The legacy label `VERIFIED` must not be used as a substitute for these current fields.

## Remaining work

1. Check the exact cited passage for the 18 external records whose claim-support status remains `NOT_ASSESSED`.
2. For abstract-only records, keep claims strictly within the abstract's scope.
3. Recover the original Expanded Archive S001–S003 source PDFs and compare them byte-for-byte or text-block-by-text-block against the derivative v1.5 reconstruction; the current package does not contain those original source PDFs.
4. Keep source identity, source access, and claim support as separate audit dimensions.

## External records consulted

- [PubMed: Tsuchiya & van Boxtel (2010)](https://pubmed.ncbi.nlm.nih.gov/24168345/)
- [Nature: Cogitate Consortium et al. (2025)](https://www.nature.com/articles/s41586-025-08888-1)
- [PLOS: Oizumi, Albantakis & Tononi (2014)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003588)
- [Nature Reviews Neuroscience: Tononi et al. (2016)](https://www.nature.com/articles/nrn.2016.44)
- [PubMed: Lamme (2006)](https://pubmed.ncbi.nlm.nih.gov/16997611/)
- [PubMed: Dehaene & Changeux (2011)](https://pubmed.ncbi.nlm.nih.gov/21521609/)
- [Springer: Libkin, *Elements of Finite Model Theory* (2004)](https://link.springer.com/book/10.1007/978-3-662-07003-1)
- [Wiley: Levine (1983)](https://onlinelibrary.wiley.com/doi/10.1111/j.1468-0114.1983.tb00207.x)
- [JSTOR: Loar (1990)](https://www.jstor.org/stable/2214188)
- [Perry (1979) article record](https://doi.org/10.2307/2214792)
- [Springer: Tononi (2004)](https://link.springer.com/article/10.1186/1471-2202-5-42)
- [Frankish author publication record (2016)](https://www.keithfrankish.com/publications-by-date/)
- [Frankish publisher issue contents (2016)](https://www.imprint.co.uk/table-of-contents-jcs-vol-23-no-11-12-novemberdecember-2016/)
- [Chalmers (1995) author-hosted paper](https://consc.net/papers/facing.pdf)
- [Chalmers (2018) author-hosted paper](https://consc.net/papers/metaproblem.pdf)
- [JSTOR: Shoemaker (1982)](https://www.jstor.org/stable/2026213)
- [Springer: Ioannou (2026)](https://link.springer.com/article/10.1007/s11229-026-05697-5)
- [Scientific Data: Hirao et al. (2025)](https://www.nature.com/articles/s41597-025-04511-0)
- [OpenNeuro ds005684 version history](https://github.com/OpenNeuroDatasets/ds005684/blob/main/CHANGES)
- [OpenNeuro ds005684 dataset metadata](https://github.com/OpenNeuroDatasets/ds005684/blob/main/dataset_description.json)
- [ARC-Cogitate data bundles](https://www.arc-cogitate.com/data-bundles)
- [Cogitate MSP2 repository](https://github.com/Cogitate-consortium/cogitate-msp2)
- [Cogitate experiment-code repository](https://github.com/Cogitate-consortium/cogitate-experiment-code)

- [Chalmers: *The Conscious Mind*](https://consc.net/the-conscious-mind/)
- [Oxford Academic: Papineau, *Thinking about Consciousness*](https://academic.oup.com/book/7574)
- [Google Books: Kripke, *Naming and Necessity*](https://books.google.com/books?id=9vvAlOBfq0kC)
- [Oxford Academic: Goff, *Consciousness and Fundamental Reality*](https://academic.oup.com/book/3834)
- [Project Gutenberg: Russell, *The Analysis of Matter*](https://www.gutenberg.org/ebooks/77427)
- [Bernard Baars: *A Cognitive Theory of Consciousness*](https://bernardbaars.com/books-2/)
- [MIT Press: Kim, *Mind in a Physical World*](https://mitpress.mit.edu/9780262112345/mind-in-a-physical-world/)
- [JSTOR: Lewis (1966)](https://www.jstor.org/stable/2024524)
- [DOI: Block (1995)](https://doi.org/10.1017/S0140525X00038188)
- [JSTOR: Fine (1994)](https://www.jstor.org/stable/2214160)
- [Open Library: Lewis, *On the Plurality of Worlds*](https://openlibrary.org/works/OL17980235W/On_the_plurality_of_worlds)
- [Oxford Academic: Shoemaker, *Physical Realization*](https://academic.oup.com/book/7018)
- [Cambridge Core: Baker, *Persons and Bodies*](https://www.cambridge.org/core/books/persons-and-bodies/37247AC7286CDEA6C82DFF25B1805911)
- [University of Cambridge repository: Lewis (1988), “What Experience Teaches”](https://www.repository.cam.ac.uk/items/17b3b8cc-6d55-4b81-a238-8e396538b1d1)

