---
type: source
source_id: SRC-1128
first_author: Martinez-Ramirez
year: 2007
journal_or_venue: Eur J Clin Nutr
source_type: journal_article
doi: 10.1038/sj.ejcn.1602624
pmid: 17299494
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/17299494/"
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

# SRC-1128: Martinez-Ramirez (2007). Dietary fat intake and the risk of osteoporotic fractures in the elderly. Eur J Clin Nutr.

## Bibliographic Metadata
- **Authors:** Martinez-Ramirez MJ, Palma S, Martinez-Gonzalez MA, Delgado-Martinez AD, de la Fuente C, Delgado-Rodriguez M
- **Year:** `2007` | **Venue:** Eur J Clin Nutr
- **Identifiers:** PMID `17299494` | DOI `10.1038/sj.ejcn.1602624` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/17299494/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Martinez-Ramirez MJ, Palma S, Martinez-Gonzalez MA, Delgado-Martinez AD, de la Fuente C, Delgado-Rodriguez M (2007, Eur J Clin Nutr 61(9):1114-1120) conducted a hospital-based case-control study in Spain (167 low-energy fracture cases >=65 y vs. 167 matched controls) using food-frequency questionnaires. Upper quartiles of PUFA intake (Q3 OR=3.59, Q4 OR=5.88; P-trend=0.01) and n-6 intake (Q4 OR=3.41) were associated with higher fracture odds, whereas a higher MUFA:PUFA ratio was strongly protective (Q4 OR=0.20, 95% CI 0.07-0.60, P-trend=0.002) and higher HDL-C was inversely associated with fractures. Thyroid hormones, prolactin, and oxidative metabolism were not assessed.

## Dependent Claims
- [[CLM-0624 - pufas mufas free fatty acids inflammatory mediators promot]] (`explicitly_cited`, fidelity: `extrapolates`, in [[osteoporosis-aging]]) — Accurately cites the higher fracture odds ratios across upper quartiles of PUFA intake in this single Spanish hospital case-control study, but extrapolates observational case-control findings to causal thyroid/mitochondrial/prolactin inhibition (unmeasured in the study) while omitting the study's strong protective association for a higher MUFA:PUFA ratio (OR 0.20), which sits in tension with Peat's companion claim that MUFAs promote bone loss.

## Raw Citations in Peat's Articles
- [[osteoporosis-aging]] (ref #49): Eur J Clin Nutr. 2007 Sep;61(9):1114-20. Dietary fat intake and the risk of osteoporotic fractures in the elderly. Martinez-Ramirez MJ, Palma S, Martinez-Gonzalez MA, Delgado-Martinez AD, de la Fuente C, Delgado-Rodriguez M.

## Retrieval Search Log
- `pubmed_search.py`: `Martinez-Ramirez[Author] AND 2007[dp] AND "osteoporotic fractures"` → Resolved SRC-1128 to PMID 17299494 and retrieved complete PubMed abstract.
