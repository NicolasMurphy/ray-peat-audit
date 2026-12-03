---
type: source
source_id: SRC-0679
first_author: Unknown
year: 1977
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 830422
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/830422/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0679: Unknown (1977). 10. Jones, LA and Bern, HA. Long-Term Effects Of Neonatal Treatment With Progesterone, Alone And In Combination With Estrogen, On The Mammar.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1977` | **Venue:** Unknown
- **Identifiers:** PMID `830422` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/830422/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Jones LA, Bern HA (1977, Cancer Res 37(1):67-75; PMID 830422). Neonatal female MMTV-positive BALB/cfC3H mice given 5 daily injections of 17beta-estradiol and/or progesterone (100 ug/day) starting within 36 hr of birth and evaluated at 12 months. Neonatal progesterone alone produced ovary-dependent persistent vaginal cornification, hyperplastic vaginal/cervical downgrowths and lesions, and an earlier age of onset and higher incidence of mammary tumors (which failed to appear if mice were ovariectomized on Day 40).

## Dependent Claims
- [[CLM-0514 - progesterone protects against cancer not carcinogenic]] (`explicitly_cited`, fidelity: `misrepresents`, in [[estrogen-progesterone-cancer]]) — Adversarial citation: Peat cites Jones & Bern (1977) in estrogen-progesterone-cancer p59-61 to argue against IARC's animal carcinogenicity evidence, quoting low genital lesion counts and claiming it does not refer to progesterone carcinogenicity, while omitting the paper's explicit abstract finding that neonatal progesterone alone caused an earlier age of onset and a HIGHER incidence of mammary tumors.
- [[CLM-0517 - invasive injection implant irritation inflammation carcino]] (`explicitly_cited`, fidelity: `misrepresents`, in [[estrogen-progesterone-cancer]]) — Adversarial citation: Peat explicitly critiques Jones & Bern (1977) as confounded by 0.02 mL/day sesame oil volume and presumed unabsorbed progesterone crystals causing local tissue irritation (not scored as 'contradicts' because Peat explicitly disagrees with the paper). However, Peat misrepresents the study's design and causal evidence by omitting that (1) Jones & Bern included vehicle controls yet saw earlier onset and higher mammary tumor incidence specifically with neonatal progesterone/estradiol, and (2) day-40 ovariectomy completely abolished mammary tumorigenesis in all neonatal treatment groups—demonstrating an ovary-dependent endocrine imprinting mechanism rather than non-specific local oil or crystal irritation.
- [[CLM-0521 - estrogen progesterone oppose mammary tumor virus expressio]] (`explicitly_cited`, fidelity: `misrepresents`, in [[estrogen-progesterone-cancer]]) — Adversarial citation: Peat explicitly critiques IARC and other regulatory agencies for relying on Jones & Bern (1977) to classify progesterone as carcinogenic. Although Peat accurately quotes their remark that results in BALB/cfC3H mice were mammary-tumor-virus-dependent, he minimizes their mammary findings as mere nodules and asserts they did not observe actual cancers while pivoting to claim progesterone opposes MMTV expression—whereas Jones & Bern's verified abstract explicitly reports that neonatal progesterone alone produced an earlier age of onset and higher incidence of mammary tumors (and combined E2+P4 increased lesion severity and mammary tumors) in MMTV-bearing mice.
- [[CLM-0526 - iarc ntp oehha progesterone carcinogen listing unfounded]] (`explicitly_cited`, fidelity: `misrepresents`, in [[estrogen-progesterone-cancer]]) — Adversarial citation: Peat validly highlights methodological caveats (neonatal dosing, sesame oil vehicle, MMTV-positive strain), but misrepresents this Cancer Res 37:67-75 study by claiming neither 1977 study observed actual mammary cancers—in fact, Jones & Bern (1977) explicitly reported earlier onset and higher incidence of mammary tumors after neonatal progesterone alone in intact BALB/cfC3H mice (contrasting with their separate MMTV-free BALB/c study).

## Raw Citations in Peat's Articles
- [[estrogen-progesterone-cancer]] (ref #11): 10. Jones, LA and Bern, HA. Long-Term Effects Of Neonatal Treatment With Progesterone, Alone And In Combination With Estrogen, On The Mammary Gland And Reproductive Tract Of Female BALB/Cfc3h Mice. Cancer Research, 37:67-75,1977, [6 pages].

## Retrieval Search Log
- `pubmed_search.py`: `Jones[Author] AND Bern[Author] AND 1977[dp] AND progesterone` → Resolved to PMID 830422 and retrieved complete PubMed abstract.
- `pubmed_search.py`: `--pmids 830422` → Retrieved verified PubMed metadata and full abstract.
- `pubmed_search.py`: `--pmids 830422` → Retrieved verified PubMed record and full abstract for Jones & Bern (1977, Cancer Res 37:67-75, PMID 830422).
- `pubmed_search.py`: `Jones[au] AND Bern[au] AND 1977[dp] AND Cancer Res[ta]` → Resolved to PMID 830422 with full verified PubMed abstract.
