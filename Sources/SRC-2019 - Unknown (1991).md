---
type: source
source_id: SRC-2019
first_author: Unknown
year: 1991
journal_or_venue: null
source_type: journal_article
doi: 10.1093/oxfordjournals.aje.a115940
pmid: 2018020
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2018020/"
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

# SRC-2019: Unknown (1991). 26. Am J Epidemiol 1991 Apr 1;133(7):649-60. A prospective study of bone mineral content and fracture in communities with differential fluor.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1991` | **Venue:** Unknown
- **Identifiers:** PMID `2018020` | DOI `10.1093/oxfordjournals.aje.a115940` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2018020/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Sowers MF, Clark MK, Jannausch ML, Wallace RB (1991, Am J Epidemiol 133(7):649-660). Prospective 5-year follow-up of 684 rural Iowa women (aged 20-80) across three communities with different water composition: control (1 mg/L fluoride, 67 mg/L calcium), higher-calcium (1 mg/L fluoride, 375 mg/L calcium), and naturally higher-fluoride (4 mg/L fluoride, only 15 mg/L calcium). Compared with the 1 mg/L fluoride control community, women in the 4 mg/L fluoride (low-calcium) community had lower radial bone mass, faster premenopausal radial loss, and higher 5-year fracture risk (any fracture RR 2.1, 95% CI 1.0-4.4; wrist/spine/hip RR 2.2, 95% CI 1.1-4.7). No difference existed between the two 1 mg/L fluoride communities.

## Dependent Claims
- [[CLM-0771 - excess fluoride increases bone fracture risk]] (`explicitly_cited`, fidelity: `extrapolates`, in [[bonedensity]]) — Directly supports Peat's P24 statement that excessive water fluoride (4 mg/L naturally occurring, combined with very low 15 mg/L water calcium) was associated with lower radial bone mass and ~2.1-2.2x 5-year fracture risk. However, Peat extrapolates this in P28 to advise avoiding standard 'fluoridated water'—omitting that BOTH of Sowers et al.'s lower-risk reference communities had 1 mg/L fluoride (the standard municipal fluoridation level)—and Sowers et al. did not study pharmacological fluoride osteoporosis therapy.

## Raw Citations in Peat's Articles
- [[bonedensity]] (ref #26): 26. Am J Epidemiol 1991 Apr 1;133(7):649-60. A prospective study of bone mineral content and fracture in communities with differential fluoride exposure. Sowers MF, Clark MK, Jannausch ML, Wallace RB. “Residence in the higher-fluoride community was associated with a significantly lower radial bone mass in premenopausal and postmenopausal women, an increased rate of radial bone mass loss in premenopausal women, and significantly more fractures among postmenopausal women. There was no difference in the 5-year relative risk of any fracture in the higher-calcium community versus the control community; however, the relative risk was 2.1 (95% confidence interval (CI) 1.0-4.4) in women in the higher-fluoride community compared with women in the control community.There was no difference in the 5-year risk of wrist, spine, or hip fracture in the higher-calcium community versus the control community; however, the 5-year relative risk for women in the higher-fluoride community, compared with women in the control community, was 2.2 (95% CI 1.1-4.7). Estimates of risk were adjusted for age and body size.”

## Retrieval Search Log
- `pubmed_search.py`: `(Sowers[au] AND 1991[dp] AND "Am J Epidemiol"[ta] AND fluoride)` → Resolved PMID 2018020, DOI 10.1093/oxfordjournals.aje.a115940, and retrieved verified PubMed abstract.
