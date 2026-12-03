---
type: source
source_id: SRC-0176
first_author: Bennett
year: 1966
journal_or_venue: null
source_type: journal_article
doi: 10.1136/gut.7.4.307
pmid: 5917417
pmcid: PMC1552425
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/5917417/"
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

# SRC-0176: Bennett & Whitney (1966). Serotonin / gut motility (inline citation).

## Bibliographic Metadata
- **Authors:** Bennett
- **Year:** `1966` | **Venue:** Unknown
- **Identifiers:** PMID `5917417` | DOI `10.1136/gut.7.4.307` | PMCID `PMC1552425`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/5917417/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bennett A, Whitney B (1966, Gut 7(4):307-16; PMID 5917417, PMCID PMC1552425). Bibliographic record confirmed on PubMed and PMC (title: 'A pharmacological study of the motility of the human gastrointestinal tract'); classic in vitro study of human GI muscle strips, but PubMed has no abstract and PMC XML download is publisher-restricted.

## Dependent Claims
- [[CLM-0168 - carcinoid excess serotonin flushing sweating diarrhea nausea pain]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Resolved Peat's inline mention to Bennett & Whitney (1966, Gut 7:307-16, PMID 5917417, PMC1552425), but neither abstract nor full text could be retrieved to verify Peat's specific statement that serotonin stimulated small-intestine smooth muscle while inhibiting large-intestine smooth muscle.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Bennett[au] AND Whitney[au] AND 1966[dp]` → Resolved inline citation to Bennett & Whitney (1966, Gut 7:307-16, PMID 5917417, PMCID PMC1552425); no abstract indexed.
- `ncbi_pmc_efetch`: `db=pmc&id=PMC1552425` → PMC XML returned publisher restriction notice (no full-text body downloadable).
- `search_web`: `"Bennett" "Whitney" 1966 "5-hydroxytryptamine" OR "serotonin" "small intestine" "colon" OR "large intestine" Gut 307` → Confirmed bibliographic record for Bennett & Whitney (1966, Gut 7:307-316); full text not directly retrieved.
