---
type: source
source_id: SRC-3044
first_author: Hans
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: unretrievable
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3044: Hans Selye (early thymic shrinkage in the stress reaction)

## Bibliographic Metadata
- **Authors:** Hans
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unreferenced inline author attribution ('Hans Selye showed that the thymus shrinks very early in the stress reaction') with no specific publication, year, or journal cited. PubMed locates Selye's classic 1936/1946/1950 stress papers (PMIDs 9722327, 21025115, 15426759), none of which carry PubMed abstracts or appear in Peat's bibliography.

## Dependent Claims
- [[CLM-0905 - thymic atrophy immunodeficiency driven by estrogen cortiso]] (`explicitly_cited`, fidelity: `unretrievable`, in [[immunodeficiency]]) — Unretrievable as a specific bibliographic citation: Peat invokes Hans Selye's name without citing a specific paper, precluding direct source-level fidelity scoring (Selye's 1936 thymic involution finding is evaluated via primary literature at the claim level).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Selye[au] AND (thymus[ti] OR adrenal[ti] OR "nocuous agents"[ti] OR "general adaptation syndrome"[ti])` → Identified Selye's 1936 Nature / 1946 JCEM / 1950 BMJ stress papers, none cited specifically in Peat's bibliography and none having PubMed abstracts.
