---
type: source
source_id: SRC-1493
first_author: Drummond
year: 1917
journal_or_venue: null
source_type: journal_article
doi: 10.1042/bj0110325
pmid: 16742747
pmcid: PMC1263868
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/16742747/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1493: Drummond (1917). Biochem. J., 1917, xi, 325. A comparative study of tumour and normal tissue growth. Drummond, JC.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1917` | **Venue:** Unknown
- **Identifiers:** PMID `16742747` | DOI `10.1042/bj0110325` | PMCID `PMC1263868`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/16742747/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Drummond JC (1917, Biochem J 11(3-4):325-377, 'A Comparative Study of Tumour and Normal Tissue Growth'). PubMed record (PMID 16742747, DOI 10.1042/bj0110325) has bibliographic metadata only with no abstract; PMC1263868 provides a legacy scanned PDF without extracted XML text, so full experimental data were not directly parsed.

## Dependent Claims
- [[CLM-0450 - pufa promote cancer metastasis sfa stearate resist cancer]] (`explicitly_cited`, fidelity: `pending`, in [[unsaturatedfats]])
- [[CLM-0705 - seed and fish oil industry pr drove efa and anti cholester]] (`explicitly_cited`, fidelity: `unretrievable`, in [[unsaturatedfats]]) — PubMed contains metadata only (no abstract) and PMC1263868 lacks machine-readable XML text (metadata_only); exact findings cannot be verified without full-text PDF OCR.

## Raw Citations in Peat's Articles
- [[unsaturatedfats]] (ref #10): Biochem. J., 1917, xi, 325. A comparative study of tumour and normal tissue growth. Drummond, JC

## Retrieval Search Log
- `pubmed_search.py`: `Drummond[Author] AND tumour AND 1917[dp]` → Verified PMID 16742747, DOI 10.1042/bj0110325, PMCID PMC1263868; PubMed record contains no abstract.
- `pubmed_search.py`: `PMC efetch db=pmc id=PMC1263868` → Legacy scanned PMC record returned empty XML body text; full text not parsed.
