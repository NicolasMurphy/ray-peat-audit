---
type: source
source_id: SRC-0636
first_author: Chakir
year: 1998
journal_or_venue: American journal of hypertension
source_type: journal_article
doi: 10.1016/s0895-7061(97)00411-1
pmid: 9633792
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9633792/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0636: Chakir (1998). Reduction of capillary permeability in the fructose-induced hypertensive rat. American journal of hypertension.

## Bibliographic Metadata
- **Authors:** Chakir M, Plante GE, Maheux P
- **Year:** `1998` | **Venue:** American journal of hypertension
- **Identifiers:** PMID `9633792` | DOI `10.1016/s0895-7061(97)00411-1` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9633792/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Chakir M, Plante GE, Maheux P (1998, Am J Hypertens 11(5):563-569; PMID 9633792). Male Sprague-Dawley rats fed a 60% fructose diet for 4 or 8 weeks developed hypertension (149 vs 139 mmHg, p<0.05) and insulin resistance, alongside a 56% (4 wk, p<0.01) and 51% (8 wk, p<0.05) decrease in skeletal-muscle Evans blue albumin extravasation (plus transient reductions in aorta, skin, and liver). Authors concluded that selective reduction in muscle/liver transcapillary macromolecular transport reflects a pathological vascular defect decreasing tissue insulin delivery and contributing to insulin resistance.

## Dependent Claims
- [[CLM-0498 - fructose reduces capillary leakage vascular integrity]] (`explicitly_cited`, fidelity: `contradicts/phenomenon`, in [[sugar-issues]]) — Non-adversarial explicit citation in sugar-issues. Although Peat accurately quotes the 56% and 51% reductions in rat skeletal-muscle Evans blue extravasation at 4 and 8 weeks, he inverts the authors' core finding 180 degrees: Chakir et al. used 60% fructose as a model of fructose-induced hypertension (149 vs 139 mmHg) and insulin resistance, interpreting reduced capillary permeability as pathological impairment of transcapillary insulin delivery that drives insulin resistance—NOT beneficial 'capillary integrity' protecting against diabetic vascular disease.
- [[CLM-0503 - starch glucose pufa hyperglycemia insulin fat gain]] (`explicitly_cited`, fidelity: `extrapolates`, in [[sugar-issues]]) — Peat's inline citations in ref_index 7 are Chance et al. (1986, PMID 3525958) and Czech (1988, PMID 3070582), which show exogenous insulin injections increase feeding in anorectic tumor-bearing rats and spiny mice—an extrapolation to dietary starch vs sucrose. Notably, the DB head record Chakir et al. (1998, PMID 9633792) in the same concatenated bibliography block treats high-fructose feeding as an established model of insulin resistance and hypertension.

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #7): Carroll C.Am J Hypertens. 1998;11(5):563-9. Reduction of capillary permeability in the fructose-induced hypertensive rat. Chakir M, Plante GE, Maheux P.J Natl Cancer Inst. 1986 Aug;77(2):497-503. Reversal of tumor-induced biochemical abnormalities by insulin treatment in rats. Chance WT, Muggia-Sullam M, Chen MH, Murphy RF, Fischer JE.Physiol Behav. 1988;43(6):765-9. Effect of insulin and 2-deoxy-D-glucose on feeding and plasma glucose levels in the spiny mouse.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 9633792` → Retrieved PubMed abstract for Chakir et al. (1998, DB head record of ref_index 7).
- `pubmed_search.py`: `Chance[au] AND insulin AND tumor AND 1986[dp]` → Retrieved PubMed abstract for Chance et al. (1986, PMID 3525958) embedded in ref_index 7.
- `pubmed_search.py`: `Czech[au] AND 765[pg] AND 1988[dp]` → Retrieved PubMed abstract for Czech (1988, PMID 3070582) embedded in ref_index 7.
- `pubmed_search.py`: `--pmids 9633792` → Retrieved full PubMed metadata and abstract confirming 60% fructose caused hypertension and pathological impairment of transcapillary insulin transport.
