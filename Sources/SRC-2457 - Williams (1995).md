---
type: source
source_id: SRC-2457
first_author: Williams
year: 1995
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 7616121
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7616121/"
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

# SRC-2457: Williams (1995). D. L. Williams, et al., "Cell surface 'blanket' of apolipoprotein E on rat adrenocortical cells," J. Lipid Res. 36(4), 745-758, 1995. "...th.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7616121` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7616121/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Williams DL, Wong JS, Wissig SL, Hamilton RL (1995, J Lipid Res 36(4):745-758) used immunogold light and electron microscopy to show that apolipoprotein E is abundantly expressed in rat adrenocortical zona fasciculata and zona reticularis cytoplasm and forms a cell-surface 'blanket' facilitating lipoprotein-cholesterol uptake. The study did not examine Alzheimer's disease, brain microtubules, tau phosphorylation, transthyretin, amyloid deposition, thyroid hormone, or estrogens.

## Dependent Claims
- [[CLM-0795 - cholesterol thyroid vitamin a drive protective steroidogen]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[alzheimers2]]) — Supports Peat's narrower mechanistic detail in alzheimers2#p46 that adrenocortical ApoE facilitates lipoprotein-cholesterol uptake for steroidogenesis, but does not test thyroid/vitamin A requirements for side-chain cleavage or adaptive hypercholesterolemia.
- [[CLM-0822 - alzheimers microtubule tau apoe transthyretin amyloid ster]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[alzheimers2]]) — Demonstrates only that ApoE coats rat adrenocortical cells to assist cholesterol uptake; Peat extrapolates this peripheral adrenal histology into an unsupported Alzheimer's cascade in which disrupted brain microtubule transport causes unused ApoE to deposit as amyloid and deplete neurosteroid pregnenolone.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #17): D. L. Williams, et al., "Cell surface 'blanket' of apolipoprotein E on rat adrenocortical cells," J. Lipid Res. 36(4), 745-758, 1995. "...the zona fasciculata cell is encircled or covered with apoE on all faces of the cell. ...this cell surface 'blanket' of apoE participates in the uptake of lipoprotein cholesterol by either the endocytic or selective uptake pathways."

## Retrieval Search Log
- `pubmed_search.py`: `Williams[Author] AND "blanket" AND "apolipoprotein E" AND 1995[dp]` → Retrieved verified PubMed abstract and PMID 7616121.
- `pubmed_search.py`: `Williams[au] AND "J Lipid Res"[ta] AND 1995[dp] AND 745[pg]` → Resolved Williams et al. (1995, J Lipid Res 36(4):745-758) to PMID 7616121 with abstract.
