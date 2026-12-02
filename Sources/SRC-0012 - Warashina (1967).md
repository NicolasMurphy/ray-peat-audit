---
type: source
source_id: SRC-0012
first_author: Warashina
year: 1967
journal_or_venue: "Hoppe-Seyler's Zeitschrift fur physiologische Chemie"
source_type: journal_article
doi: 10.1515/bchm2.1967.348.1.139
pmid: 4226745
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4226745/"
language: ger
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0012: Warashina (1967). [On the effect of serotonin on phosphorylation of rat liver mitochondria]. Hoppe-Seyler's Zeitschrift fur physiologische Chemie.

## Bibliographic Metadata
- **Authors:** Warashina Y
- **Year:** `1967` | **Venue:** Hoppe-Seyler's Zeitschrift fur physiologische Chemie
- **Identifiers:** PMID `4226745` | DOI `10.1515/bchm2.1967.348.1.139` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4226745/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** ger / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in MEDLINE/PubMed (PMID 4226745) and OpenAlex, which resolves DOI 10.1515/bchm2.1967.348.1.139 for Warashina Y (1967), 'Serotoninwirkung auf die oxydative Phosphorylierung: Uber die Wirkung von Serotonin auf die Phosphorylierung bei Rattenlebermitochondrien', Hoppe-Seyler's Zeitschrift fur physiologische Chemie 348(2):139-148 (MeSH: Adenosine Triphosphatases, Glutarates, Liver, Mitochondria, Oxidative Phosphorylation, Oxygen Consumption, Rats, Serotonin). Neither PubMed nor OpenAlex contains an abstract (is_oa=false, has_abs=false), and the De Gruyter publisher archive is paywalled without an accessible abstract. Although a secondary ResearchGate web-search snippet suggested 0.1-1 mM serotonin inhibited alpha-oxoglutarate phosphorylation/oxidation (~25% P/O reduction) in isolated rat liver mitochondria, neither the complete verified publisher abstract nor full text could be directly retrieved; therefore retrieval_status is strictly metadata_only.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[serotonin-depression-aggression]]) — Verified metadata, MeSH terms (PMID 4226745), and DOI (10.1515/bchm2.1967.348.1.139) exist, but neither the complete publisher abstract nor full text of this paywalled 1967 German paper could be directly retrieved from PubMed, OpenAlex, or De Gruyter.
- [[CLM-0061 - serotonin estrogen liver brain energy metabolism]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[serotonin-depression-aggression]]) — Full text and complete verified abstract of Warashina (1967) could not be directly retrieved; title/MeSH indicate only isolated rat liver mitochondria with serotonin (no brain or estrogen data).

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #12): Warashina Y. [On the effect of serotonin on phosphorylation of rat liver mitochondria]. Hoppe-Seylers Zeitschrift fur Physiologische Chemie, 1967 Feb, 348(2):139-48.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4226745` → Confirmed PMID 4226745 metadata and MeSH terms; abstract is null.
- `OpenAlex API`: `https://api.openalex.org/works/pmid:4226745` → Resolved DOI 10.1515/bchm2.1967.348.1.139 and German title; is_oa=false, has_abs=false.
- `search_web`: `site:degruyter.com "Warashina" "1967" "Serotonin" "Rattenlebermitochondrien" 139` → De Gruyter publisher page paywalled with no open abstract; ResearchGate secondary snippet mentioned 10^-4 to 10^-3 M serotonin inhibition with alpha-oxoglutarate, but complete verified abstract/full text unavailable.
- `search_web`: `site:degruyterbrill.com "10.1515/bchm2.1967.348.1.139" OR ("Warashina" "Serotonin" 1967)` → No open abstract or PDF accessible on publisher archive.
