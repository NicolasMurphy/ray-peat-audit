---
type: source
source_id: SRC-2011
first_author: Orr-Walker
year: 1999
journal_or_venue: null
source_type: journal_article
doi: 10.1210/jcem.84.6.5797
pmid: 10372700
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/10372700/"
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

# SRC-2011: Orr-Walker (1999). 20. J Clin Endocrinol Metab 1999 Jun;84(6):1997-2001 Hormone replacement therapy causes a respiratory alkalosis in normal postmenopausal wom.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1999` | **Venue:** Unknown
- **Identifiers:** PMID `10372700` | DOI `10.1210/jcem.84.6.5797` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/10372700/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Orr-Walker BJ, Horne AM, Evans MC, Grey AB, Murray MA, McNeil AR, Reid IR (1999, J Clin Endocrinol Metab 84(6):1997-2001) performed a 3-month double-blind RCT in normal postmenopausal women randomized to conjugated equine estrogen (CEE 0.625 mg/d), medroxyprogesterone acetate (MPA 5 mg/d), CEE+MPA, or placebo. Serum HCO3- and PCO2 fell significantly ONLY in the MPA and CEE+MPA groups (pH +0.013 in CEE+MPA at 3 months). Crucially: 'There were no changes in bicarbonate concentrations or partial pressure of carbon dioxide in those receiving estrogen alone or placebo.'

## Dependent Claims
- [[CLM-0578 - hypothyroidism lowers co2 and estrogen causes respiratory]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[bonedensity]]) — Direct own-source contradiction on both phenomenon and mechanism: Peat explicitly cites Orr-Walker et al. (1999) as proof that 'estrogen-HRT' causes respiratory alkalosis, quoting the MPA and E+MPA sentences while omitting the very next sentence of the abstract—'There were no changes in bicarbonate concentrations or partial pressure of carbon dioxide in those receiving estrogen alone or placebo.' The RCT's own factorial arms prove the progestogen (MPA), NOT estrogen, drove the respiratory alkalosis.

## Raw Citations in Peat's Articles
- [[bonedensity]] (ref #20): 20. J Clin Endocrinol Metab 1999 Jun;84(6):1997-2001 Hormone replacement therapy causes a respiratory alkalosis in normal postmenopausal women. Orr-Walker BJ, Horne AM, Evans MC, Grey AB, Murray MA, McNeil AR, Reid IR. “Serum bicarbonate concentrations decreased significantly in the groups receiving either MPA or estrogen plus MPA (P = 0.008). This trend was apparent as early as 2 days and reached 2.7 and 2.3 mmol/L in the respective groups by 3 months. Similar changes were seen with partial pressure of carbon dioxide. . . .”“Accompanying changes in blood pH were apparent in the estrogen plus MPA group, where there was an upward trend at 1 week (P = 0.056) and a significant change from baseline (+0.013) at 3 months (P = 0.03).”

## Retrieval Search Log
- `pubmed_search.py`: `Orr-Walker[Author] AND "Hormone replacement therapy causes a respiratory alkalosis" AND 1999[dp]` → Resolved to PMID 10372700 (DOI 10.1210/jcem.84.6.5797) with complete abstract.
