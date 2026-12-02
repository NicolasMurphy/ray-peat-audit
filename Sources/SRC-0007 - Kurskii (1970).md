---
type: source
source_id: SRC-0007
first_author: Kurskii
year: 1970
journal_or_venue: "Ukrains'kyi biokhimichnyi zhurnal"
source_type: journal_article
doi: null
pmid: 4324481
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4324481/"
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

# SRC-0007: Kurskii (1970). [Effect of serotonin and calcium on separate components of respiratory chain of mitochondria in some rabbit tissues]. Ukrains'kyi biokhimichnyi zhurnal.

## Bibliographic Metadata
- **Authors:** Kurskii MD, Tugai VA, Fedoriv AN
- **Year:** `1970` | **Venue:** Ukrains'kyi biokhimichnyi zhurnal
- **Identifiers:** PMID `4324481` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4324481/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** Russian/Eastern European / Soviet/Eastern European journal
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in MEDLINE/PubMed (PMID 4324481) and OpenAlex as a 1970 Ukrainian-language article in Ukrains'kyi Biokhimichnyi Zhurnal (42(5):584-588) by Kurskii MD, Tugai VA, and Fedoriv AN, titled '[Effect of serotonin and calcium on separate components of respiratory chain of mitochondria in some rabbit tissues]', with MeSH terms including Rabbits, Brain, Liver/Muscle Mitochondria, Uterus, Electron Transport Complex IV, Succinate Dehydrogenase, NAD, and Serotonin. No abstract is available in PubMed or OpenAlex, and searches across Palladin Institute archives, CyberLeninka, and web databases yielded only bibliographic references without retrievable abstract or full text. Direction and magnitude of reported effects cannot be verified.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[serotonin-depression-aggression]]) — Only MEDLINE bibliographic metadata and MeSH terms (PMID 4324481) exist; neither an abstract nor digitized full text of this 1970 Ukrainian paper could be retrieved across PubMed, OpenAlex, biochemistry.org.ua, CyberLeninka, or web archives.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #7): Kurskii MD; Tugai VA; Fedoriv AN. [Effect of serotonin and calcium on separate components of respiratory chain of mitochondria in some rabbit tissues]. Ukrainskii Biokhimicheskii Zhurnal, 1970, 42(5):584-8.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4324481` → Confirmed PMID 4324481 metadata and MeSH terms; abstract is null, DOI is null.
- `OpenAlex API`: `https://api.openalex.org/works/pmid:4324481` → Metadata only; is_oa=false, has_abs=false, no DOI or PDF link.
- `search_web`: `"Kurskii" "Tugai" "1970" "584" serotonin calcium mitochondria "Ukrainskii Biokhimicheskii Zhurnal" OR "Український біохімічний журнал"` → Only bibliographic citation matches; no digitized abstract or full text available online.
- `search_web`: `site:biochemistry.org.ua "Тугай" OR "Курський" 1973 OR 1970 серотонін мітохондрій` → Confirmed Palladin Institute authors and research group, but no digitized 1970 journal issue or abstract retrievable.
