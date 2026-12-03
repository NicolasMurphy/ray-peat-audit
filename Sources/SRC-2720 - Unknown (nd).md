---
type: source
source_id: SRC-2720
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0014-4835(85)80013-0
pmid: 4085582
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4085582/"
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

# SRC-2720: Unknown (n.d.). Ozaki L, Jap P, Bloemendal H.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `4085582` | DOI `10.1016/s0014-4835(85)80013-0` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4085582/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Parser-split duplicate author-line fragment ('Ozaki L, Jap P, Bloemendal H.') belonging to SRC-2719 (Ozaki L, Jap P, Bloemendal H, 1985, Exp Eye Res 41(4):569-575; PMID 4085582). No abstract or open full text is retrievable on PubMed or OpenAlex.

## Dependent Claims
- [[CLM-0866 - lens is metabolically active living tissue with self drive]] (`explicitly_cited`, fidelity: `unretrievable`, in [[cataracts-water-energy-light-aging]]) — Duplicate parsed reference fragment (author line of SRC-2719 / PMID 4085582); primary abstract and full text are unavailable in public repositories.

## Raw Citations in Peat's Articles
- [[cataracts-water-energy-light-aging]] (ref #35): Ozaki L, Jap P, Bloemendal H.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4085582` → Confirmed exact author match ('Ozaki L, Jap P, Bloemendal H') to SRC-2719 (PMID 4085582), which lacks an indexed abstract.
