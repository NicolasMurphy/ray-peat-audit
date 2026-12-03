---
type: source
source_id: SRC-2075
first_author: Sato
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: unretrievable
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2075: K. Sato, et al.

## Bibliographic Metadata
- **Authors:** K
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Inline citation 'K. Sato, et al., on the calcification of copper-containing paints' in osteoporosis#p18 lacks year, title, and journal and is absent from the article's bibliography. Searches across PubMed and the web found no paper by 'K. Sato' on calcification of copper-containing paints; it appears to be an inline author-name slip by Peat for Heath, Leadbeater & Callow (1996, Biofouling 9(4):317-25) listed in osteoporosis ref 20.

## Dependent Claims
- [[CLM-0604 - iron copper antagonism aging copper loss parkinsons energy]] (`explicitly_cited`, fidelity: `unretrievable`, in [[osteoporosis]]) — Unidentifiable inline citation ('K. Sato, et al.') with no year, title, journal, or bibliography entry; searches in PubMed and web databases returned no matching paper (likely an author-name slip for Heath et al. 1996 in ref 20).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Sato[Author] AND (calcification OR antifouling) AND (paint OR "cuprous oxide")` → Returned only an unrelated 2017 organic chemistry paper (dolastatin 16); no 'K. Sato' paper on calcification of copper-containing paints indexed in PubMed.
- `search_web`: `"K. Sato" "calcification" "copper" paint OR "Sato" "antifouling" "calcification" OR "Sato" "cuprous oxide" calcification` → Web search matched only Peat's own raypeat.com essay and Heath/Leadbeater/Callow (1996); no verifiable paper by K. Sato on calcification of copper-containing paints found.
- `search_web`: `"K. Sato" "calcification" "copper" OR "cuprous oxide" paint Biofouling 1995 OR 1996 OR 1997 OR 1994` → No matching 1994-1997 Biofouling or materials-science paper by K. Sato found.
