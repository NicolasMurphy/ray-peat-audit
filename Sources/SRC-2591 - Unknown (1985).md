---
type: source
source_id: SRC-2591
first_author: Unknown
year: 1985
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0083-6729(08)60065-5
pmid: 3913122
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/3913122/"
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

# SRC-2591: Unknown (1985). 2) P. F. Hall, Vitamins and Hormones 42, 315-370, 1985.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1985` | **Venue:** Unknown
- **Identifiers:** PMID `3913122` | DOI `10.1016/s0083-6729(08)60065-5` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3913122/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Hall PF (1985, Vitam Horm 42:315-370). Comprehensive biochemical review 'Role of cytochromes P-450 in the biosynthesis of steroid hormones' indexed in PubMed and OpenAlex without an abstract; Elsevier full text is paywalled.

## Dependent Claims
- [[CLM-0847 - oligodendrocyte thyroid pregnenolone failure and respirato]] (`explicitly_cited`, fidelity: `unretrievable`, in [[multiple-sclerosis]]) — Metadata-only review record (PMID 3913122) with no PubMed/OpenAlex abstract or accessible full text to verify specific statements about thyroid hormone, CO, or cyanide sensitivity of P-450scc.

## Raw Citations in Peat's Articles
- [[multiple-sclerosis]] (ref #2): 2) P. F. Hall, Vitamins and Hormones 42, 315-370, 1985.

## Retrieval Search Log
- `pubmed_search.py`: `Hall PF[au] AND 1985[dp] AND "Vitam Horm"[ta]` → Resolved to PMID 3913122 (DOI 10.1016/s0083-6729(08)60065-5); PubMed record lacks an abstract.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1016/s0083-6729(08)60065-5` → Confirmed Elsevier paywalled review with no abstract or open-access full text.
