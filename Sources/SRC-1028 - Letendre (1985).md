---
type: source
source_id: SRC-1028
first_author: Letendre
year: 1985
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0968-0004(85)90159-8
pmid: null
pmcid: null
canonical_url: "https://doi.org/10.1016/0968-0004(85)90159-8"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1028: Letendre (1985). E. E. Letendre, "Importance of iron in the pathogenesis of infection and neoplasm," Trends in Biochemical Sci., April, 1985, 166-168.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1985` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `10.1016/0968-0004(85)90159-8` | PMCID `none`
- **URL:** https://doi.org/10.1016/0968-0004(85)90159-8
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Letendre ED (1985). 'The importance of iron in the pathogenesis of infection and neoplasia.' Trends in Biochemical Sciences 10(4):166-168 (DOI 10.1016/0968-0004(85)90159-8). Bibliographic metadata and DOI confirmed via OpenAlex and scholarly index web search; not indexed in PubMed and Elsevier's 1985 paywalled review has no open-access abstract or full text.

## Dependent Claims
- [[CLM-0590 - excess iron causes cancer heart disease atherosclerosis tr]] (`bibliography_inferred`, fidelity: `pending`, in [[iron-dangers]])
- [[CLM-0591 - iron regulation central immune defense excess iron increas]] (`explicitly_cited`, fidelity: `unretrievable`, in [[iron-dangers]]) — Bibliographic record and DOI (10.1016/0968-0004(85)90159-8) verified via OpenAlex and scholarly web indices, but the 1985 Trends in Biochemical Sciences review is not indexed on PubMed and neither its abstract nor full text is openly retrievable; primary-text citation fidelity is therefore scored unretrievable under strict Rule 1.

## Raw Citations in Peat's Articles
- [[iron-dangers]] (ref #16): E. E. Letendre, "Importance of iron in the pathogenesis of infection and neoplasm," Trends in Biochemical Sci., April, 1985, 166-168.

## Retrieval Search Log
- `pubmed_search.py`: `Letendre[au] AND 1985[dp] AND iron` → Returned only Letendre & Gibbons 1985 BBRC (PMID 3839125) on canadaphore; the 1985 TIBS review is not indexed on PubMed.
- `search_web`: `"Letendre" "Importance of iron in the pathogenesis of infection and neoplasm" "Trends in Biochemical" 1985` → Confirmed bibliographic details (Trends in Biochemical Sciences, April 1985, Vol 10, Issue 4, pp. 166-168) and DOI 10.1016/0968-0004(85)90159-8.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1016/0968-0004(85)90159-8` → Confirmed title 'The importance of iron in the pathogenesis of infection and neoplasia' (1985) with abstract_inverted_index=None (paywalled, metadata only).
