# Source Audit — 2026-12-20

## Scope and method

This is a **targeted sample audit**, not a full verification of all entries in `source-register.csv`. Twenty-one external records were checked against publisher, author, JSTOR, Springer, PubMed, OpenNeuro, ARC-Cogitate, and GitHub records; nine accessible full-text articles were checked for the limited descriptive claims recorded below. A bibliographic match is not treated as proof that a source supports every claim to which it is linked.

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

These are dataset DOIs, not software-repository DOIs. The source register's previous entry incorrectly combined the BIDS data DOI with a description of a code repository. The row has been corrected, and the raw-data DOI is now a separate record.

- Bibliographic identity: `CONFIRMED` from the official ARC-Cogitate data-bundles page.
- Primary-source access: `METADATA_ONLY`; neither archive was downloaded in this audit.
- Claim support: `NOT_ASSESSED` for the COGITATE decoding claim; the archive has not been downloaded and the decoder has not been rerun.

### SRC-COGITATE-MSP2-REPO — repository scope discrepancy retained

The GitHub repository metadata describes `Cogitate-consortium/cogitate-msp2` as “Cogitate Main Scientific Publication Experiment 2,” and the main tree contains E2-labelled analysis scripts. However, the README still says it contains code for “Main Scientific Paper 1 (MSP1),” names an older paper title, and says the publication DOI and dataset are not yet available. A commit cited in the project replication register (`ff0a7dc601b44495181941f208f09b542924eafb`) exists in this repository, but that does not resolve the README/metadata scope conflict.

- Repository identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY` (repository metadata, README, branch list, and tree listing).
- Claim support: `NOT_ASSESSED`; no code execution or independent analysis review was performed.

### SRC-COGITATE-EXPCODE-REPO — Experiment 2 branches exist, but no execution is claimed

The repository `Cogitate-consortium/cogitate-experiment-code` has branches `Exp2-Source` (commit `8cfa3e3a1a0616e5b1e61800335a4262a5d8b4ba`) and `Exp2-Release` (commit `09f8b206ba0b792a6da7e24553c57e005761ba4e`). The README still describes Experiment 2 branches as upcoming. The release tree contains a Unity release project; the source tree contains the corresponding project assets. This is acquisition/task software, not proof that the COGITATE decoding pipeline has been executed or reproduced.

- Repository identity: `CONFIRMED`.
- Primary-source access: `METADATA_ONLY` (README, branches, and tree listings).
- Claim support: `NOT_ASSESSED`; no source execution or decoder reproduction was performed.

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
