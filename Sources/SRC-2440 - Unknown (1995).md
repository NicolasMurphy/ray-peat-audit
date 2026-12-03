---
type: source
source_id: SRC-2440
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

# SRC-2440: Unknown (1995). A. G. Herzog, "Progesterone therapy in women with complex partial and secondary generalized seizures," Neurology 45(9), 1660-1662, 1995.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7675223` | DOI `10.1212/wnl.45.9.1660` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7675223/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Herzog AG (1995, Neurology 45(9):1660-1662) conducted an open-label trial of adjunctive progesterone lozenges/suppositories in 25 women with catamenial exacerbation of complex partial and secondary generalized seizures. Eighteen women (72%) experienced reduced seizure frequency over 3 months (54-58% decline, p<0.01-0.02); progesterone was tolerated by 23/25, with reversible dose-related asthenia and emotional depression in 2 women.

## Dependent Claims
- [[CLM-0645 - progesterone reinforces gaba glycine while estrogen genist]] (`explicitly_cited`, fidelity: `extrapolates`, in [[alzheimers2]]) — Supports clinical seizure reduction with adjunctive progesterone in a small open-label catamenial epilepsy series (n=25), though it lacks placebo control and does not test glycine signaling, estrogen/genistein neurotoxicity, tetany, psychosis, or breast cancer.
- [[CLM-0671 - progesterone primary stress adaptation brain thymus multis]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[alzheimers2]]) — Supports adjunctive antiseizure benefit of progesterone in an uncontrolled 25-patient catamenial epilepsy series (noting reversible asthenia and depression in 2/25, in tension with Peat's 'no side-effects of their own' claim in tissue-destruction p28), but does not test anxiety, memory, thymus dependence, adrenal cortisone sparing, emphysema, venous tone, skin aging, or broad immune disorders.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #90): A. G. Herzog, "Progesterone therapy in women with complex partial and secondary generalized seizures," Neurology 45(9), 1660-1662, 1995.

## Retrieval Search Log
- `pubmed_search.py`: `Herzog[Author] AND "Progesterone therapy in women with complex partial" AND 1995[dp]` → Resolved to PMID 7675223 (DOI 10.1212/wnl.45.9.1660) with complete abstract.
- `pubmed_search.py`: `Herzog[Author] AND 1995[dp] AND progesterone AND seizures` → Resolved to PMID 7675223, DOI 10.1212/wnl.45.9.1660, and retrieved complete PubMed abstract.
