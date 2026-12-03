---
type: source
source_id: SRC-1033
first_author: World
year: null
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

# SRC-1033: World Health Organization (1960s)

## Bibliographic Metadata
- **Authors:** World
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline attribution to 'the World Health Organization' in 'the 1960s' allegedly finding a 'great increase in the death rate from infectious diseases, especially malaria' when iron supplements were given to anemic Africans. No title, report number, year, or bibliography entry was provided. Targeted PubMed and web searches found no 1960s WHO African iron-supplementation mortality study (a 1960 WHO Bulletin report from Mauritius, PMID 20604074, actually recommended dietary iron fortification); the famous early African iron-repletion/malaria reactivation observations were independent academic studies by Masawe et al. (1974) in Tanzania and Murray et al. (1978) in Somali nomads, followed later by the Pemba/Zanzibar RCT (Sazawal et al., 2006).

## Dependent Claims
- [[CLM-0591 - iron regulation central immune defense excess iron increas]] (`explicitly_cited`, fidelity: `unretrievable`, in [[iron-dangers]]) — No specific 1960s WHO document is cited or retrievable after PubMed and web searches; Peat appears to conflate later independent African iron-repletion/malaria studies (e.g., Masawe et al. 1974; Murray et al. 1978) with a '1960s WHO' study.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `("World Health Organization" OR WHO) AND iron AND malaria AND (1960:1975[dp])` → No 1960s WHO African iron-supplementation infectious-mortality study found; 1960 WHO Bulletin paper (Stott, PMID 20604074) instead advocated oral iron enrichment for anemia in Mauritius.
- `search_web`: `"World Health Organization" 1960s iron supplements Africa malaria mortality OR Murray 1978 iron malaria Africa` → Confirmed WHO promoted iron supplementation in the 1960s and published Scrimshaw/Taylor/Gordon 1968 monograph on nutrition and infection, while the seminal African iron-repletion malaria-activation study was Murray et al. (1978, BMJ) rather than a 1960s WHO mortality trial.
- `search_web`: `"World Health Organization" "1960s" OR "1968" OR "1969" "iron" "malaria" Africa death rate OR mortality` → No 1960s WHO iron-supplementation trial reporting increased infectious mortality in Africa located.
