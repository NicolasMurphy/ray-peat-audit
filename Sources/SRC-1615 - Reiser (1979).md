---
type: source
source_id: SRC-1615
first_author: Reiser
year: 1979
journal_or_venue: null
source_type: journal_article
doi: 10.1093/jn/105.1.15
pmid: null
pmcid: null
canonical_url: "https://doi.org/10.1093/jn/105.1.15"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1615: R. Reiser of Texas A & M Univ., 1979

## Bibliographic Metadata
- **Authors:** R
- **Year:** `1979` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `10.1093/jn/105.1.15` | PMCID `none`
- **URL:** https://doi.org/10.1093/jn/105.1.15
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `0` article(s)

## Verified Source Findings
Raymond Reiser (Texas A&M University), 'Fat Has Less Cholesterol Than Lean,' Journal of Nutrition 1975;105(1):15-16 (DOI 10.1093/jn/105.1.15; OpenAlex W2783363097)—misdated as '1979' by Peat (Reiser's actual 1979 papers were rat diet trials in J Nutr 109:98/989 and a milk cholesterol paper in Nutr Rep Int 19:835). Bibliographic metadata is verified via OpenAlex/Oxford Academic, but the 2-page 1975 editorial is not indexed on PubMed and its paywalled full text/abstract is not open-access; secondary scholarly summaries indicate Reiser compared separable animal adipose tissue against lean muscle tissue (finding lean tissue has ~4-6.6x more cholesterol per calorie than pure carcass adipose fat, not comparing milk-fat butter vs. chicken breast).

## Dependent Claims
- [[CLM-0717 - butter safe less fattening supplies vitamins a d hormones]] (`explicitly_cited`, fidelity: `unretrievable`, in [[unsaturated-oils]]) — Peat gave only an inline attribution ('R. Reiser of Texas A & M Univ., 1979') with a 4-year date error for Reiser's 1975 Journal of Nutrition editorial 'Fat Has Less Cholesterol Than Lean' (DOI 10.1093/jn/105.1.15). Only bibliographic metadata is retrievable via OpenAlex (no PubMed record or open-access full text/abstract), so direct primary-text fidelity is scored unretrievable under strict Rule 1; notably, secondary descriptions indicate Reiser compared carcass adipose fat vs. lean muscle rather than butter vs. chicken breast.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Reiser R[au] AND cholesterol AND (1978[dp] OR 1979[dp] OR 1980[dp])` → Returned O'Brien & Reiser 1979 rat diet studies (PMIDs 430219, 571901), Reiser 1978 AJCN (PMID 580546), and O'Brien & Reiser 1980 AJCN (PMID 7435427); none is the fat-vs-lean cholesterol-per-calorie note.
- `pubmed_search.py`: `"Fat Has Less Cholesterol Than Lean"[ti]` → Confirmed Reiser's 1975 J Nutr editorial is not indexed in PubMed.
- `search_web`: `"10.1093/jn/105.1.15" Reiser "Fat has less cholesterol than lean"` → Confirmed bibliographic identity (Reiser 1975, J Nutr 105(1):15-16, DOI 10.1093/jn/105.1.15, also verified via OpenAlex W2783363097); original paywalled 2-page editorial text not retrievable via open scholarly APIs.
