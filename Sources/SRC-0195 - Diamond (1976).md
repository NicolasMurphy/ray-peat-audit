---
type: source
source_id: SRC-0195
first_author: Diamond
year: 1976
journal_or_venue: null
source_type: journal_article
doi: 10.1002/neu.480070108
pmid: 1249575
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/1249575/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0195: Diamond MC et al., 1976 (embedded in body_paragraphs[1] notes: J Neurobiol. 1976 Jan;7(1):75-85. Effects of environment on morphology of rat cerebral cortex and hippocampus.)

## Bibliographic Metadata
- **Authors:** Diamond
- **Year:** `1976` | **Venue:** Unknown
- **Identifiers:** PMID `1249575` | DOI `10.1002/neu.480070108` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/1249575/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Diamond et al. (1976, J Neurobiol) compared male rats in enriched vs impoverished environments for 1, 4, 7, or 15 days starting at weaning (25 d) or young adulthood (60 d). Significant dorsal-medial occipital cortical depth differences occurred at 4, 7, and 15 days (driven primarily by impoverishment at weaning and by enrichment in young adults), with no differences after 1 day. Crucially, the authors explicitly reported that no significant hippocampal depth differences were noted between enriched and impoverished animals.

## Dependent Claims
- [[CLM-0372 - environmental enrichment brain growth cholinesterase]] (`explicitly_cited`, fidelity: `extrapolates`, in [[dark-side-of-stress-learned-helplessness]]) — Supports enrichment/impoverishment-induced cortical depth differences in rat occipital cortex over 4–15 days, but explicitly found NO significant hippocampal depth differences between enriched and impoverished animals, and did not evaluate acetylcholinesterase, nitric oxide, transgenerational inheritance, or learned helplessness.
- [[CLM-0503 - starch glucose pufa hyperglycemia insulin fat gain]] (`explicitly_cited`, fidelity: `pending`, in [[sugar-issues]])
- [[CLM-0509 - sugar promotes omega3 pufa retards fetal brain development]] (`explicitly_cited`, fidelity: `pending`, in [[sugar-issues]])

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #8): Czech DA.J Neurobiol. 1976 Jan;7(1):75-85. Effects of environment on morphology of rat cerebral cortex and hippocampus. Diamond MC, Ingham CA, Johnson RE, Bennett EL, Rosenzweig MR.Physiol Behav. 1984 Jul;33(1):13-20. Food consumption, plasma glucose and stomach-emptying in insulin-injected hamsters.

## Retrieval Search Log
- `pubmed_search.py`: `Diamond[Author] AND morphology AND rat cerebral cortex AND hippocampus AND 1976[dp]` → Resolved PMID 1249575 and DOI 10.1002/neu.480070108 with complete peer-reviewed abstract.
- `OpenAlex API`: `DOI 10.1002/neu.480070108` → Confirmed closed-access Wiley record (is_oa=False) and identical abstract.
