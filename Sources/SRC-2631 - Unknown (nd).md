---
type: source
source_id: SRC-2631
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0009-8981(77)90263-7
pmid: 409575
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/409575/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2631: Unknown (n.d.). IgA, CSF decreased, F. Mora, et al.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `409575` | DOI `10.1016/0009-8981(77)90263-7` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/409575/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Mora F, Quesada T, Pena J, Osorio C, Shaw SG (1977, Clin Chim Acta 80(1):55-9). Immunological assay of 9 serum and CSF proteins in grand mal epilepsy patients vs neurological controls found only CSF prealbumin was significantly elevated while IgA, albumin, IgG, ceruloplasmin, antitrypsin, and alpha-2-macroglobulin were decreased in CSF, suggesting active/selective CSF protein transport beyond simple molecular-weight ultrafiltration. Makes no mention of hypothyroidism, estrogen, sodium, or oxidative energy metabolism.

## Dependent Claims
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`explicitly_cited`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — Reports elevated CSF prealbumin and lowered CSF IgA/albumin in grand mal epilepsy patients; Peat extrapolates these nonspecific CSF protein shifts as evidence of hypothyroidism and reversible oxidative-metabolic epilepsy, which the authors never tested or claimed.

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #43): IgA, CSF decreased, F. Mora, et al.

## Retrieval Search Log
- `pubmed_search.py`: `Mora[au] AND epilepsy AND (IgA OR prealbumin OR cerebrospinal)` → Resolved PMID 409575 and retrieved full abstract.
