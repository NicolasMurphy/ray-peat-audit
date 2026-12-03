---
type: source
source_id: SRC-0979
first_author: Alexis
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1172/JCI100414
pmid: 16694041
pmcid: PMC435816
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/16694041/"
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

# SRC-0979: Alexis Hartmann and M. Senn

## Bibliographic Metadata
- **Authors:** Alexis
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `16694041` | DOI `10.1172/JCI100414` | PMCID `PMC435816`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/16694041/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Resolved to Alexis F. Hartmann & Milton J. E. Senn's landmark three-part 1932 series in J Clin Invest 11(2):327-355 ('Studies in the metabolism of sodium r-lactate,' Parts I-III: PMIDs 16694041/PMC435816, 16694042/PMC435817, 16694043/PMC435818). PubMed/PMC index scanned PDFs without XML full text or abstract. Titles confirm racemic sodium r-lactate was used; clinical secondary histories note the series established safe therapeutic alkalinization (Hartmann's solution) rather than D-lactate toxicity.

## Dependent Claims
- [[CLM-0418 - bacterial lactic acid fermented foods yogurt sauerkraut to]] (`explicitly_cited`, fidelity: `unretrievable`, in [[lactate]]) — Only PubMed/PMC bibliographic metadata (no abstract or OCR full text) could be retrieved for Hartmann & Senn (1932); while the title confirms racemic sodium r-lactate was administered, primary experimental text was not directly read (and secondary clinical reviews note Hartmann & Senn established safe clinical metabolism of r-lactate rather than dietary fermented-food toxicity).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Hartmann[Author] AND Senn[Author] AND lactate AND 1932[dp]` → Resolved to JCI 1932 Parts I-III (PMIDs 16694041, 16694042, 16694043; PMC435816-435818); scanned articles lack PubMed abstracts and XML body text.
- `search_web`: `"Hartmann" "Senn" 1932 "Studies in the metabolism of sodium r-lactate" racemic D-lactate L-lactate summary` → Confirmed Hartmann & Senn used racemic sodium DL-lactate (r-lactate) and demonstrated complete metabolism within 1-2 h to safely treat acidosis.
