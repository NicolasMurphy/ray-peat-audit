---
type: source
source_id: SRC-0750
first_author: Holzbauer
year: 1972
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0022-4731(72)90104-5
pmid: 5084150
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/5084150/"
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

# SRC-0750: Holzbauer (1972). 11. M. Holzbauer, The association of steroids with blood cells in vivo, J. of Steroid Biochemistry 3: 579-592, 1972.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1972` | **Venue:** Unknown
- **Identifiers:** PMID `5084150` | DOI `10.1016/0022-4731(72)90104-5` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/5084150/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Holzbauer M (1972, J Steroid Biochem 3(3):579-592; PMID 5084150, DOI 10.1016/0022-4731(72)90104-5). Verified bibliographic record on PubMed and OpenAlex, but no abstract is indexed in PubMed or OpenAlex and the 1972 Elsevier full text is paywalled; exact species-specific percentages of blood-cell-associated progesterone cannot be directly verified from the original article.

## Dependent Claims
- [[CLM-0533 - erythrocyte carried free progesterone assay bioavailabilit]] (`explicitly_cited`, fidelity: `unretrievable`, in [[progesterone-deceptions]]) — Metadata-only record: PubMed, OpenAlex, and ScienceDirect were searched, confirming bibliographic existence (J Steroid Biochem 3:579-592, 1972, PMID 5084150) without a retrievable official abstract or open full text to verify Peat's claim that 50% of free progesterone is carried inside human red blood cells.

## Raw Citations in Peat's Articles
- [[progesterone-deceptions]] (ref #11): 11. M. Holzbauer, The association of steroids with blood cells in vivo, J. of Steroid Biochemistry 3: 579-592, 1972.

## Retrieval Search Log
- `pubmed_search.py`: `Holzbauer[au] AND steroids[ti] AND 1972[dp]` → Resolved exact bibliographic record (PMID 5084150, J Steroid Biochem 3:579-592, 1972), confirmed PubMed abstract is absent.
- `openalex_api`: `https://api.openalex.org/works/https://doi.org/10.1016/0022-4731(72)90104-5` → Confirmed OpenAlex indexing with no abstract_inverted_index and no open-access full text.
- `search_web`: `site:sciencedirect.com "The association of steroids with blood cells in vivo" Holzbauer 1972` → Confirmed paywalled Elsevier record; no verbatim official publisher abstract retrievable.
