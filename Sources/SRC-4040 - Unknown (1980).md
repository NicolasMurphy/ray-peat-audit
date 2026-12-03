---
type: source
source_id: SRC-4040
first_author: Unknown
year: 1980
journal_or_venue: British medical journal
source_type: journal_article
doi: null
pmid: 7357277
pmcid: PMC1600486
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7357277/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-4040: Unknown (1980). Cardiovascular mortality and altitude. British medical journal.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1980` | **Venue:** British medical journal
- **Identifiers:** PMID `7357277` | DOI `none` | PMCID `PMC1600486`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7357277/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Anonymous Editorial (1980, Br Med J 280(6206):5; PMID 7357277; PMC1600486). One-page BMJ editorial commenting on epidemiological observations (such as Mortimer et al. 1977) of lower coronary mortality at high altitude and potential environmental/confounding explanations; PMC holds a scanned PDF only (no XML full text or PubMed abstract).

## Dependent Claims
- [[CLM-1034 - high altitude lower oxygen pressure longevity mortality an]] (`explicitly_cited`, fidelity: `unretrievable`, in [[altitude-mortality]]) — One-page 1980 BMJ editorial has metadata only in PubMed and scanned-only PDF in PMC without retrievable text; scored unretrievable.

## Raw Citations in Peat's Articles
- [[altitude-mortality]] (ref #7): Br Med J 1980 Jan 5;280(6206):5. Cardiovascular mortality and altitude.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 7357277` → Retrieved PubMed metadata for PMID 7357277 (PMC1600486); no abstract.
- `curl_efetch_pmc`: `db=pmc&id=1600486&retmode=xml` → Confirmed PMC1600486 is a scanned PDF without machine-readable XML body text.
