---
type: source
source_id: SRC-2489
first_author: Unknown
year: 1958
journal_or_venue: null
source_type: journal_article
doi: 10.1073/pnas.44.7.712
pmid: 16590265
pmcid: PMC528649
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/16590265/"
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

# SRC-2489: Unknown (1958). Proc. Natl. Acad. Sci. USA, vol. 44, pp. 712-717 (1958): "Epigenetic Control Systems". D. L. Nanney.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1958` | **Venue:** Unknown
- **Identifiers:** PMID `16590265` | DOI `10.1073/pnas.44.7.712` | PMCID `PMC528649`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/16590265/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Nanney DL (1958, Proc Natl Acad Sci U S A 44(7):712-717, 'Epigenetic Control Systems', PMID 16590265, DOI 10.1073/pnas.44.7.712, PMCID PMC528649). Landmark theoretical paper distinguishing genetic structural information from epigenetic cellular regulatory/memory systems governing differentiation. PubMed carries no abstract and PMC528649 XML body is empty (scanned legacy PDF).

## Dependent Claims
- [[CLM-0828 - field and alper established nucleic acid free scrapie befo]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[madcow]]) — Metadata only on PubMed with empty XML body in PMC528649 (scanned PDF); secondary summaries confirm Nanney (1958) addressed epigenetic control of cellular differentiation rather than scrapie or prion transmission, though exact full text was not extracted directly.

## Raw Citations in Peat's Articles
- [[madcow]] (ref #62): Proc. Natl. Acad. Sci. USA, vol. 44, pp. 712-717 (1958): "Epigenetic Control Systems". D. L. Nanney.

## Retrieval Search Log
- `pubmed_search.py`: `Nanney[au] AND "Epigenetic Control Systems"` → Confirmed PubMed metadata for Nanney DL (1958, PNAS 44:712-717, PMID 16590265, PMC528649); abstract is null.
- `ncbi_pmc_efetch`: `db=pmc&id=528649&retmode=xml` → Returned XML header only (body len: 0); scanned legacy PDF full text not extractable via XML.
