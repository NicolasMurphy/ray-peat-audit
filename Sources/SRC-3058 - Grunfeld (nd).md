---
type: source
source_id: SRC-3058
first_author: Grunfeld
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0026-0495(93)90124-7
pmid: 8412739
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8412739/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3058: Grunfeld (n.d.). Indices of function and weight loss in human immunodeficiency virus infection and the acquired immunodeficiency syndrome. Grunfeld C, Pang M.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `8412739` | DOI `10.1016/0026-0495(93)90124-7` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8412739/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Grunfeld C, Pang M, Doerrler W, Jensen P, Shimizu L, Feingold KR, Cavalieri RR (1993, Metabolism 42(1):120-126). Analyzed thyroid indices and short-term weight loss in asymptomatic HIV+ (stable weight, normal caloric intake, NORMAL T3), AIDS without secondary infection (stable weight, normal intake, T3 -19%, FT3 index -30%), and AIDS with active secondary infection (AIDS-SI: anorexia, short-term weight loss, T3 -45%, FT3 index -50%). TSH rose slightly within normal limits, TBG increased, and reverse T3 (rT3) was DECREASED in all three groups. Authors explicitly framed the inquiry around whether 'inappropriate maintenance of circulating T3 levels could contribute to weight loss' (treating T3 drop as adaptive to anorexia/infection, not low T3 causing wasting).

## Dependent Claims
- [[CLM-0908 - stress induced catabolic wasting via cortisol proteases in]] (`bibliography_inferred`, fidelity: `contradicts/mechanism`, in [[immunodeficiency]]) — Directly contradicts Peat's claim that low thyroid hormone drives catabolic AIDS wasting and that thyroid hormone protects against catabolic weight loss: Grunfeld et al. found weight-stable HIV+ patients had normal T3, acute wasting tracked anorexia and active secondary infections (AIDS-SI), and the authors explicitly warned that inappropriate maintenance of T3 could worsen catabolic weight loss.
- [[CLM-0909 - aids endocrine profile high cortisol acth estrogen pufas l]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[immunodeficiency]]) — Adversarial citation on causal interpretation (in para 24 Peat explicitly criticizes researchers who call thyroid a 'catabolic hormone'). Grunfeld et al. confirm reduced T3/FT3 index in clinical AIDS (-19%/-30%) and especially AIDS with secondary infection (-45%/-50%), but asymptomatic HIV+ had normal T3, rT3 was decreased rather than elevated, and the study did not measure estrogen/cortisol/progesterone or support Peat's claim that hypothyroidism drives AIDS hyponatremia.

## Raw Citations in Peat's Articles
- [[immunodeficiency]] (ref #24): Indices of function and weight loss in human immunodeficiency virus infection and the acquired immunodeficiency syndrome. Grunfeld C, Pang M, Doerrler W, Jensen P, Shimizu L, Feingold KR, Cavalieri RR.

## Retrieval Search Log
- `pubmed_search.py`: `Grunfeld C[au] AND Cavalieri RR[au] AND weight loss` → Resolved undated Grunfeld reference to Grunfeld et al. (1993, Metabolism, PMID 8412739) and retrieved abstract.
