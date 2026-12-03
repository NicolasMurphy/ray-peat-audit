---
type: source
source_id: SRC-1356
first_author: Kusunoki
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.2337/diab.44.6.718
pmid: 7789638
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7789638/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1356: Kusunoki (1995). M. Kusunoki, et al., "Amelioration of high fat feeding-induced insulin resistance in skeletal muscle with the antiglucocorticoid RU486," Dia.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7789638` | DOI `10.2337/diab.44.6.718` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7789638/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Kusunoki M, Cooney GJ, Hara T, Storlien LH (1995, Diabetes 44(6):718-720; PMID 7789638). Rats fed a 59% high-fat diet vs 70% starch diet for 4 wk with or without the glucocorticoid receptor antagonist RU486 (mifepristone). High-fat feeding caused severe whole-body and skeletal-muscle insulin resistance on euglycemic clamp (GIR 68.3 vs 182.6 umol/kg/min, p<0.001); RU486 partially restored whole-body GIR (133.9, p<0.01) and ameliorated 62–68% of hindlimb skeletal muscle insulin resistance without affecting heart, white adipose tissue, or starch-fed controls.

## Dependent Claims
- [[CLM-0685 - pufa and free fatty acids damage beta cells efad and satur]] (`explicitly_cited`, fidelity: `extrapolates`, in [[diabetes]]) — Supports that high-fat feeding causes skeletal muscle insulin resistance partially mediated by glucocorticoids (reversed ~65% by RU486), but extrapolates far beyond the paper to claim PUFAs selectively kill beta-cells, cause type 1 diabetes, or are opposed by coconut oil.
- [[CLM-0698 - exogenous insulin causes or exacerbates diabetic complicat]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[glycemia]]) — Supports a tissue-specific contributory role of glucocorticoids in high-fat-diet-induced skeletal muscle insulin resistance in rats, but does not examine human diagnostic misattribution of diabetes, beta-cell failure, or adverse diabetic complications caused by exogenous insulin therapy.
- [[CLM-0698 - exogenous insulin causes or exacerbates diabetic complicat]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[diabetes]]) — Supports a tissue-specific contributory role of glucocorticoids in high-fat-diet-induced skeletal muscle insulin resistance in rats, but does not examine human diagnostic misattribution of diabetes, beta-cell failure, or adverse diabetic complications caused by exogenous insulin therapy.

## Raw Citations in Peat's Articles
- [[diabetes]] (ref #31): M. Kusunoki, et al., "Amelioration of high fat feeding-induced insulin resistance in skeletal muscle with the antiglucocorticoid RU486," Diabetes 44(6), 718-720, 1995. "These results suggest that glucocorticoids play, in a tissue-specific manner, a role in the maintenance and/or production of insulin resistance produced by high-fat feeding."
- [[glycemia]] (ref #38): M. Kusunoki, et al., "Amelioration of high fat feeding-induced insulin resistance in skeletal muscle with the antiglucocorticoid RU486," Diabetes 44(6), 718-720, 1995. "These results suggest that glucocorticoids play, in a tissue-specific manner, a role in the maintenance and/or production of insulin resistance produced by high-fat feeding."

## Retrieval Search Log
- `pubmed_search.py`: `Kusunoki[au] AND 718[pg] AND 1995[dp]` → Resolved PMID 7789638 and retrieved PubMed abstract for Kusunoki et al. (1995).
- `pubmed_search.py`: `--pmids 7789638` → Retrieved verified PubMed metadata, DOI 10.2337/diab.44.6.718, and full abstract.
