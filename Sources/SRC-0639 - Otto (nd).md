---
type: source
source_id: SRC-0639
first_author: Otto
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
dependent_claim_count: 7
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0639: Otto Warburg

## Bibliographic Metadata
- **Authors:** Otto
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `7` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare author-name-only inline attribution to Otto Warburg without a specific paper title, year, journal, or page citation. While Warburg's historical 1920s–1956 body of work on tumor aerobic glycolysis/anoxia and flavin respiratory enzymes is well known, no single verifiable bibliographic publication is specified by Peat.

## Dependent Claims
- [[CLM-0406 - cancer primary mitochondrial respiratory defect preceding]] (`explicitly_cited`, fidelity: `unretrievable`, in [[lactate]]) — Author-only inline mention of Otto Warburg without a specific cited work (metadata_only).
- [[CLM-0469 - mutations neither sufficient nor necessary tissue cancer]] (`explicitly_cited`, fidelity: `pending`, in [[adaptive-substance]])
- [[CLM-0471 - lactic acid excitatory inflammatory angiogenic cancer]] (`explicitly_cited`, fidelity: `pending`, in [[rosacea-inflammation-aging]])
- [[CLM-0499 - mitochondrial pyruvate oxidation defect cancer dca pdh]] (`explicitly_cited`, fidelity: `unretrievable`, in [[sugar-issues]]) — Unnamed inline historical attribution to Otto Warburg without a specific paper/edition, and Warburg's 1956 Science paper has metadata only on PubMed (no abstract or open full text retrieved).
- [[CLM-0733 - estrogen dominance increases with aging driving degenerati]] (`explicitly_cited`, fidelity: `unretrievable`, in [[prostate-cancer]]) — Bare author-level reference to Otto Warburg without a specific work or retrievable primary text supporting either estrogen dominance in aging or the specific atrophy-before-cancer quotation (metadata_only).
- [[CLM-0959 - rosacea systemic mitochondrial energy defect hyperemia fib]] (`explicitly_cited`, fidelity: `unretrievable`, in [[rosacea-inflammation-aging]]) — Bare name-only attribution to Otto Warburg without a specific verifiable article or book citation for his observations on tumor anoxia/atrophy.
- [[CLM-0960 - riboflavin light destruction mitochondrial respiration cor]] (`explicitly_cited`, fidelity: `unretrievable`, in [[rosacea-inflammation-aging]]) — Bare name-only attribution to Otto Warburg without a specific verifiable article or page citation for riboflavin deficiency inducing aerobic glycolysis.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Warburg[au] AND 1956[dp] AND Science[ta]` → Confirmed Warburg 1956 Science PMIDs 13298683 and 13351639 (both metadata-only without PubMed abstracts).
- `search_web`: `"Szent-Györgyi" OR "Szent-Gyorgyi" "Bioenergetics" 1957 structured water living state OR "Otto Warburg" tissue atrophy cancer` → Confirmed Warburg's respiratory-injury carcinogenesis framework; no specific primary passage on 'all carcinogenic factors cause tissue atrophy' retrieved.
- `pubmed_search.py`: `Warburg[Author] AND "On the origin of cancer cells" AND 1956[dp]` → Confirmed PubMed metadata for Warburg O (1956, Science 123:309-314, PMID 13298683, abstract=null); no specific citation given by Peat.
- `pubmed_search.py`: `Warburg O[au] AND 1956[dp] AND Science[ta]` → Confirmed Warburg's historical publications; no specific work cited in lactate p54.
- `batch_input_inspection`: `SRC-0639 canonical_citation and raw_peat_refs in rosacea-inflammation-aging` → Confirmed bare inline name reference ('Otto Warburg') with zero bibliography entries, year, or specific article title; cannot score single-source citation fidelity.
