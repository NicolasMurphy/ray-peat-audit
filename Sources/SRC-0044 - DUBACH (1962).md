---
type: source
source_id: SRC-0044
first_author: DUBACH
year: 1962
journal_or_venue: British medical journal
source_type: journal_article
doi: 10.1136/bmj.1.5289.1390
pmid: 13888007
pmcid: PMC1958456
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/13888007/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0044: DUBACH (1962). Carcinoid syndrome: alleviation of diarrhoea and flushing with "Deseril" and Ro 5-1025. British medical journal.

## Bibliographic Metadata
- **Authors:** DUBACH UC, GSELL OR
- **Year:** `1962` | **Venue:** British medical journal
- **Identifiers:** PMID `13888007` | DOI `10.1136/bmj.1.5289.1390` | PMCID `PMC1958456`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/13888007/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Dubach UC, Gsell OR (1962, Br Med J 1(5289):1390-1; PMID 13888007, PMCID PMC1958456). Bibliographic record confirmed on PubMed and PMC (title: 'Carcinoid syndrome: alleviation of diarrhoea and flushing with "Deseril" and Ro 5-1025'), referring historically to methysergide and the decarboxylase-inhibitor candidate Ro 5-1025; no PubMed abstract exists and PMC XML download is publisher-restricted.

## Dependent Claims
- [[CLM-0108 - methysergide serotonin antagonism]] (`explicitly_cited`, fidelity: `pending`, in [[serotonin-disease-aging-inflammation]])
- [[CLM-0168 - carcinoid excess serotonin flushing sweating diarrhea nausea pain]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — PubMed and PMC confirm bibliographic indexing (PMID 13888007, PMC1958456) and title referencing diarrhea and flushing alleviation with Deseril and Ro 5-1025, but neither a peer-reviewed abstract nor full text could be retrieved due to 1962 BMJ publisher restrictions.

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #16): Br Med J. 1962 May 19;1(5289):1390-1. Carcinoid syndrome: alleviation of diarrhoea and flushing with "Deseril" and Ro 5-1025. Dubach UC, Gsell OR.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 13888007` → Verified PubMed metadata for Dubach & Gsell (1962, BMJ 1:1390-1, PMID 13888007, PMCID PMC1958456); no abstract indexed.
- `ncbi_pmc_efetch`: `db=pmc&id=PMC1958456` → PMC XML returned publisher restriction notice (no full-text body downloadable).
- `search_web`: `"Dubach" "Gsell" 1962 "Carcinoid syndrome" "Deseril" "Ro 5-1025" BMJ PMC1958456` → Confirmed bibliographic details for 1962 BMJ report on methysergide (Deseril) and Ro 5-1025; primary full text not directly retrieved.
