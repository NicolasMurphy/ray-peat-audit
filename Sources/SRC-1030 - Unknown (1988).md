---
type: source
source_id: SRC-1030
first_author: Unknown
year: 1988
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0002-9610(88)80256-3
pmid: 3341537
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/3341537/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1030: Unknown (1988). Transfusions: Amer. J. of Surgery 155, p. 43, 1988. *A Finnish study, two years ago, indicated that high iron stores may increase heart atta.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1988` | **Venue:** Unknown
- **Identifiers:** PMID `3341537` | DOI `10.1016/s0002-9610(88)80256-3` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3341537/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Peat's bibliography entry [25] in iron-dangers merges a primary surgical study—Tartter PI, Driefuss RM, Malon AM, Heimann TM, Aufses AH (1988, Am J Surg 155(1):43-50, PMID 3341537, 'Relationship of postoperative septic complications and blood transfusions in patients with Crohn's disease')—with a 1994 People magazine note summarizing Sullivan JL (1981, Lancet, PMID 6112609; Peat wrote 1983) and Salonen et al. (1992, Circulation, PMID 1516192; Kuopio IHD study of 1,931 Finnish men linking serum ferritin >=200 ug/L to 2.2-fold higher AMI risk). Tartter et al. (1988) prospectively studied 169 Crohn's disease patients and found postoperative septic complications in 26% (18/69) receiving >1 unit of blood vs 8% (8/100) receiving <=1 unit (p=0.0014), persisting after controlling for confounders, concluding blood transfusion may be a significant factor in postoperative immunosuppression. Neither Tartter et al. (1988) nor Salonen et al. (1992) attributed transfusion-induced immunosuppression to excess iron or evaluated whether regular blood donors are healthier than non-donors or healthier than before donating.

## Dependent Claims
- [[CLM-0590 - excess iron causes cancer heart disease atherosclerosis tr]] (`bibliography_inferred`, fidelity: `pending`, in [[iron-dangers]])
- [[CLM-0593 - blood transfusions damage immunity regular blood donation]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[iron-dangers]]) — Tartter et al. (1988, PMID 3341537) supports that perioperative blood transfusions are independently associated with postoperative septic complications and immune suppression in Crohn's disease (26% vs 8%, p=0.0014), but does not test or implicate excess iron as the mechanism and does not examine blood donor health. The accompanying People magazine note on Salonen (1992) and Sullivan (1981) concerns baseline ferritin and myocardial infarction risk rather than transfusion immunity or causal health gains in blood donors.

## Raw Citations in Peat's Articles
- [[iron-dangers]] (ref #25): Transfusions: Amer. J. of Surgery 155, p. 43, 1988. *A Finnish study, two years ago, indicated that high iron stores may increase heart attack risk: In People magazine, 1994: "Is iron a killer?" Dr. Jerome L. Sullivan, director of clinical labs of Veterans Affairs Medical Center at Charleston, S.C., in 1983 proposed that excess iron contributes to heart attacks. University of Kuopio in Finland: Large-scale study (nearly 2,000 men, for up to five years; next to smoking, excess stored iron is the most significant identifiable risk factor for heart attacks. It is a stronger risk factor for heart attack than high blood pressure and cholesterol.

## Retrieval Search Log
- `pubmed_search.py`: `"Am J Surg"[ta] AND 1988[dp] AND 155[vi] AND 43[pg]` → Retrieved full PubMed abstract for Tartter et al. (1988, Am J Surg 155(1):43-50, PMID 3341537, DOI 10.1016/s0002-9610(88)80256-3).
- `pubmed_search.py`: `(Salonen[Author] AND ferritin AND 1992[dp]) OR (Sullivan[Author] AND "iron" AND heart AND 1981[dp])` → Also retrieved PubMed abstracts for Sullivan (1981, Lancet, PMID 6112609) and Salonen et al. (1992, Circulation, PMID 1516192) referenced in the secondary People magazine portion of ref [25].
