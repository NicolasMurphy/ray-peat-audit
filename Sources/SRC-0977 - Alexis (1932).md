---
type: source
source_id: SRC-0977
first_author: Alexis
year: 1932
journal_or_venue: null
source_type: journal_article
doi: 10.1172/JCI100415
pmid: 16694042
pmcid: PMC435817
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/16694042/"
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

# SRC-0977: Alexis Hartmann and M. Senn (1932)

## Bibliographic Metadata
- **Authors:** Alexis
- **Year:** `1932` | **Venue:** Unknown
- **Identifiers:** PMID `16694042` | DOI `10.1172/JCI100415` | PMCID `PMC435817`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/16694042/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Hartmann AF, Senn MJ (1932, J Clin Invest 11(2):337-344; PMID 16694042, PMCID PMC435817; part II of a 3-part JCI 1932 series with PMIDs 16694041/PMC435816 and 16694043/PMC435818, 'Studies in the metabolism of sodium r-lactate: Response of human subjects with acidosis to the intravenous injection of sodium r-lactate'). Pre-abstract MEDLINE record; PMC XML full-text body is unavailable (scanned archive only).

## Dependent Claims
- [[CLM-0417 - lactated ringers solution toxic shock resuscitation apopto]] (`explicitly_cited`, fidelity: `unretrievable`, in [[lactate]]) — 1932 JCI papers indexed on PubMed without abstracts and without PMC XML full-text body (metadata_only); primary case-level survival/acidosis tables could not be directly verified from the original text.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Hartmann[au] AND Senn[au] AND 1932[dp] AND lactate` → Resolved all three 1932 JCI papers (PMIDs 16694041, 16694042, 16694043); no PubMed abstracts present.
- `NCBI PMC efetch`: `db=pmc&id=PMC435817` → PMC XML full-text body unavailable (scanned historical PDF); scored metadata_only.
- `search_web`: `"Hartmann" "Senn" 1932 "Studies in the metabolism of sodium r-lactate" JCI` → Confirmed historical context that Hartmann sought a physiological alkalinizing alternative to sodium bicarbonate's abrupt overcorrection; primary full text not retrieved directly.
