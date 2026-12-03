---
type: source
source_id: SRC-0749
first_author: Unknown
year: 1972
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0005-2760(72)90040-9
pmid: 4259003
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4259003/"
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

# SRC-0749: Unknown (1972). 10. E. Mulder, et aI., Metabolism of free and conjugated steroids by intact and haemolysed mammalian erythrocytes, Biochim. Biophys. Acta 26.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1972` | **Venue:** Unknown
- **Identifiers:** PMID `4259003` | DOI `10.1016/0005-2760(72)90040-9` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4259003/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Mulder E, Lamers-Stahlhofen GJ, van der Molen HJ (1972, Biochim Biophys Acta 260(2):290-297; PMID 4259003, DOI 10.1016/0005-2760(72)90040-9; note Peat's typo '263' for volume 260). Verified bibliographic record on PubMed and OpenAlex, but no abstract is indexed in PubMed or OpenAlex and the 1972 Elsevier full text is paywalled; specific numerical findings on erythrocyte progesterone vs glucuronide partitioning could not be directly verified from the source.

## Dependent Claims
- [[CLM-0533 - erythrocyte carried free progesterone assay bioavailabilit]] (`explicitly_cited`, fidelity: `unretrievable`, in [[progesterone-deceptions]]) — Metadata-only record: PubMed, OpenAlex, and ScienceDirect were searched, confirming bibliographic existence (BBA 260(2):290-297, 1972, PMID 4259003) but neither abstract nor open full text is available to verify Peat's specific 50% RBC progesterone / glucuronide exclusion assertion.

## Raw Citations in Peat's Articles
- [[progesterone-deceptions]] (ref #10): 10. E. Mulder, et aI., Metabolism of free and conjugated steroids by intact and haemolysed mammalian erythrocytes, Biochim. Biophys. Acta 263: 290-297, 1972.

## Retrieval Search Log
- `pubmed_search.py`: `Mulder[au] AND erythrocytes[ti] AND 1972[dp]` → Resolved exact bibliographic record (PMID 4259003, BBA 260:290-297, 1972), confirmed PubMed abstract is absent.
- `openalex_api`: `https://api.openalex.org/works/https://doi.org/10.1016/0005-2760(72)90040-9` → Confirmed OpenAlex indexing with no abstract_inverted_index and no open-access full text.
- `search_web`: `site:sciencedirect.com "Metabolism of free and conjugated steroids by intact and haemolysed mammalian erythrocytes" Mulder 1972` → Confirmed paywalled Elsevier record without publicly readable abstract text.
