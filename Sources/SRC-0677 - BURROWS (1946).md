---
type: source
source_id: SRC-0677
first_author: BURROWS
year: 1946
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 21001045
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/21001045/"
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

# SRC-0677: BURROWS (1946). 5. Burrows, H. and Hoch-Ligeti, C., Effects Of Progesterone On The Development Of Mammary Cancer In C3H Mice. Cancer Research, 6:608-609, 19.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1946` | **Venue:** Unknown
- **Identifiers:** PMID `21001045` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/21001045/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Burrows H, Hoch-Ligeti C (1946, Cancer Res 6(11):608-609; PMID 21001045). Experimental study in female C3H mice administering weekly subcutaneous injections of 1 mg progesterone in arachis oil (n=30) versus arachis oil vehicle controls (n=20), finding no significant difference in spontaneous mammary carcinoma frequency or age of onset, and cautioning against generalizing across mouse strains or from rodents to human pathology.

## Dependent Claims
- [[CLM-0514 - progesterone protects against cancer not carcinogenic]] (`explicitly_cited`, fidelity: `extrapolates`, in [[estrogen-progesterone-cancer]]) — Adversarial citation: Peat accurately reports Burrows & Hoch-Ligeti's null result (failure to reduce C3H mouse mammary cancer) and caution against cross-strain generalization, but dismisses the paper without evidence as 'designed propagandistically' because it used weekly injections rather than continuous exposure.
- [[CLM-0526 - iarc ntp oehha progesterone carcinogen listing unfounded]] (`explicitly_cited`, fidelity: `extrapolates`, in [[estrogen-progesterone-cancer]]) — Adversarial citation: accurately notes that Burrows & Hoch-Ligeti (1946) observed no significant effect on spontaneous C3H mammary cancer and cautioned against cross-strain/human generalization, but Peat extrapolates without evidence that the study was 'designed propagandistically'.

## Raw Citations in Peat's Articles
- [[estrogen-progesterone-cancer]] (ref #6): 5. Burrows, H. and Hoch-Ligeti, C., Effects Of Progesterone On The Development Of Mammary Cancer In C3H Mice. Cancer Research, 6:608-609, 1946.

## Retrieval Search Log
- `pubmed_search.py`: `Burrows[Author] AND Hoch-Ligeti[Author] AND Progesterone` → Resolved to PMID 21001045 (Cancer Res 1946; no PubMed abstract).
- `search_web`: `"Burrows" "Hoch-Ligeti" "Effects of progesterone on the development of mammary cancer in C3H mice" 1946 Cancer Research` → Verified AACR Cancer Research 1946 study design (30 treated vs 20 controls, weekly SC progesterone in arachis oil) and null outcome on mammary tumor frequency/onset.
- `pubmed_search.py`: `Burrows[au] AND Hoch-Ligeti[au] AND progesterone` → Resolved to PMID 21001045 (no PubMed abstract).
- `search_web`: `"Burrows" "Hoch-Ligeti" "Effects of Progesterone on the Development of Mammary Cancer in C3H Mice" Cancer Research 1946` → Verified experimental methods (30 treated vs 20 oil controls, 1 mg weekly s.c. progesterone) and null mammary tumor result in C3H mice via AACR Cancer Research record.
