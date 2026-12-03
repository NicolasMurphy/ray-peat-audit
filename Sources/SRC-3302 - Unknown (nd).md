---
type: source
source_id: SRC-3302
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1161/01.cir.80.2.299
pmid: 2752558
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2752558/"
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

# SRC-3302: Unknown (n.d.). Edema of cardiac origin. Studies of body water and sodium, renal function, hemodynamic indexes, and plasma hormones in untreated congestive.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `2752558` | DOI `10.1161/01.cir.80.2.299` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2752558/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Anand IS, Ferrari R, Kalra GS, Wahi PL, Poole-Wilson PA, Harris PC (1989, Circulation 80(2):299-305; PMID 2752558). Hemodynamic, body-fluid, and hormone profiling in 8 untreated patients with severe congestive cardiac failure and sodium/water accumulation (ECV +33%, plasma volume +34%, exchangeable Na +37%). Found consistent neurohormonal elevations including ANP (14.3x control), GH (11.5x control), renin (9.5x), aldosterone (6.4x), norepinephrine (6.3x), and cortisol (1.7x).

## Dependent Claims
- [[CLM-0945 - exogenous gh fails in heart failure bone repair and causes]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[growth-hormone]]) — Accurately supports Peat's quantitative sub-claim that endogenous GH is strongly elevated (11.5-fold control) in untreated severe congestive heart failure with edema. However, this observational neurohormonal profile neither proves GH causes heart-failure edema nor evaluates exogenous GH therapy, bone repair, tumors, or mortality.

## Raw Citations in Peat's Articles
- [[growth-hormone]] (ref #8): Edema of cardiac origin. Studies of body water and sodium, renal function, hemodynamic indexes, and plasma hormones in untreated congestive cardiac failure. Anand IS, Ferrari R, Kalra GS, Wahi PL, Poole-Wilson PA, Harris PC. "This study provides data on plasma hormone levels in patients with severe clinical congestive cardiac failure who had never received therapy and in whom the presence of an accumulation of excess water and sodium had been established." "Total body water content was 16% above control, extracellular liquid was 33% above control, plasma volume was 34% above control, total exchangeable sodium was 37% above control, renal plasma flow was 29% of control, and glomerular filtration rate was 65% of control. Plasma norepinephrine was consistently increased (on average 6.3 times control), whereas adrenaline was unaffected. Although plasma renin activity and aldosterone varied widely, they were on average above normal (renin 9.5 times control, aldosterone 6.4 times control). Plasma atrial natriuretic peptide (14.3 times control) and growth hormone (11.5 times control) were consistently increased. Cortisol was also increased on average (1.7 times control). Vasopressin was increased only in one patient."

## Retrieval Search Log
- `pubmed_search.py`: `Anand IS[au] AND Ferrari R[au] AND "congestive"` → Resolved PMID 2752558 (Circulation 1989, DOI 10.1161/01.cir.80.2.299) and retrieved full abstract.
