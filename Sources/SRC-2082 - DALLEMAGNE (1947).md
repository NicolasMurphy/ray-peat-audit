---
type: source
source_id: SRC-2082
first_author: DALLEMAGNE
year: 1947
journal_or_venue: null
source_type: journal_article
doi: 10.1146/annurev.ph.12.030150.000533
pmid: 15411164
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/15411164/"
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

# SRC-2082: DALLEMAGNE (1947). M. J. Dallemagne, Acta Physiother. Rheumatol. Belg.3, 77, 1947; Nature (London) 161, 115, 1948; Annu. Rev. Physiol. 12, 101, 1950; J. Physio.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1947` | **Venue:** Unknown
- **Identifiers:** PMID `15411164` | DOI `10.1146/annurev.ph.12.030150.000533` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/15411164/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Dallemagne MJ (multi-paper bundle: Acta Physiother Rheumatol Belg 1947; Nature 1948;161:115; Annu Rev Physiol 1950;12:101-18 [PMID 15411164, 'The physiology of supporting tissue']; J Physiol Paris 1951). PubMed confirms the 1950 Annual Review of Physiology entry without an abstract; full texts of the 1947-1951 papers are paywalled/unretrieved.

## Dependent Claims
- [[CLM-0777 - carbon dioxide initiates bone mineralization via carbamino]] (`explicitly_cited`, fidelity: `unretrievable`, in [[osteoporosis]]) — Bibliographic indexing confirmed (PMID 15411164 for Annu Rev Physiol 1950), but original 1947-1951 full texts/abstracts are unretrieved. Notably, Peat's own quoted numbers (initial Ca:P weight ratio 1.29 rising to 2.20) are stoichiometrically inverted relative to his prose: a lower Ca:P ratio means higher phosphorus per unit calcium (consistent with dicalcium phosphate CaHPO4, weight ratio 40/31=1.29), NOT 'very deficient in phosphate.'

## Raw Citations in Peat's Articles
- [[osteoporosis]] (ref #5): M. J. Dallemagne, Acta Physiother. Rheumatol. Belg.3, 77, 1947; Nature (London) 161, 115, 1948; Annu. Rev. Physiol. 12, 101, 1950; J. Physiol. (Paris) 43, 425, 1951.

## Retrieval Search Log
- `pubmed_search.py`: `Dallemagne[au] AND 1950[dp] AND "Annu Rev Physiol"[ta]` → Verified PubMed metadata for Dallemagne (1950, Annu Rev Physiol 12:101-18, PMID 15411164); no abstract indexed.
- `search_web`: `"Dallemagne" "1.29" OR "2.20" "Ca/P" OR "calcium" "phosphorus" bone -raypeat` → Web hits echoed secondary summaries without retrievable original 1947-1951 full text.
