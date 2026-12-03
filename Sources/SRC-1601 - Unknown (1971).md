---
type: source
source_id: SRC-1601
first_author: Unknown
year: 1971
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0140-6736(71)91086-5
pmid: 4100347
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4100347/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1601: Unknown (1971). 29. M. L. Pearce and S. Dayton, "Incidence of cancer in men on a diet high in polyunsaturated fat," Lancet 1, 464-467, 1971.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1971` | **Venue:** Unknown
- **Identifiers:** PMID `4100347` | DOI `10.1016/s0140-6736(71)91086-5` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4100347/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Pearce ML & Dayton S (1971, Lancet 1(7697):464-467, 'Incidence of cancer in men on a diet high in polyunsaturated fat'). PubMed PMID 4100347 has bibliographic metadata only (no abstract) and the 1971 Lancet full text is paywalled; secondary trial reports document 846 elderly male veterans over 8 years with fewer fatal atherosclerotic events (48 vs 70, p<0.05), equal all-cause mortality (174 vs 178), and borderline higher fatal cancer (31 vs 17, p=0.06).

## Dependent Claims
- [[CLM-0450 - pufa promote cancer metastasis sfa stearate resist cancer]] (`explicitly_cited`, fidelity: `pending`, in [[unsaturated-oils]])
- [[CLM-0492 - pufa seed oils sterility brain cvd cancer mortality]] (`explicitly_cited`, fidelity: `unretrievable`, in [[unsaturated-oils]]) — PubMed PMID 4100347 lacks an abstract and Lancet 1971 full text is paywalled, so primary-text fidelity is scored unretrievable per protocol (note: secondary clinical literature records that the LA Veterans Trial actually showed LOWER fatal atherosclerotic heart disease in the high-PUFA arm, 48 vs 70, alongside 31 vs 17 cancer deaths and virtually identical total mortality 174 vs 178).
- [[CLM-0705 - seed and fish oil industry pr drove efa and anti cholester]] (`explicitly_cited`, fidelity: `pending`, in [[unsaturated-oils]])

## Raw Citations in Peat's Articles
- [[unsaturated-oils]] (ref #30): 29. M. L. Pearce and S. Dayton, "Incidence of cancer in men on a diet high in polyunsaturated fat," Lancet 1, 464-467, 1971.

## Retrieval Search Log
- `pubmed_search.py`: `Pearce[Author] AND Dayton[Author] AND 1971[dp] AND cancer` → Resolved to PMID 4100347 (DOI 10.1016/s0140-6736(71)91086-5); no PubMed abstract.
- `search_web`: `"Pearce" "Dayton" 1971 "464-467" Lancet abstract OR summary "31" "17" "cancer"` → Confirmed Lancet paywall and secondary summaries of the LA Veterans Trial counts (48 vs 70 atherosclerotic deaths, 31 vs 17 cancer deaths, 174 vs 178 total deaths).
