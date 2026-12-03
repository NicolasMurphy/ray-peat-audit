---
type: source
source_id: SRC-1093
first_author: Unknown
year: 1952
journal_or_venue: null
source_type: journal_article
doi: 10.1042/bj0500537
pmid: 14925132
pmcid: PMC1197698
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14925132/"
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

# SRC-1093: Unknown (1952). Biochem. J. vol. 50:537-542, 1952, Studies on the skeletal tissues. 2. The collagen content of bones from rabbits, oxen and humans. Rogers H.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1952` | **Venue:** Unknown
- **Identifiers:** PMID `14925132` | DOI `10.1042/bj0500537` | PMCID `PMC1197698`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14925132/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Rogers HJ, Weidmann SM, Parkinson A (1952, Biochem J 50(4):537-542; PMID 14925132, PMCID PMC1197698). Pre-abstract 1952 MEDLINE record on collagen content of rabbit, ox, and human bones; PMC hosts only a scanned PDF behind a browser verification gate without machine-readable full-text XML or abstract.

## Dependent Claims
- [[CLM-0614 - excess systemic collagen crosslinking causes brittle bones]] (`explicitly_cited`, fidelity: `unretrievable`, in [[osteoporosis-aging]]) — 1952 Biochemical Journal record lacks PubMed abstract and accessible machine-readable full text (metadata_only).

## Raw Citations in Peat's Articles
- [[osteoporosis-aging]] (ref #62): Biochem. J. vol. 50:537-542, 1952, Studies on the skeletal tissues. 2. The collagen content of bones from rabbits, oxen and humans. Rogers HJ, Weidmann SM, Parkinson A.

## Retrieval Search Log
- `pubmed_search.py`: `Rogers HJ[au] AND "skeletal tissues" AND collagen AND 1952[dp]` → Verified PMID 14925132, DOI 10.1042/bj0500537, PMCID PMC1197698; no PubMed abstract.
- `PMC efetch XML / search_web`: `efetch db=pmc id=PMC1197698; web search Rogers Weidmann Parkinson 1952 collagen content bones` → Confirmed scanned-only PMC record with no extracted XML text or abstract; direct PDF fetch returned bot gate.
