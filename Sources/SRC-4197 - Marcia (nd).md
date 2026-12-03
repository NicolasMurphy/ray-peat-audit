---
type: source
source_id: SRC-4197
first_author: Marcia
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1056/NEJM198908173210708
pmid: 2761580
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2761580/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-4197: Marcia Angell

## Bibliographic Metadata
- **Authors:** Marcia
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `2761580` | DOI `10.1056/NEJM198908173210708` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2761580/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `0` article(s)

## Verified Source Findings
Generic bare-name citation ('Marcia Angell') with no specific title in Peat's bibliography. Maps to former NEJM editor-in-chief Marcia Angell's well-known editorials and articles on negative-study publication bias (Angell M, 1989, N Engl J Med 321:464-465, PMID 2761580, 'Negative studies'), editorial conflicts of interest (Angell M & Kassirer JP, 1996, N Engl J Med, PMID 8793932), academic medicine commercialization (2000, N Engl J Med, PMID 10816191), pharmaceutical excess (2004, CMAJ, PMID 15583183, PMC534578 XML restricted), and industry-sponsored clinical research (2008, JAMA, PMID 18768418). None carry PubMed abstracts or open XML full text.

## Dependent Claims
- [[CLM-1056 - science journal private ownership editorial conflicts publ]] (`explicitly_cited`, fidelity: `unretrievable`, in [[howdoyouknow]]) — Peat names Marcia Angell without citing a specific paper, and her corresponding NEJM/JAMA/CMAJ editorials lack MEDLINE abstracts and downloadable open XML (metadata_only), so fidelity is scored unretrievable per strict audit rules; her indexed titles and empirical meta-research independently substantiate the core claim.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Angell M[au] AND ("conflict of interest" OR "drug companies" OR "editorial" OR "publication bias" OR "clinical research")` → Verified MEDLINE metadata for Angell's NEJM editorials including 'Negative studies' (1989, PMID 2761580) and 'Editorials and conflicts of interest' (1996, PMID 8793932); none have abstracts.
- `pubmed_search.py`: `Angell M[au] AND (2000[dp] OR 2008[dp] OR 2004[dp] OR "broken system" OR "academic medicine for sale")` → Confirmed NEJM 2000 (PMID 10816191), CMAJ 2004 (PMID 15583183, PMC534578), and JAMA 2008 (PMID 18768418); PMC XML download restricted by publisher.
