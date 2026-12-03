---
type: source
source_id: SRC-2624
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1212/wnl.45.9.1660
pmid: 7675223
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7675223/"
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

# SRC-2624: Unknown (1995). A. G. Herzog, "Hormonal changes in epilepsy," Epilepsia 36(4), 323-326, 1995. A. G. Herzog, "Progesterone therapy in women with partial and.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7675223` | DOI `10.1212/wnl.45.9.1660` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7675223/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Concatenated epilepsy-progesterone ref 38 combining Herzog AG (1995, Epilepsia 36(4):323-326, PMID 7607109, no abstract), Herzog AG (1995, Neurology 45(9):1660-1662, PMID 7675223, open-label trial of ADJUNCTIVE natural progesterone in 25 women with catamenial partial/secondary generalized epilepsy: 72% had seizure decline, 54-58% lower frequency, with asthenia/emotional depression in 2/25), and Herzog AG (1991, Epilepsia 32(Suppl 6):S27-S33, PMID 1959509, review concluding natural progesterone and parenteral MPA constitute rational ADJUNCTS to antiseizure therapy in catamenial epilepsy).

## Dependent Claims
- [[CLM-0530 - progesterone controls epilepsy safer than teratogenic anti]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — Non-adversarial bibliography-inferred citation in epilepsy-progesterone (ref 38). Herzog (1995, open-label n=25; 1991 review) showed promising seizure reduction only for ADJUNCTIVE progesterone added on top of conventional antiepileptic drugs in catamenial epilepsy (and also endorsed parenteral medroxyprogesterone as an adjunct); Peat extrapolates this open-label adjunctive data to recommend natural progesterone generally and in place of conventional AEDs during pregnancy.
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #38): A. G. Herzog, "Hormonal changes in epilepsy," Epilepsia 36(4), 323-326, 1995. A. G. Herzog, "Progesterone therapy in women with partial and secondary generalized seizures," Neurology 45(9), 1660-1662, 1995. A. G. Herzog, "Reproductive endocrine considerations and hormonal therapy for women with epilepsy," Epilepsia 32(Suppl.6), S27-33, 1991. "Seizure frequency varies with the serum estradiol to progesterone ratio." "... propensity for onset at menarch and exacerbation of seizures during the months or years leading up to menopause..." polycystic ovarian syndrome and hypogonadotropic hypogonadism are significantly overrepresented among women with epilepsy.

## Retrieval Search Log
- `pubmed_search.py`: `Herzog[au] AND (1995[dp] OR 1991[dp]) AND epilepsy AND (progesterone OR hormonal)` → Retrieved Herzog 1995 Neurology (PMID 7675223), Herzog 1991 Epilepsia (PMID 1959509), and Herzog 1995 Epilepsia (PMID 7607109).
