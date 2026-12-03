---
type: source
source_id: SRC-0201
first_author: Heller
year: 1972
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0005-2736(72)90027-2
pmid: 4622094
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4622094/"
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

# SRC-0201: Heller M, Hanahan DJ, 1972 (embedded in body_paragraphs[1] notes: Biochim Biophys Acta. 1972 Jan 17;255(1):251–272. Human erythrocyte membrane bound enzyme acetylcholinesterase.)

## Bibliographic Metadata
- **Authors:** Heller
- **Year:** `1972` | **Venue:** Unknown
- **Identifiers:** PMID `4622094` | DOI `10.1016/0005-2736(72)90027-2` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4622094/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in MEDLINE/PubMed (PMID 4622094) and OpenAlex (DOI 10.1016/0005-2736(72)90027-2): Heller M, Hanahan DJ (1972), 'Human erythrocyte membrane bound enzyme acetylcholinesterase', Biochimica et Biophysica Acta 255(1):251–272. No official abstract exists in PubMed or OpenAlex and the publisher PDF is paywalled, so primary experimental results cannot be directly audited.

## Dependent Claims
- [[CLM-0375 - ubiquitous non neuronal cholinesterase cell metabolism]] (`explicitly_cited`, fidelity: `unretrievable`, in [[dark-side-of-stress-learned-helplessness]]) — Bibliographic metadata verified (PMID 4622094), but neither official abstract nor full text was retrievable across PubMed, OpenAlex, and ScienceDirect (metadata_only); note the title itself describes a membrane-bound erythrocyte enzyme rather than active cholinesterase secretion.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Heller[Author] AND Hanahan[Author] AND 1972[dp] AND acetylcholinesterase` → Resolved PMID 4622094 and DOI 10.1016/0005-2736(72)90027-2; MEDLINE record has no abstract.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1016/0005-2736(72)90027-2` → Confirmed closed-access bibliographic record with no abstract_inverted_index.
- `search_web`: `"Human erythrocyte membrane bound enzyme acetylcholinesterase" Heller 1972 site:sciencedirect.com` → Confirmed BBA 1972 indexing; no open official abstract or full text available.
