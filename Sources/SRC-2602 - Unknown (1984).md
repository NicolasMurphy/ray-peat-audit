---
type: source
source_id: SRC-2602
first_author: Unknown
year: 1984
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0006-8993(87)90538-5
pmid: 2890417
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2890417/"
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

# SRC-2602: Unknown (1984). 6) P. M. Wise, Menopause, 1984; S. S. Smith, et al., Brain Res. 422, 40-51, 1987.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1984` | **Venue:** Unknown
- **Identifiers:** PMID `2890417` | DOI `10.1016/0006-8993(87)90538-5` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2890417/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Compound citation ('P. M. Wise, Menopause, 1984; S. S. Smith, et al., Brain Res. 422, 40-51, 1987'). Smith SS, Waterhouse BD, Woodward DJ (1987, Brain Res 422(1):40-51, PMID 2890417) demonstrated rapid non-genomic 17beta-estradiol potentiation of cerebellar Purkinje-cell excitatory responses to iontophoretic glutamate in OVX rats (companion Part II, PMID 2890418, showed progesterone suppressed glutamate and enhanced GABA responses). The companion 'P. M. Wise, Menopause, 1984' lacks specific publication metadata (Wise's 1984 papers include Wise & Parsons 1984 Endocrinology PMID 6745182 on middle-aged rat hypothalamic nuclear E2 receptors and Barraclough, Wise & Selmanoff 1984 Recent Prog Horm Res PMID 6435218).

## Dependent Claims
- [[CLM-0645 - progesterone reinforces gaba glycine while estrogen genist]] (`explicitly_cited`, fidelity: `pending`, in [[multiple-sclerosis]])
- [[CLM-0752 - menopause caused by cumulative estrogen hypothalamic damag]] (`explicitly_cited`, fidelity: `tangential`, in [[multiple-sclerosis]]) — The verifiable component (Smith et al. 1987, PMID 2890417) studied rapid estradiol enhancement of glutamate responses in cerebellar Purkinje neurons—unrelated to hypothalamic ovarian regulation or menopause—while the incomplete companion citation 'P. M. Wise, Menopause, 1984' cannot be matched to a specific 1984 work.

## Raw Citations in Peat's Articles
- [[multiple-sclerosis]] (ref #6): 6) P. M. Wise, Menopause, 1984; S. S. Smith, et al., Brain Res. 422, 40-51, 1987.

## Retrieval Search Log
- `pubmed_search.py`: `Smith[Author] AND 1987[dp] AND "Brain Res"[ta] AND 422[vi]` → Resolved Smith et al. (1987) to PMID 2890417 (and Part II PMID 2890418) with complete abstracts.
- `pubmed_search.py`: `Wise PM[Author] AND 1983:1985[dp] AND (estrous OR reproductive OR aging OR menopause)` → No 1984 journal article titled 'Menopause'; retrieved Wise & Parsons (1984, PMID 6745182).
