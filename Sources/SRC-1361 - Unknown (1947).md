---
type: source
source_id: SRC-1361
first_author: Unknown
year: 1947
journal_or_venue: null
source_type: journal_article
doi: 10.1126/science.105.2734.548
pmid: 17752774
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/17752774/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 3
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1361: Unknown (1947). B. A. Houssay and C. Martinez, "Experimental diabetes and diet," Science 105, 548-549, 1947. [Mortality was zero on the high coconut oil die.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1947` | **Venue:** Unknown
- **Identifiers:** PMID `17752774` | DOI `10.1126/science.105.2734.548` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/17752774/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `3` article(s)

## Verified Source Findings
Houssay BA, Martínez C (1947, Science 105(2734):548-549; PMID 17752774). Examined dietary effects on alloxan-induced and subtotal-pancreatectomy diabetes in rats. Alloxan's toxic and diabetogenic action increased on low-protein diets and even more severely on high-lard or high-ox-fat (beef tallow) diets, whereas olive oil and butter did not alter alloxan's actions, high corn oil and oleomargarine diets caused a slight diminution in alloxan toxicity, and high coconut oil gave complete protection. Adding coconut oil, methionine, or the antithyroid drug thiouracil corrected the adverse high-lard/ox-fat effect; in subtotal pancreatectomy, high lard worsened diabetes whereas high protein and thiouracil were favorable, and underfeeding/meal-splitting delayed diabetes.

## Dependent Claims
- [[CLM-0486 - fructose sucrose therapeutic in diabetes glucose tolerance]] (`explicitly_cited`, fidelity: `pending`, in [[glycemia]])
- [[CLM-0486 - fructose sucrose therapeutic in diabetes glucose tolerance]] (`explicitly_cited`, fidelity: `pending`, in [[diabetes]])
- [[CLM-0491 - pufa suppress metabolic rate impair sugar oxidation]] (`bibliography_inferred`, fidelity: `contradicts/phenomenon`, in [[unsuitablefats]]) — Direct own-source contradiction on phenomenon: Peat invokes Houssay & Martínez (1947) in unsuitablefats to argue that 'Diabetes... has been known for a long time to be promoted by unsaturated oils in the diet, rather than by sugar,' citing only 0% mortality on coconut oil vs 100% on lard. Yet Houssay & Martínez's own data show that high PUFA-rich corn oil (and oleomargarine) actually slightly DIMINISHED alloxan's toxic and diabetogenic action, whereas saturated-rich animal fats (lard and ox fat/beef tallow) caused the worst diabetogenic toxicity—and antithyroid thiouracil (which lowers metabolic rate) also protected against both alloxan and pancreatectomy diabetes.
- [[CLM-0685 - pufa and free fatty acids damage beta cells efad and satur]] (`explicitly_cited`, fidelity: `pending`, in [[diabetes]])

## Raw Citations in Peat's Articles
- [[diabetes]] (ref #23): B. A. Houssay and C. Martinez, "Experimental diabetes and diet," Science 105, 548-549, 1947. [Mortality was zero on the high coconut oil diet, 100% on the high lard diet. It was 90% on the low protein diet, and 33% on the high protein diet. With a combination of coconut oil and lard, 20%.]
- [[glycemia]] (ref #29): B. A. Houssay and C. Martinez, "Experimental diabetes and diet," Science 105, 548-549, 1947. [Mortality was zero on the high coconut oil diet, 100% on the high lard diet. It was 90% on the low protein diet, and 33% on the high protein diet. With a combination of coconut oil and lard, 20%.]
- [[unsuitablefats]] (ref #20): B. A. Houssay and C. Martinez, "Experimental diabetes and diet," Science 105, 548-549, 1947.

## Retrieval Search Log
- `pubmed_search.py`: `Houssay[au] AND 1947[dp] AND Science[ta]` → Resolved missing PMID 17752774 and DOI 10.1126/science.105.2734.548 and retrieved complete abstract.
