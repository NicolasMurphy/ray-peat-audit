---
type: source
source_id: SRC-4236
first_author: Unknown
year: 1965
journal_or_venue: Nature
source_type: journal_article
doi: 10.1038/2081183a0
pmid: 5331254
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/5331254/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-4236: Unknown (1965). , Principles of cell motility: the direction of cell movement and cancer invasion, Carter SB. Nature.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1965` | **Venue:** Nature
- **Identifiers:** PMID `5331254` | DOI `10.1038/2081183a0` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/5331254/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in PubMed (PMID 5331254) and OpenAlex (DOI 10.1038/2081183a0): Carter SB (1965, Nature 208(5016):1183-7), 'Principles of cell motility: the direction of cell movement and cancer invasion.' No abstract or open full text in PubMed, OpenAlex, or EuropePMC.

## Dependent Claims
- [[CLM-1070 - long range phase boundary electrical fields project across]] (`explicitly_cited`, fidelity: `unretrievable`, in [[pathological-science-general-electric]]) — Metadata only in PubMed (PMID 5331254) and OpenAlex; original text not retrieved to verify primary details (note also that Peat describes 'gold' rather than Carter's metallic palladium-on-cellulose-acetate setup, and the formvar-overlay experiment is attributed to an unnamed third party).

## Raw Citations in Peat's Articles
- [[pathological-science-general-electric]] (ref #7): Nature 1965 208(5016):1183-7, Principles of cell motility: the direction of cell movement and cancer invasion, Carter SB.

## Retrieval Search Log
- `pubmed_search.py`: `Carter[au] AND 1965[dp] AND "cell motility"[ti]` → Confirmed PubMed metadata record (PMID 5331254, DOI 10.1038/2081183a0) with no abstract.
- `OpenAlex / search_web`: `DOI 10.1038/2081183a0; "Principles of cell motility" Carter 1965 Nature` → Confirmed Nature 1965 bibliographic record; no abstract or open full text accessible.
