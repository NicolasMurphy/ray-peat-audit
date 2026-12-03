---
type: source
source_id: SRC-1203
first_author: Clive
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1093/jn/10.1.63
pmid: 2520283
pmcid: null
canonical_url: "https://doi.org/10.1093/jn/10.1.63"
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

# SRC-1203: Clive McKay (1930s caloric restriction studies, referenced earlier in paragraph 20)

## Bibliographic Metadata
- **Authors:** Clive
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `2520283` | DOI `10.1093/jn/10.1.63` | PMCID `none`
- **URL:** https://doi.org/10.1093/jn/10.1.63
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bibliographic metadata confirmed via OpenAlex/Crossref (McCay CM, Crowell MF, Maynard LA, 1935, J Nutr 10(1):63-79, 'The effect of retarded growth upon the length of life span and upon the ultimate body size', DOI 10.1093/jn/10.1.63) and PubMed historical reprint indexing (Nutrition 1989;5(3):155-171, PMID 2520283). Neither PubMed nor OpenAlex provides an abstract or open full text (closed-access historical article), so primary quantitative details could not be directly audited from the original text.

## Dependent Claims
- [[CLM-0017 - dietary tryptophan restriction extends rodent lifespan]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Only bibliographic metadata (DOI 10.1093/jn/10.1.63; Nutrition 1989 reprint PMID 2520283) is retrievable via PubMed and OpenAlex with no abstract or open full text; per audit protocol, fidelity is scored unretrievable (while noting historically McCay 1935 studied caloric restriction, not tryptophan restriction).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `McCay[Author] AND "retarded growth" AND "life span"` → Confirmed PubMed historical reprint records PMID 2520283 (1935 paper reprinted 1989) and PMID 1095975 (1939 paper reprinted 1975); both have null abstracts.
- `openalex_api`: `https://api.openalex.org/works/https://doi.org/10.1093/jn/10.1.63` → Verified canonical DOI 10.1093/jn/10.1.63, year 1935, closed access (is_oa=False, no open repository full text).
