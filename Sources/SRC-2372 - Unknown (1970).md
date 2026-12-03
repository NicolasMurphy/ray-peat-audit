---
type: source
source_id: SRC-2372
first_author: Unknown
year: 1970
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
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

# SRC-2372: Unknown (1970). A. I. Zotin, "Aging and rejuvenation from the standpoint of the thermodynamics of irreversible processes," Priroda 9, 49-55, 1970. [The proc.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1970` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Zotin AI (1970, Priroda 9:49-55, 'Aging and rejuvenation from the standpoint of the thermodynamics of irreversible processes'). Soviet non-MEDLINE popular-science/theoretical biology paper proposing that somatic aging involves decreasing specific entropy production while oogenesis/regeneration reverses entropy production. Bibliographic record and conceptual scope confirmed via secondary references; original 1970 Russian text not directly retrieved, and it does not establish estrogen-induced water-structure disordering.

## Dependent Claims
- [[CLM-0813 - aging not closed system entropy increase water disorder re]] (`explicitly_cited`, fidelity: `unretrievable`, in [[alzheimers]]) — Original 1970 Russian Priroda article (No. 9, pp. 49-55) is not indexed in PubMed and no digitized primary text/abstract could be retrieved; note that in Zotin's peer-reviewed English synthesis (PMID 9449468, audited under SRC-3618), Zotin specifies declining 'specific entropy production' (metabolic heat/respiration rate) rather than state entropy.
- [[CLM-0814 - estrogen increases water disorder driving dedifferentiatio]] (`explicitly_cited`, fidelity: `unretrievable`, in [[alzheimers]]) — 1970 Russian Priroda article verified bibliographically only (metadata_only); original Russian full text was not directly retrieved to audit Peat's translation or linkage to estrogen.

## Raw Citations in Peat's Articles
- [[alzheimers]] (ref #5): A. I. Zotin, "Aging and rejuvenation from the standpoint of the thermodynamics of irreversible processes," Priroda 9, 49-55, 1970. [The process of aging "...is manifested by a decrease in entropy and...also by a continuous decrease in the rate of heat production.. The organism exhibits two types of approaches to a steady state: (i) constitutive movement of the system to the final steady state and (ii) inducible return of the system to the current steady state after deviating under the influence of internal or external factors. Oogenesis represents a constitutive deviation from the steady state; entropy reaches a level sufficient for the start of development and passage of the living system into the state of constitutive approach to the final steady state. From the standpoint of the thermodynamic theory of development, oogenesis reflects the process of regeneration of the system. In all other stages of life there is only the aging process accompanied by a decrease in entropy."

## Retrieval Search Log
- `pubmed_search.py`: `Zotin[Author] AND (entropy OR thermodynamics OR aging)` → Found peer-reviewed Zotin papers (PMID 9449468, 4915713, 4576705), but Priroda 1970 No. 9 is not indexed in PubMed.
- `search_web`: `"Aging and rejuvenation from the standpoint of the thermodynamics of irreversible processes" Zotin 1970 Priroda` → Confirmed bibliographic existence of Zotin (1970) Priroda 9:49-55 via secondary citations, but no digitized original article or abstract retrieved.
- `search_web`: `"Zotin" 1970 "Priroda" "Aging and rejuvenation" OR "oogenesis" thermodynamics entropy` → Confirmed bibliographic citation and irreversible-thermodynamics ontogenesis framework of A.I. Zotin (1970 Priroda); original 1970 Russian text not retrieved.
