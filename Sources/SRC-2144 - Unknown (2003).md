---
type: source
source_id: SRC-2144
first_author: Unknown
year: 2003
journal_or_venue: null
source_type: journal_article
doi: 10.2337/diacare.26.8.2482
pmid: 12882895
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/12882895/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2144: Unknown (2003). Diabetes Care August 2003 vol. 26 no. 8 2482-2483. Fenofibrate Monotherapy Induced Rhabdomyolysis. Barker BJ, Goodenough RR, Falko JM.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2003` | **Venue:** Unknown
- **Identifiers:** PMID `12882895` | DOI `10.2337/diacare.26.8.2482` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/12882895/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Barker BJ, Goodenough RR, Falko JM (2003, Diabetes Care 26(8):2482-3; PMID 12882895). Case-report letter titled 'Fenofibrate monotherapy induced rhabdomyolysis' describing a rare single patient (56-year-old woman with type 2 diabetes) who developed rhabdomyolysis 10 days after starting fenofibrate 200 mg/day; no PubMed abstract is indexed.

## Dependent Claims
- [[CLM-0787 - statins and fibrates impair mitochondrial respiration caus]] (`explicitly_cited`, fidelity: `unretrievable`, in [[heart-hormones]]) — PubMed confirms metadata and title (PMID 12882895, a 2-page Diabetes Care case-report letter), but no PubMed abstract or open PMC full text was directly retrieved; moreover, a single case report cannot quantify population rhabdomyolysis incidence or establish impaired glucose oxidation or heart-failure harm.

## Raw Citations in Peat's Articles
- [[heart-hormones]] (ref #4): Diabetes Care August 2003 vol. 26 no. 8 2482-2483. Fenofibrate Monotherapy Induced Rhabdomyolysis. Barker BJ, Goodenough RR, Falko JM.

## Retrieval Search Log
- `pubmed_search.py`: `Barker[au] AND Falko[au] AND 2003[dp] AND rhabdomyolysis` → Verified PubMed metadata for Barker, Goodenough & Falko (2003, Diabetes Care 26:2482-3, PMID 12882895); letter lacks PubMed abstract.
- `search_web`: `"Barker" "Goodenough" "Falko" 2003 "Fenofibrate Monotherapy Induced Rhabdomyolysis" "Diabetes Care"` → Confirmed single-patient case report of fenofibrate monotherapy rhabdomyolysis in a 56-year-old woman with diabetes; full peer-reviewed text not downloaded directly.
