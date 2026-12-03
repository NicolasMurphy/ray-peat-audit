---
type: source
source_id: SRC-1496
first_author: Osborne
year: 1917
journal_or_venue: null
source_type: journal_article
doi: 10.1126/science.45.1160.294
pmid: 17760202
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/17760202/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1496: Osborne (1917). Science 45:294-295. (1917). "The effect of retardation of growth upon the breeding period and duration of life in rats." Osborne, TB., Mende.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1917` | **Venue:** Unknown
- **Identifiers:** PMID `17760202` | DOI `10.1126/science.45.1160.294` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/17760202/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Osborne TB, Mendel LB, Ferry EL (1917, Science 45(1160):294-295, 'The effect of retardation of growth upon the breeding period and duration of life of rats'). PubMed (PMID 17760202, DOI 10.1126/science.45.1160.294) carries metadata only without an abstract and the 1917 Science full text is paywalled; historical summaries identify it as an early caloric/protein growth-retardation longevity study in rats rather than a PUFA-toxicity study.

## Dependent Claims
- [[CLM-0561 - intensified uncoupled mitochondrial respiration extends li]] (`bibliography_inferred`, fidelity: `pending`, in [[unsaturatedfats]])
- [[CLM-0705 - seed and fish oil industry pr drove efa and anti cholester]] (`explicitly_cited`, fidelity: `unretrievable`, in [[unsaturatedfats]]) — PubMed has metadata only and Science 1917 full text is paywalled (metadata_only); exact text could not be audited directly.
- [[CLM-0709 - vitamin e antiestrogenic protects against pufa toxicity an]] (`explicitly_cited`, fidelity: `unretrievable`, in [[unsaturatedfats]]) — Only bibliographic metadata (title/DOI, no abstract or open full text) was retrievable for this 1917 Science note; while historically known for growth-retardation fertility extension in rats, Peat's mechanistic reinterpretation attributing the effect to PUFA restriction and antiestrogenic action cannot be verified from this record.

## Raw Citations in Peat's Articles
- [[unsaturatedfats]] (ref #29): Science 45:294-295. (1917). "The effect of retardation of growth upon the breeding period and duration of life in rats." Osborne, TB., Mendel, LB., and Fey, EL.

## Retrieval Search Log
- `pubmed_search.py`: `Osborne[Author] AND Mendel[Author] AND 1917[dp]` → Verified PMID 17760202 and DOI 10.1126/science.45.1160.294; no PubMed abstract available.
- `search_web`: `"Osborne" "Mendel" "Ferry" 1917 "The effect of retardation of growth upon the breeding period" Science 45 294` → Confirmed bibliographic record and historical topic; no open full text retrieved.
- `pubmed_search.py`: `--pmids 17760202` → Verified PMID 17760202 and DOI 10.1126/science.45.1160.294; no PubMed abstract.
- `search_web`: `"The effect of retardation of growth upon the breeding period and duration of life" Osborne Mendel Ferry 1917 Science rats` → Confirmed paper concerns dietary growth retardation extending rat breeding period and lifespan; full text paywalled.
