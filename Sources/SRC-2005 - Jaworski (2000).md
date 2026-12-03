---
type: source
source_id: SRC-2005
first_author: Jaworski
year: 2000
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 10907350
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/10907350/"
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

# SRC-2005: Jaworski (2000). 14. Przegl Lek 2000;57(2):93-9. [No title available]. Jaworski M, Lorenc RS. “. . .Dual Energy X-ray Absorptiometry (DEXA) method is a refer.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2000` | **Venue:** Unknown
- **Identifiers:** PMID `10907350` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/10907350/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Jaworski M, Lorenc RS (2000, Przegl Lek 57(2):93-9; PMID 10907350). Pediatric calcaneal QUS reference study (899 healthy Warsaw schoolchildren aged 7–18). Explicitly states 'Dual Energy X-ray Absorptiometry (DEXA) method is a reference method to diagnose osteoporosis' while noting DEXA cannot estimate bone quality whereas QUS provides bone-structure information; also showed calcaneal SOS, BUA, and Stiffness correlated significantly with body mass, BMI, and heel width (even after normalizing for heel width).

## Dependent Claims
- [[CLM-0769 - quantitative ultrasound superior to xray for bone assessme]] (`explicitly_cited`, fidelity: `extrapolates`, in [[bonedensity]]) — Supports Peat's quoted point that QUS yields information about bone structure beyond density alone, but Peat omits that Jaworski & Lorenc explicitly affirm DEXA as the reference method for diagnosing osteoporosis and extrapolates a pediatric growth study to claim QUS avoids soft-tissue artifacts and outperforms X-ray densitometry.

## Raw Citations in Peat's Articles
- [[bonedensity]] (ref #14): 14. Przegl Lek 2000;57(2):93-9. [No title available]. Jaworski M, Lorenc RS. “. . .Dual Energy X-ray Absorptiometry (DEXA) method is a reference method to diagnose osteoporosis. This method allows to measure bone density and bone mass, however bone quality can not be estimated. Quantitative ultrasound (QUS)method provides information about bone structure.”

## Retrieval Search Log
- `pubmed_search.py`: `Jaworski[au] AND Lorenc[au] AND "Przegl Lek"[ta] AND 2000[dp]` → Resolved PMID 10907350 and full English abstract confirming DEXA is the reference standard while QUS provides structural information in children.
