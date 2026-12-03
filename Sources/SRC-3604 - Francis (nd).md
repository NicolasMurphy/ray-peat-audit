---
type: source
source_id: SRC-3604
first_author: Francis
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1038/225420a0
pmid: 5411117
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/5411117/"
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

# SRC-3604: Francis Crick (diffusion gradient hypothesis)

## Bibliographic Metadata
- **Authors:** Francis
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `5411117` | DOI `10.1038/225420a0` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/5411117/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Crick F (1970, Nature 225(5231):420-422), 'Diffusion in embryogenesis' (PMID 5411117, DOI 10.1038/225420a0). PubMed indexes bibliographic metadata only (no abstract; Nature full text is paywalled). Cited adversarially by Peat to argue that passive morphogen diffusion gradients cannot explain long-range axon guidance.

## Dependent Claims
- [[CLM-0882 - bioelectrical fields transmembrane potentials and ph osmol]] (`explicitly_cited`, fidelity: `unretrievable`, in [[stemcells]]) — Adversarial citation (Peat argues against Crick's diffusion-gradient concept for long-range nerve guidance). PubMed record (PMID 5411117) is metadata-only without an abstract or open full text, so direct primary-text fidelity is scored unretrievable under strict Rule 1.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `(Crick[au] AND Diffusion[ti] AND embryogenesis[ti] AND 1970[dp])` → Resolved PMID 5411117 and DOI 10.1038/225420a0; PubMed record has no abstract.
