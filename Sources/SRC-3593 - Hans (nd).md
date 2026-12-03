---
type: source
source_id: SRC-3593
first_author: Hans
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 54171
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/54171/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3593: Hans Selye ('catatoxic' protective effect of natural hormones against poisons)

## Bibliographic Metadata
- **Authors:** Hans
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `54171` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/54171/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Hans Selye defined 'catatoxic steroids' (e.g., Selye 1969, Can Med Assoc J, PMID 5793358; Taché Y, Taché J, Selye H 1975, Arzneimittelforschung 25(10):1603-1606, PMID 54171) as steroids that induce hepatic microsomal drug-metabolizing enzymes to detoxify poisons—principally synthetic compounds such as pregnenolone-16alpha-carbonitrile (PCN), spironolactone, ethylestrenol, norbolethone, and CS-1, plus prednisolone. Crucially, Taché, Taché, & Selye (1975, PMID 54171) explicitly classified natural PROGESTERONE (alongside estradiol, triamcinolone, and DOC) as exerting 'little or no catatoxic activity'.

## Dependent Claims
- [[CLM-0671 - progesterone primary stress adaptation brain thymus multis]] (`explicitly_cited`, fidelity: `contradicts/phenomenon`, in [[tissue-destruction]]) — Peat invokes Hans Selye's 'catatoxic' protective effect against poisons specifically for natural progesterone and pregnenolone (tissue-destruction p30); however, Selye's own group (Taché, Taché, & Selye 1975, PMID 54171) explicitly categorized progesterone among steroids 'which exert little or no catatoxic activity', whereas Selye's potent catatoxic agents were synthetic CYP-inducing steroids (e.g., PCN, spironolactone, ethylestrenol, norbolethone) and prednisolone.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Selye H[Author] AND "progesterone" AND catatoxic` → Retrieved Taché, Taché, & Selye 1975 (PMID 54171) abstract explicitly stating progesterone exerts 'little or no catatoxic activity', and PCN study PMID 1175518.
- `search_web`: `"Selye" "progesterone" "catatoxic" "digitoxin" OR "indomethacin" OR "weak" OR "devoid" OR "inactive" 1969 OR 1970 OR 1971` → Confirmed Selye's flagship catatoxic steroids were synthetic enzyme inducers (PCN, spironolactone, ethylestrenol, norbolethone) whereas progesterone was weak or inactive.
