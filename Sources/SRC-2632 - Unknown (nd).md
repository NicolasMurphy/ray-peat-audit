---
type: source
source_id: SRC-2632
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 4209567
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4209567/"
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

# SRC-2632: Unknown (n.d.). Iron-binding capacity, total, serum decrease. F. Mora, et al. Magnesium, serum, decreased; between seizures. C S Babel, et al Prealbumin, CS.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `4209567` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4209567/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Babel CS, Bedi HK, Devpura JC, Pandey SK (1973, J Assoc Physicians India 21(7):581-5; PMID 4209567; bundled in Peat's raw ref with Mora et al. 1977, separately audited as SRC-2631). Confirmed MEDLINE bibliographic indexing for serum and CSF magnesium and calcium in idiopathic grand mal epilepsy, but PubMed has no abstract and no digitized full text is retrievable.

## Dependent Claims
- [[CLM-0540 - magnesium is basic protective calcium antagonist and defic]] (`explicitly_cited`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`explicitly_cited`, fidelity: `unretrievable`, in [[epilepsy-progesterone]]) — Babel et al. (1973) JAPI article lacks a PubMed abstract and open full text (metadata_only); cannot verify the claimed interictal serum magnesium decrease (Mora et al. 1977 CSF prealbumin is separately audited under SRC-2631).

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #44): Iron-binding capacity, total, serum decrease. F. Mora, et al. Magnesium, serum, decreased; between seizures. C S Babel, et al Prealbumin, CSF, increased, the only protein to increase in epileptics. F. Mora, et al.

## Retrieval Search Log
- `pubmed_search.py`: `Babel[au] AND magnesium AND (epilepsy OR seizure)` → Resolved PMID 4209567 (Babel et al. 1973 JAPI); no abstract or DOI present.
- `search_web`: `"Ewen" "Griffiths" 1973 "Gamma-glutamyl transpeptidase" "neurologic" epilepsy OR "Babel" 1973 "magnesium" "grandmal epilepsy"` → Confirmed 1973 JAPI metadata; no abstract or full text available.
