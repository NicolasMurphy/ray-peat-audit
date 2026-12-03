---
type: source
source_id: SRC-0137
first_author: Miller
year: 1977
journal_or_venue: Experimental neurology
source_type: journal_article
doi: 10.1016/0014-4886(77)90052-8
pmid: 408166
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/408166/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0137: Miller (1977). Tryptophan availability: relation to elevated brain serotonin in developmentally protein-malnourished rats. Experimental neurology.

## Bibliographic Metadata
- **Authors:** Miller M, Leahy JP, Stern WC, Morgane PJ, Resnick O
- **Year:** `1977` | **Venue:** Experimental neurology
- **Identifiers:** PMID `408166` | DOI `10.1016/0014-4886(77)90052-8` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/408166/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in MEDLINE/PubMed (PMID 408166) and OpenAlex (DOI 10.1016/0014-4886(77)90052-8): Miller M, Leahy JP, Stern WC, Morgane PJ, Resnick O (1977), 'Tryptophan availability: relation to elevated brain serotonin in developmentally protein-malnourished rats', Experimental Neurology 57(1):142–157. Neither PubMed nor OpenAlex contains an official publisher abstract (closed paywall on ScienceDirect), so primary findings cannot be directly verified from retrieved official text.

## Dependent Claims
- [[CLM-0019 - early life stress malnutrition tryptophan adult serotonin dominance]] (`bibliography_inferred`, fidelity: `pending`, in [[tryptophan-serotonin-aging]])
- [[CLM-0019 - early life stress malnutrition tryptophan adult serotonin dominance]] (`bibliography_inferred`, fidelity: `pending`, in [[ms]])
- [[CLM-0267 - protein deficiency malnutrition inflammation serotonin dominance]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[tryptophan-serotonin-aging]]) — Only bibliographic metadata and title are available via official MEDLINE/OpenAlex/ScienceDirect records (metadata_only; no official abstract or open full text retrieved); while the title indicates elevated brain serotonin in developmentally protein-malnourished rats, the specific data and whether inflammatory state or non-serotonergic tryptophan diversion were examined cannot be directly audited.

## Raw Citations in Peat's Articles
- [[ms]] (ref #35): Exp Neurol 1977 Oct;57(1):142-57. Tryptophan availability: relation to elevated brain serotonin in developmentally protein-malnourished rats. Miller M, Leahy JP, Stern WC, Morgane PJ, Resnick O.
- [[tryptophan-serotonin-aging]] (ref #42): Exp Neurol 1977 Oct;57(1):142-57. Tryptophan availability: relation to elevated brain serotonin in developmentally protein-malnourished rats. Miller M, Leahy JP, Stern WC, Morgane PJ, Resnick O.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 408166` → Confirmed PubMed metadata and DOI 10.1016/0014-4886(77)90052-8; abstract field is empty in MEDLINE.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1016/0014-4886(77)90052-8` → Confirmed closed-access work with no abstract_inverted_index.
- `search_web`: `"Tryptophan availability: relation to elevated brain serotonin" Miller 1977 site:sciencedirect.com` → ScienceDirect listing paywalled with no official open abstract; no verified publisher full text retrieved.
