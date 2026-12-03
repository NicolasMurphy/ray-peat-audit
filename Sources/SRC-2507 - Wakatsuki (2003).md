---
type: source
source_id: SRC-2507
first_author: Wakatsuki
year: 2003
journal_or_venue: null
source_type: journal_article
doi: 10.1161/01.ATV.0000115383.49802.0c
pmid: 14699021
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14699021/"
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

# SRC-2507: Wakatsuki (2003). Arterioscler Thromb Vasc Biol. 2003 Dec 29. Effect of Lower Dosage of Oral Conjugated Equine Estrogen on Inflammatory Markers and Endothelia.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2003` | **Venue:** Unknown
- **Identifiers:** PMID `14699021` | DOI `10.1161/01.ATV.0000115383.49802.0c` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14699021/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Wakatsuki A, Ikenoue N, Shinohara K, Watanabe K, Fukaya T (2004 [Epub 2003 Dec 29], Arterioscler Thromb Vasc Biol 24(3):571-6). Randomized 44 healthy postmenopausal women for 3 months to no treatment (n=14), oral CEE 0.625 mg/d (n=15), or low-dose oral CEE 0.3125 mg/d (n=15). Standard 0.625 mg CEE significantly raised plasma CRP, serum amyloid A (SAA), and IL-6, whereas low-dose 0.3125 mg CEE had NO effect on CRP, SAA, or IL-6. Crucially, BOTH estrogen dosages significantly decreased E-selectin and significantly improved brachial artery flow-mediated vasodilation.

## Dependent Claims
- [[CLM-0816 - estrogen exposure and progesterone loss increase alzheimer]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[madcow]]) — Supports that standard-dose (0.625 mg/d) oral CEE increases plasma CRP, SAA, and IL-6, but Peat quotes only the Objective background sentence while omitting the study's central conclusion that low-dose oral CEE (0.3125 mg/d) eliminated inflammatory increases and both doses improved endothelial function; the paper did not examine Alzheimer's disease, glucose oxidation, or vascular leakiness.
- [[CLM-0832 - estrogen drives amyloidosis acute phase proteins sap and f]] (`bibliography_inferred`, fidelity: `misrepresents`, in [[madcow]]) — Peat selectively quotes the paper's background Objective sentence about oral ERT elevating CRP/IL-6 as evidence of intrinsic estrogen-induced amyloidogenic inflammation, omitting the trial's central conclusion that low-dose oral CEE (0.3125 mg) eliminated the CRP/SAA/IL-6 rise entirely while BOTH estrogen doses reduced E-selectin and improved vascular endothelial function.

## Raw Citations in Peat's Articles
- [[madcow]] (ref #76): Arterioscler Thromb Vasc Biol. 2003 Dec 29. Effect of Lower Dosage of Oral Conjugated Equine Estrogen on Inflammatory Markers and Endothelial Function in Healthy Postmenopausal Women. Wakatsuki A, Ikenoue N, Shinohara K, Watanabe K, Fukaya T. {Oral estrogen) “... increases plasma C-reactive protein (CRP) and interleukin-6 (IL-6) concentration. The proinflammatory effect of oral ERT may explain the increased risk of coronary heart disease (CHD) associated with this treatment.”

## Retrieval Search Log
- `pubmed_search.py`: `Wakatsuki[Author] AND "Effect of Lower Dosage of Oral Conjugated Equine Estrogen"` → Resolved to PMID 14699021 (DOI 10.1161/01.ATV.0000115383.49802.0c) with complete abstract.
- `pubmed_search.py`: `--pmids 14699021` → Retrieved verified PubMed metadata, DOI, and full abstract.
