---
type: source
source_id: SRC-2179
first_author: Unknown
year: 1938
journal_or_venue: null
source_type: journal_article
doi: 10.1084/jem.67.1.111
pmid: 19870701
pmcid: PMC2133549
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/19870701/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2179: Unknown (1938). J. Experimental Medicine 67:111, 1938. The role of the thyroid in the regulation of the cholesterol of rabbits. Turner KB, Present CH, Didwe.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1938` | **Venue:** Unknown
- **Identifiers:** PMID `19870701` | DOI `10.1084/jem.67.1.111` | PMCID `PMC2133549`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/19870701/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Turner KB, Present CH, Bidwell EH (1938, J Exp Med 67(1):111-127; PMID 19870701, PMCID PMC2133549). Demonstrated in rabbits that thyroidectomy increased blood cholesterol modestly (+19%) on normal chow and markedly (+137%) during chronic cholesterol feeding (abolishing resistance to dietary hypercholesterolemia), whereas a single thyroxine injection significantly lowered blood cholesterol in hypercholesterolemic rabbits.

## Dependent Claims
- [[CLM-0488 - blood lipids saturated fat cholesterol no causal cvd]] (`explicitly_cited`, fidelity: `extrapolates`, in [[cholesterol-longevity]]) — Confirms thyroid hormone lowers blood cholesterol and thyroidectomy worsens dietary hypercholesterolemia in cholesterol-fed rabbits, but Peat extrapolates this thyroid-cholesterol link to deny that elevated blood cholesterol causes atherosclerosis (whereas Turner et al. treated cholesterol-induced hypercholesterolemia as the state mitigated by thyroxine).
- [[CLM-0489 - serum cholesterol inversely regulated by thyroid rate]] (`explicitly_cited`, fidelity: `supports`, in [[cholesterol-longevity]]) — Directly supports inverse regulation of blood cholesterol by thyroid status in rabbits (thyroidectomy raises cholesterol, thyroxine lowers it), though oxygen consumption and steroid-hormone conversion mechanisms were not measured.
- [[CLM-0655 - hypothyroidism respiratory defect drives infections athero]] (`bibliography_inferred`, fidelity: `pending`, in [[cholesterol-longevity]])

## Raw Citations in Peat's Articles
- [[cholesterol-longevity]] (ref #65): J. Experimental Medicine 67:111, 1938. The role of the thyroid in the regulation of the cholesterol of rabbits. Turner KB, Present CH, Didwell, DH.

## Retrieval Search Log
- `pubmed_search.py`: `Turner[Author] AND "cholesterol of rabbits" AND thyroid AND 1938[dp]` → Resolved to PMID 19870701 (PMCID PMC2133549, DOI 10.1084/jem.67.1.111) with complete abstract.
- `pubmed_search.py`: `--pmids 19870701` → Retrieved verified PubMed metadata, DOI, PMCID, and abstract for Turner et al. 1938.
