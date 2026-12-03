---
type: source
source_id: SRC-3124
first_author: Unknown
year: 1968
journal_or_venue: null
source_type: journal_article
doi: 10.1203/00006450-196803000-00006
pmid: 5690662
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/5690662/"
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

# SRC-3124: Unknown (1968). G. Wiener, et al., "Correlates of low birth weight: Psychological status at eight to ten years of age," Pediatr. Res. 2, 110-118, 1968.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1968` | **Venue:** Unknown
- **Identifiers:** PMID `5690662` | DOI `10.1203/00006450-196803000-00006` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/5690662/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Wiener G, Rider RV, Oppel WC, Harper PA (1968, Pediatr Res 2(2):110-118; PMID 5690662; DOI 10.1203/00006450-196803000-00006), 'Correlates of low birth weight. Psychological status at eight to ten years of age.' Indexed in PubMed and OpenAlex (closed access) with no digitized abstract or open full text available; longitudinal Johns Hopkins cohort comparing LBW (<=2500 g) and full-term children at ages 8-10.

## Dependent Claims
- [[CLM-0916 - prenatal malnutrition and low birth weight cause neurologi]] (`explicitly_cited`, fidelity: `unretrievable`, in [[eclampsia]]) — PubMed and OpenAlex confirm bibliographic metadata (PMID 5690662) with no abstract or open full text; Peat's specific statistical claim comparing birth-weight vs. IQ correlations for abstract verbal reasoning and perceptual-motor integration cannot be verified from metadata alone.

## Raw Citations in Peat's Articles
- [[eclampsia]] (ref #1): G. Wiener, et al., "Correlates of low birth weight: Psychological status at eight to ten years of age," Pediatr. Res. 2, 110-118, 1968.

## Retrieval Search Log
- `pubmed_search.py`: `Wiener[au] AND 1968[dp] AND Pediatr Res[ta]` → Verified PubMed metadata for Wiener et al. 1968 (PMID 5690662, DOI 10.1203/00006450-196803000-00006); no abstract indexed.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1203/00006450-196803000-00006` → Confirmed closed-access bibliographic record with no abstract_inverted_index.
- `search_web`: `"Correlates of low birth weight: Psychological status at eight to ten years of age" Wiener 1968 abstract OR results "Pediatric Research"` → Confirmed original 1968 Pediatric Research article lacked a formal abstract and is paywalled; cannot verify Peat's specific claim that abstract verbal reasoning and perceptual/motor integration correlated more closely with birth weight than with IQ.
