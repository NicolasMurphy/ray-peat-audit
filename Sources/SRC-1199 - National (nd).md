---
type: source
source_id: SRC-1199
first_author: National
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: "https://www.ncbi.nlm.nih.gov/books/NBK224683/"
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

# SRC-1199: National Academy of Sciences (working adult / soldier protein requirements review)

## Bibliographic Metadata
- **Authors:** National
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** https://www.ncbi.nlm.nih.gov/books/NBK224683/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unreferenced inline attribution to the 1999 Institute of Medicine / National Academy of Sciences Committee on Military Nutrition Research report, The Role of Protein and Amino Acids in Sustaining and Enhancing Performance (National Academies Press; NCBI Bookshelf NBK224683), which evaluated Military Recommended Dietary Allowances of 100 g/day protein for men and 80 g/day for women under high physical exertion (~3600 and 2000-2800 kcal/d). Direct curl retrieval of NBK224683 returned HTTP 403, so full report chapters were not directly audited.

## Dependent Claims
- [[CLM-0302 - traditional whole animal diets dietary tryptophan proportion]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Corresponds to the 1999 IOM/NAS military protein report (NBK224683), which could not be fetched in full via curl (HTTP 403); secondary web snippets confirm the 100 g/day male MRDA figure (80 g/day female) but show no endorsement of replacing a large portion with tryptophan-free gelatin.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `search_web`: `"The Role of Protein and Amino Acids in Sustaining and Enhancing Performance" 1999 "100 g" "80 g" site:ncbi.nlm.nih.gov` → Identified exact 1999 IOM/NAS report evaluating MRDA of 100 g/d protein for male soldiers and 80 g/d for female soldiers; emphasizes indispensable amino acid adequacy rather than gelatin replacement.
- `curl`: `https://www.ncbi.nlm.nih.gov/books/NBK224683/` → HTTP 403 prevented automated full-text retrieval of book chapters.
