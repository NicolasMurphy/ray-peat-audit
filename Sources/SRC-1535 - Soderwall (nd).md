---
type: source
source_id: SRC-1535
first_author: Soderwall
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
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1535: A.S. Soderwall (University of Oregon endocrinology research)

## Bibliographic Metadata
- **Authors:** A
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline attribution to 'A.S. Soderwall' (typo for Arnold L. Soderwall, Peat's University of Oregon PhD advisor). PubMed indexes Soderwall's golden hamster reproductive-senescence papers (e.g., PMIDs 13832432 [1960], 4136597 [1974], 4479681 [1974], 1240771 [1975], 6340747 [1983]), none of which have abstracts/titles documenting vitamin E fertility-extension experiments.

## Dependent Claims
- [[CLM-0709 - vitamin e antiestrogenic protects against pufa toxicity an]] (`explicitly_cited`, fidelity: `unretrievable`, in [[unsaturatedfats]]) — Bare inline mention of Peat's mentor A.L. Soderwall (misspelled A.S. Soderwall) with no specific paper or year; no PubMed-indexed vitamin E fertility-extension study by Soderwall was retrievable.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Soderwall[Author] AND (tocopherol OR "vitamin E" OR uterine OR aging OR senescence)` → Retrieved metadata-only citations (PMIDs 4479681, 1240771) on delayed fertilization in senescent hamsters; no indexed vitamin E fertility trials found.
- `pubmed_search.py`: `Soderwall[Author] AND hamster` → Confirmed Soderwall's indexed hamster reproductive-aging publications lack PubMed abstracts and do not report vitamin E supplementation trials.
