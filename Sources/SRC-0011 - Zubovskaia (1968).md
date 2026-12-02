---
type: source
source_id: SRC-0011
first_author: Zubovskaia
year: 1968
journal_or_venue: Voprosy meditsinskoi khimii
source_type: journal_article
doi: null
pmid: 4300755
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4300755/"
language: Russian/Eastern European
region_note: Soviet/Eastern European journal
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0011: Zubovskaia (1968). [Effect of serotonin on some pathways of oxidative metabolism in the mitochondria of rabbit heart muscle]. Voprosy meditsinskoi khimii.

## Bibliographic Metadata
- **Authors:** Zubovskaia AM
- **Year:** `1968` | **Venue:** Voprosy meditsinskoi khimii
- **Identifiers:** PMID `4300755` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4300755/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** Russian/Eastern European / Soviet/Eastern European journal
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in MEDLINE/PubMed (PMID 4300755) and OpenAlex as a 1968 Russian-language article in Voprosy Meditsinskoi Khimii (14(2):152-157) by Zubovskaia AM, titled '[Effect of serotonin on some pathways of oxidative metabolism in the mitochondria of rabbit heart muscle]', with MeSH terms including Rabbits, Myocardium, Muscle Mitochondria, Cytochromes, NAD, Oxidative Phosphorylation, Depression, Chemical, and Serotonin. No abstract is present in PubMed or OpenAlex, and searches of Biomeditsinskaya Khimiya / Voprosy Meditsinskoi Khimii archive (pbmc.ibmc.msk.ru), CyberLeninka, eLIBRARY, and Russian dissertation bibliographies confirmed early 1968 print issues are not digitized open-access online. Findings cannot be verified beyond title and MeSH indexing.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[serotonin-depression-aggression]]) — Only MEDLINE metadata and MeSH indexing (PMID 4300755) are available; neither an abstract nor digitized full text of this 1968 Russian paper could be retrieved after checking PubMed, OpenAlex, pbmc.ibmc.msk.ru, CyberLeninka, and web catalogs.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #11): Zubovskaia AM. [Effect of serotonin on some pathways of oxidative metabolism in the mitochondria of rabbit heart muscle]. Voprosy Meditsinskoi Khimii, 1968 Mar-Apr, 14(2):152-7.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4300755` → Confirmed PMID 4300755 metadata and MeSH terms; abstract is null, DOI is null.
- `OpenAlex API`: `https://api.openalex.org/works/pmid:4300755` → Metadata only; is_oa=false, has_abs=false.
- `search_web`: `"Zubovskaia" OR "Зубовская" "1968" serotonin "Voprosy Meditsinskoi Khimii" OR "Вопросы медицинской химии" "152"` → Confirmed Russian bibliographic indexing in library catalogs and dissertation bibliographies; no digitized PDF or abstract online.
- `search_web`: `site:pbmc.ibmc.msk.ru "Медведев" OR "Зубовская" серотонин митохондрий` → 1968 Voprosy Meditsinskoi Khimii issue not digitized online on journal portal or CyberLeninka.
