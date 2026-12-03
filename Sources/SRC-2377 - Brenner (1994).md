---
type: source
source_id: SRC-2377
first_author: Brenner
year: 1994
journal_or_venue: null
source_type: journal_article
doi: 10.1093/oxfordjournals.aje.a117245
pmid: 8030629
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8030629/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2377: D. E. Brenner, et al., "Postmenopausal estrogen replacement therapy and the risk of Alzheimer's disease: A population-based case-control study," Am. J. Epidemiol. 140, 262-267, 1994.

## Bibliographic Metadata
- **Authors:** D
- **Year:** `1994` | **Venue:** Unknown
- **Identifiers:** PMID `8030629` | DOI `10.1093/oxfordjournals.aje.a117245` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8030629/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Brenner DE, Kukull WA, Stergachis A, van Belle G, Bowen JD, et al. (1994, Am J Epidemiol 140(3):262-267) conducted a population-based case-control study (107 female AD cases vs 120 controls, Puget Sound) using pharmacy records. Ever-use of postmenopausal estrogen replacement therapy showed no association with AD (adjusted OR 1.1, 95% CI 0.6-1.8; similar for oral and vaginal routes); subgroup ORs for former vs current use were statistically nonsignificant. Authors concluded the study provides no evidence that ERT impacts AD risk in women.

## Dependent Claims
- [[CLM-0816 - estrogen exposure and progesterone loss increase alzheimer]] (`explicitly_cited`, fidelity: `extrapolates`, in [[alzheimers]]) — Adversarial citation: Peat explicitly quotes Brenner et al.'s null conclusion ('no evidence that estrogen replacement therapy has an effect on the risk of Alzheimer's disease') in order to argue against it, reinterpreting statistically non-significant former-use/current-use estimates and unadjusted hysterectomy/progestogen proportions as causal evidence that midlife estrogen promotes AD while current estrogen acts like cocaine.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Brenner[Author] AND "Postmenopausal estrogen replacement therapy and the risk of Alzheimer" AND 1994[dp]` → Resolved to PMID 8030629 (DOI 10.1093/oxfordjournals.aje.a117245) with complete abstract.
- `search_web`: `"Brenner" 1994 "Postmenopausal estrogen replacement therapy and the risk of Alzheimer's disease" former current hysterectomy odds ratio` → Confirmed former-user adjusted OR (~1.70, 95% CI 0.90-3.20) was statistically non-significant and hysterectomy was controlled as a confounder.
