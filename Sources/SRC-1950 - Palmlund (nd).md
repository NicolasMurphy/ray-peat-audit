---
type: source
source_id: SRC-1950
first_author: Palmlund
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 8778808
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8778808/"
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

# SRC-1950: Palmlund (n.d.). I. Palmlund, "To cell from environment," Chapter 19 in Cellular and Molecular Mechanisms of Hormonal Carcinogenesis, published by Wiley-Liss.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `8778808` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8778808/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Palmlund I (1996, 'To cell from environment.', Prog Clin Biol Res 394:425-445, PMID 8778808; Chapter 19 in Cellular and Molecular Mechanisms of Hormonal Carcinogenesis: Environmental Influences, Wiley-Liss). Exact PubMed bibliographic record confirmed without abstract, and full Wiley-Liss chapter text is paywalled. Notably, Palmlund's companion peer-reviewed paper reporting her historical review of medical estrogen prescribing (Int J Risk Saf Med 1991, PMID 23512082, retrieved abstract) explicitly reports that estrogens 'have been prescribed and used in medical practice for over 180 bodily conditions.'

## Dependent Claims
- [[CLM-0753 - historical estrogen prescribing covered nearly 200 indicat]] (`explicitly_cited`, fidelity: `unretrievable`, in [[estriol-des-ddt]]) — Exact Wiley-Liss chapter record verified in PubMed (PMID 8778808, metadata_only without abstract or open full text), so fidelity is scored unretrievable per strict source-audit rules; however, Palmlund's companion peer-reviewed abstract (1991, PMID 23512082) explicitly confirms her >180 estrogen-indications count, closely corroborating Peat's 'nearly 200' citation.

## Raw Citations in Peat's Articles
- [[estriol-des-ddt]] (ref #19): I. Palmlund, "To cell from environment," Chapter 19 in Cellular and Molecular Mechanisms of Hormonal Carcinogenesis, published by Wiley-Liss.

## Retrieval Search Log
- `pubmed_search.py`: `Palmlund[au] AND (estrogen OR estrogens OR hormonal carcinogenesis)` → Confirmed exact MEDLINE entry for Palmlund I (1996, Prog Clin Biol Res, PMID 8778808, no abstract) plus retrieved abstract of Palmlund I (1991, Int J Risk Saf Med, PMID 23512082) stating estrogens were prescribed for 'over 180 bodily conditions'.
- `search_web`: `"Ingar Palmlund" "To cell from environment" "JAMA" OR "180" OR "200" estrogens indications 1987` → Confirmed chapter pagination (Wiley-Liss, 1996, Ch. 19, pp. 425-445) and Palmlund's historical tally of ~180–200 estrogen indications; full chapter text not openly accessible.
