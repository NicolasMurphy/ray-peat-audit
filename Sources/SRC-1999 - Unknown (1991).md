---
type: source
source_id: SRC-1999
first_author: Unknown
year: 1991
journal_or_venue: null
source_type: journal_article
doi: 10.1007/BF02556113
pmid: 1933582
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/1933582/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1999: Unknown (1991). 8. Calcif Tissue Int 1991 Sep;49(3):174-8. Precision and stability of dual-energy X-ray absorptiometry measurements. Johnson J, Dawson-Hughe.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1991` | **Venue:** Unknown
- **Identifiers:** PMID `1933582` | DOI `10.1007/BF02556113` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/1933582/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Johnson J, Dawson-Hughes B (1991, Calcif Tissue Int 49(3):174-8). Evaluated DEXA precision and 9-month stability: short-term in vivo CV was 1.04% (spine), 2.13% (femoral neck), and 0.64% (whole-body BMD); DEXA correlated strongly with DPA (r=0.98 spine, r=0.91 femoral neck). Aluminum-phantom BMD in 15.2 and 20.3 cm water had 0.88–0.89% precision and did NOT drift significantly over 9 months, whereas in 27.9 cm water (>30 cm body thickness) phantom BMD drifted +2.3% (P=0.01) and baseline BMD was lower at 15.2 cm than greater thicknesses.

## Dependent Claims
- [[CLM-0768 - xray bone densitometry unreliable confounded by fat water]] (`explicitly_cited`, fidelity: `misrepresents`, in [[bonedensity]]) — Peat cherry-picks the +2.3% 9-month drift observed only at extreme 27.9 cm water depth (>30 cm abdominal thickness) to impugn DEXA stability, omitting that DEXA showed 0.88–1.04% spine precision, zero significant drift at normal 15.2–20.3 cm tissue depths, and r=0.98 agreement with DPA.

## Raw Citations in Peat's Articles
- [[bonedensity]] (ref #8): 8. Calcif Tissue Int 1991 Sep;49(3):174-8. Precision and stability of dual-energy X-ray absorptiometry measurements. Johnson J, Dawson-Hughes B. “The phantom was scanned repeatedly in 15.2, 20.3, and 27.9 cm of water over a 9 month period. In 15.2 and 20.3 cm of water, phantom BMD did not vary significantly whereas in 27.9 cm of water (equivalent to a human over 30 cm thick), phantom BMD increased 2.3% (P = 0.01) over the 9 months.”

## Retrieval Search Log
- `pubmed_search.py`: `Johnson[au] AND Dawson-Hughes[au] AND 1991[dp] AND 174[pg]` → Resolved PMID 1933582 and retrieved full abstract.
