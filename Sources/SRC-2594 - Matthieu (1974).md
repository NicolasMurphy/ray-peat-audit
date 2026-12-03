---
type: source
source_id: SRC-2594
first_author: Matthieu
year: 1974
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
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2594: Matthieu (1974). 17) J. M. Matthieu, et al., Ann Endoc. 1974.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1974` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Cited by Peat as 'J. M. Matthieu, et al., Ann Endoc. 1974' without title or pages. No 1974 paper by J. M. Matthieu in Annales d'Endocrinologie exists in PubMed/MEDLINE or OpenAlex. Matthieu's 1974 papers addressed myelin glycoproteins in Quaking/Jimpy mice and hexachlorophene intoxication (J Neurochem, Dev Biol, Brain Res, Exp Neurol), whereas his landmark rat neonatal hypothyroidism myelin study appeared in Brain Research in 1975 (Matthieu JM, Reier PJ, Sawchak JA, Brain Res 1975, PMID 164260), showing a 40% reduction in myelin yield.

## Dependent Claims
- [[CLM-0847 - oligodendrocyte thyroid pregnenolone failure and respirato]] (`explicitly_cited`, fidelity: `unretrievable`, in [[multiple-sclerosis]]) — No 'J. M. Matthieu et al., Ann Endoc. 1974' article exists in PubMed, OpenAlex, or web indices (likely a misattributed citation for Matthieu et al., Brain Res 1975, PMID 164260, which documented reduced rat myelin yield in neonatal hypothyroidism).

## Raw Citations in Peat's Articles
- [[multiple-sclerosis]] (ref #17): 17) J. M. Matthieu, et al., Ann Endoc. 1974.

## Retrieval Search Log
- `pubmed_search.py`: `(Matthieu[au] OR Mathieu[au]) AND "Ann Endocrinol"[ta] AND 1970:1980[dp]` → Zero PubMed hits for Matthieu/Mathieu in Annales d'Endocrinologie during 1970-1980.
- `pubmed_search.py`: `Matthieu[au] AND 1974[dp]` → All five 1974 Matthieu papers were in J Neurochem, Dev Biol, Brain Res, or Exp Neurol (none on thyroid or in Ann Endocrinol); separate search found Matthieu et al. 1975 Brain Res (PMID 164260) on neonatal hypothyroidism and myelin.
- `search_web`: `"Matthieu" "1974" "Annales d'Endocrinologie" OR "Ann. Endoc." thyroid myelin` → Only returned Peat's own raypeat.com essay; no independent bibliographic record for a 1974 Matthieu Ann Endocrinol paper exists.
