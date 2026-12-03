---
type: source
source_id: SRC-3801
first_author: STEVENS
year: 1964
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0140-6736(64)90458-1
pmid: 14172922
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14172922/"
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

# SRC-3801: STEVENS (1964). K.M. Stevens, The aetiology of SLE, Lancet, Sept. 5, 506-508, 1964.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1964` | **Venue:** Unknown
- **Identifiers:** PMID `14172922` | DOI `10.1016/s0140-6736(64)90458-1` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14172922/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Stevens KM (1964, Lancet 2(7358):506-508), 'The aetiology of systemic lupus erythematosus' (PMID 14172922, DOI 10.1016/s0140-6736(64)90458-1). PubMed record confirms bibliographic metadata only (no abstract; paywalled at Elsevier).

## Dependent Claims
- [[CLM-0418 - bacterial lactic acid fermented foods yogurt sauerkraut to]] (`explicitly_cited`, fidelity: `unretrievable`, in [[carrageenan]]) — Only PubMed metadata/title could be retrieved without abstract or open full text; note also that Stevens (1964) is an SLE bacterial-antigen hypothesis paper (cited by Peat in carrageenan p24 for bacterial antigens), not a study of D-lactate or mitochondrial stress in fermented foods.
- [[CLM-1001 - bowel permeability food and commensal antigens burkitt inf]] (`explicitly_cited`, fidelity: `unretrievable`, in [[carrageenan]]) — PubMed record (PMID 14172922) is metadata-only without an abstract and the 1964 Lancet full text is paywalled; direct primary-text fidelity is scored unretrievable under strict Rule 1.

## Raw Citations in Peat's Articles
- [[carrageenan]] (ref #40): K.M. Stevens, The aetiology of SLE, Lancet, Sept. 5, 506-508, 1964.

## Retrieval Search Log
- `pubmed_search.py`: `Lancet[ta] AND 1964[dp] AND 506[pg]` → Resolved to PMID 14172922 (DOI 10.1016/s0140-6736(64)90458-1); metadata only, no abstract.
- `search_web`: `"Stevens" 1964 "The aetiology of systemic lupus erythematosus" Lancet 506 summary OR bacterial OR antigen` → Secondary citations confirm Stevens proposed bacterial polysaccharide antigens from mucosal reservoirs trigger SLE; primary text paywalled.
- `pubmed_search.py`: `--pmids 14172922` → Confirmed PMID 14172922 and DOI 10.1016/s0140-6736(64)90458-1; PubMed record has no abstract.
