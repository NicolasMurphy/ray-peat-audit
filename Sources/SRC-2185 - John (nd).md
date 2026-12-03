---
type: source
source_id: SRC-2185
first_author: John
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1096/fasebj.10.5.8621066
pmid: 8621066
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8621066/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2185: John Gofman

## Bibliographic Metadata
- **Authors:** John
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `8621066` | DOI `10.1096/fasebj.10.5.8621066` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8621066/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unspecific inline citation to John W. Gofman (~50 years after his 1950 lipoprotein work), referring to his 1996 FASEB J historical essay ('Atherosclerotic heart disease and cancer: looking for the smoking guns', PMID 8621066, no PubMed abstract) and his non-peer-reviewed 1999 monograph 'Radiation from Medical Procedures in the Pathogenesis of Cancer and Ischemic Heart Disease' (Committee for Nuclear Responsibility, San Francisco; referenced in Gofman's 2001 Health Phys letter PMID 11204123, no abstract). Secondary records confirm the 1999 monograph correlated U.S. census-division physician density with cancer and IHD mortality, but neither peer-reviewed abstract nor open full text of the 1999 monograph could be retrieved.

## Dependent Claims
- [[CLM-0792 - medical radiation fallout and environmental toxins drive h]] (`explicitly_cited`, fidelity: `unretrievable`, in [[cholesterol-longevity]]) — Peat gives only an unspecific inline attribution to 'John Gofman' with no bibliography entry; neither Gofman's 1996 FASEB J essay (PMID 8621066) nor his self-published 1999 CNR monograph has a retrievable peer-reviewed abstract or open full text, so direct primary-text fidelity is scored unretrievable per Rule 1.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `(Gofman[au] AND (lipoprotein[ti] OR radiation[ti] OR "heart disease"[ti]))` → Verified Gofman PubMed records including PMID 13316532 (1956), PMID 8621066 (1996 FASEB J, no abstract), and PMID 11204123 (2001 Health Phys letter on his 1999 book, no abstract).
- `search_web`: `"John Gofman" OR "J. W. Gofman" "Radiation from Medical Procedures in the Pathogenesis of Cancer and Ischemic Heart Disease" 1999 OR 1996 "ischemic heart disease" cholesterol` → Confirmed bibliographic metadata of Gofman's 1999 699-page CNR monograph and Health Physics critical reception; full primary monograph text/abstract not indexed in open scholarly databases.
