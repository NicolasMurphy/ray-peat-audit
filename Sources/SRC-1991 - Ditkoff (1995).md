---
type: source
source_id: SRC-1991
first_author: Ditkoff
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1210/jcem.80.2.7852527
pmid: 7852527
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7852527/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1991: Ditkoff (1995). 8. E. C. Ditkoff, et al., "The impact of estrogen on adrenal androgen sensitivity and secretion in polycystic ovary syndrome," J. Clin. Endo.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7852527` | DOI `10.1210/jcem.80.2.7852527` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7852527/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Ditkoff EC, Fruzzetti F, Chang L, Stanczyk FZ, Lobo RA (1995, J Clin Endocrinol Metab 80(2):603-607). Interventional endocrine study of 8 PCOS patients and 7 matched healthy controls given IV ovine CRH (0.1 µg/kg) at baseline, after leuprolide-induced hypoestrogenism, and (in PCOS) after 1 week of transdermal estradiol (0.1 mg) add-back. In PCOS patients, leuprolide suppressed ACTH-stimulated adrenal androgen ratios (Δmax A4/ACTH and DHEA/ACTH, P < 0.01) and inferred 17,20-desmolase activity (A4/17-OHP), which returned to baseline with E2 add-back (r = 0.58, P < 0.02). Crucially, there were NO changes in matched healthy controls, and the paper specifically demonstrated estrogen modulation of adrenal sensitivity TO ACTH in PCOS rather than ACTH-independent adrenal stimulation.

## Dependent Claims
- [[CLM-0764 - estrogen stimulates adrenal androgen secretion independent]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[menopause]]) — Directly contradicts Peat's explicitly cited causal mechanism ('estrogen stimulates the adrenal glands, independently of the pituitary's ACTH'): Ditkoff et al. explicitly tested ACTH-stimulated adrenal responses after IV oCRH (Δmax A4/ACTH and DHEA/ACTH ratios) and concluded estrogen modulates adrenal androgen SENSITIVITY TO ACTH in PCOS—and moreover found zero effect in healthy matched controls ('There were no changes in controls'), refuting Peat's generalization to normal/menopausal women.

## Raw Citations in Peat's Articles
- [[menopause]] (ref #8): 8. E. C. Ditkoff, et al., "The impact of estrogen on adrenal androgen sensitivity and secretion in polycystic ovary syndrome," J. Clin. Endocrinol. Metab. 80(2), 603-607, 1995.

## Retrieval Search Log
- `pubmed_search.py`: `Ditkoff[au] AND adrenal AND estrogen AND 1995[dp]` → Resolved PMID 7852527, DOI 10.1210/jcem.80.2.7852527, and full abstract.
- `search_web`: `"Ditkoff" "1995" "The impact of estrogen on adrenal androgen sensitivity" "ACTH" "controls"` → Confirmed Ditkoff 1995 measured oCRH/ACTH-stimulated adrenal androgen ratios in PCOS with no changes in controls.
