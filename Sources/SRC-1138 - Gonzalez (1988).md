---
type: source
source_id: SRC-1138
first_author: Gonzalez
year: 1988
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: unretrievable
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1138: Gonzalez, 1988

## Bibliographic Metadata
- **Authors:** Gonzalez
- **Year:** `1988` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
No 1988 publication by 'Gonzalez' on fish-oil oxidation or 48-hour degradation with antioxidants could be found in PubMed or web indices (inline-only citation absent from fishoil bibliography). Likely a date/author conflation of two real J Nutr papers: Fritsche KL & Johnston PV (1988, J Nutr 118(4):425-426, PMID 3357057, showing 12-fold peroxide rise within 48h in antioxidant-free menhaden-oil rodent diets) and Gonzalez MJ et al. (1992, J Nutr 122(11):2190-2195, PMID 1432259, showing purified mouse fish-oil diets oxidized at 24-72h even with 100x BHT).

## Dependent Claims
- [[CLM-0628 - fish oil antiinflammatory effects driven by prostaglandin]] (`explicitly_cited`, fidelity: `unretrievable`, in [[fishoil]]) — No 1988 Gonzalez fish-oil oxidation paper exists in PubMed/web (unretrievable as cited); likely misdates Gonzalez et al. 1992 (PMID 1432259) and conflates it with Fritsche & Johnston 1988 (PMID 3357057).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Gonzalez MJ[au] AND (fat OR lipid OR "fish oil" OR "corn oil" OR antioxidant OR peroxidation) AND 1988:1995[dp]` → No 1988 Gonzalez fish-oil oxidation paper exists; identified Gonzalez MJ et al. 1992 J Nutr (PMID 1432259) on fish-oil diet peroxidation with added antioxidants.
- `pubmed_search.py`: `Fritsche KL[au] AND Johnston[au] AND 1988[dp]` → Identified Fritsche & Johnston 1988 J Nutr (PMID 3357057) demonstrating 12-fold peroxide rise within 48h without antioxidants (prevented by 0.02% TBHQ).
- `search_web`: `"Gonzalez" 1988 OR 1991 "fish oil" antioxidant 48 hours lipid peroxidation "Klein" 1990` → Confirmed no 1988 Gonzalez fish-oil paper; literature matches Fritsche & Johnston 1988 and Gonzalez et al. 1992.
