---
type: source
source_id: SRC-0625
first_author: Broda
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0140-6736(59)90561-6
pmid: 13796871
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/13796871/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0625: Broda Barnes

## Bibliographic Metadata
- **Authors:** Broda
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `13796871` | DOI `10.1016/s0140-6736(59)90561-6` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/13796871/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unreferenced inline attribution to Broda O. Barnes (1906–1988). Related PubMed records confirm Barnes published on thyroid prophylaxis and atherosclerosis (e.g., Barnes BO, 1959, Lancet 2(7095):149-152, PMID 13796871, 'Prophylaxis of ischaemic heart-disease by thyroid therapy'), all pre-abstract MEDLINE records behind publisher paywalls with no specific article cited by Peat.

## Dependent Claims
- [[CLM-0488 - blood lipids saturated fat cholesterol no causal cvd]] (`explicitly_cited`, fidelity: `unretrievable`, in [[sugar-issues]]) — Unspecified author-only mention of Broda Barnes; indexed 1959 Lancet paper lacks abstract/accessible full text (metadata_only).
- [[CLM-0655 - hypothyroidism respiratory defect drives infections athero]] (`explicitly_cited`, fidelity: `unretrievable`, in [[coronaryprogesterone]]) — No specific publication cited by Peat, and Broda Barnes's indexed clinical/pathological articles (PMIDs 13796871, 4720848, 4594123) have metadata only on PubMed without retrievable abstracts or open full text.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Barnes BO[Author] AND (thyroid OR atherosclerosis OR coronary OR tuberculosis)` → Indexed Barnes 1959 Lancet (PMID 13796871), 1973 JAGS (PMID 4720848), and 1974 JAGS (PMID 4594123); none have PubMed abstracts.
- `search_web`: `"Broda Barnes" "rabbits" thyroidectomy atherosclerosis OR "Lancet" 1959 "Prophylaxis of ischaemic heart-disease"` → Confirmed bibliographic records of Barnes's 1959 Lancet paper and thyroid-atherosclerosis hypothesis; primary full text paywalled.
- `pubmed_search.py`: `--pmids 13796871` → Verified Barnes BO 1959 Lancet bibliographic record (PMID 13796871); no PubMed abstract or open full text available.
