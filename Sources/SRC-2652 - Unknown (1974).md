---
type: source
source_id: SRC-2652
first_author: Unknown
year: 1974
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0090-6980(74)90050-1
pmid: 4856851
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4856851/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2652: Unknown (1974). N. A. Ziboh, et al., Prostaglandins 5, 233, 1974. (Eicosatrienoic (20:3 n-9) acid is a potent inhibitor of prostaglandin synthetase.) C. Gal.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1974` | **Venue:** Unknown
- **Identifiers:** PMID `4856851` | DOI `10.1016/0090-6980(74)90050-1` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4856851/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Ziboh VA, Vanderhoek JY, Lands WE (1974, Prostaglandins 5(3):233-240, 'Inhibition of sheep vesicular gland oxygenase by unsaturated fatty acids from skin of essential fatty acid deficient rats'; misattributed as 'N. A. Ziboh' and concatenated with Galli & Spagnuolo 1976 PMID 1255201 in epilepsy-progesterone ref 20). PubMed PMID 4856851 has bibliographic metadata only (no abstract) and Elsevier full text is paywalled.

## Dependent Claims
- [[CLM-0637 - endogenous omega9 fats protect against inflammatory pufa]] (`explicitly_cited`, fidelity: `unretrievable`, in [[epilepsy-progesterone]]) — PubMed PMID 4856851 lacks an abstract and the 1974 Prostaglandins full text is paywalled, so primary-text fidelity is scored unretrievable per protocol (also note Peat misprinted initials 'N. A. Ziboh' for V. A. Ziboh).
- [[CLM-0709 - vitamin e antiestrogenic protects against pufa toxicity an]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #20): N. A. Ziboh, et al., Prostaglandins 5, 233, 1974. (Eicosatrienoic (20:3 n-9) acid is a potent inhibitor of prostaglandin synthetase.) C. Galli and C. Spagnuolo, "The release of brain free fatty acids during ischaemia in essential fatty acid-deficient rats," J. of Neurochemistry 26, 401-404, 1976.

## Retrieval Search Log
- `pubmed_search.py`: `Ziboh[Author] AND 1974[dp] AND Prostaglandins[ta] AND 233[pg]` → Resolved to PMID 4856851 (DOI 10.1016/0090-6980(74)90050-1); no PubMed abstract.
- `search_web`: `"Inhibition of sheep vesicular gland oxygenase by unsaturated fatty acids from skin" "Prostaglandins" 1974 abstract` → Confirmed 1974 Prostaglandins metadata and paywalled full text; secondary snippet indicates reversible inhibition of vesicular gland cyclooxygenase by EFAD skin unsaturated fatty acids.
