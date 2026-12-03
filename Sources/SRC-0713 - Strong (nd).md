---
type: source
source_id: SRC-0713
first_author: Strong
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

# SRC-0713: Strong

## Bibliographic Metadata
- **Authors:** Strong
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare surname-only inline attribution ('Strong') with no year, title, or journal. Historical searches identify Leonell C. Strong (developer of the C3H mammary-tumor-prone inbred mouse strain; 60-year review in Cytobios 1980, PMID 6260434, plus collaborations with F. H. J. Figge such as Science 1941 PMID 17836030 and Cancer Res 1946 PMID 20994198), but no specific study by Strong demonstrating that progesterone opposes mouse mammary tumor virus (MMTV) expression is identifiable from Peat's citation.

## Dependent Claims
- [[CLM-0521 - estrogen progesterone oppose mammary tumor virus expressio]] (`explicitly_cited`, fidelity: `unretrievable`, in [[estrogen-progesterone-cancer]]) — Peat cites only the surname 'Strong' ('as studied by Strong, Figge, and others for about 40 years') without specifying a paper, year, or journal; no verifiable primary article by L.C. Strong demonstrating progesterone suppression of MMTV expression could be retrieved.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `(Strong LC[au] AND mammary AND (estrogen OR progesterone OR virus))` → Returned Strong LC 1980 Cytobios review (PMID 6260434) and Knudson/Strong/Anderson 1973 (PMID 4351406); no specific Strong paper testing estrogen vs. progesterone regulation of MMTV expression was identified.
- `pubmed_search.py`: `(Strong[au] AND Figge[au]) OR (Strong[au] AND 1935:1965[dp] AND mammary AND (estrogen OR progesterone OR milk))` → Returned Strong & Figge 1941 Science (Harderian gland fluorescence, PMID 17836030) and 1946 Cancer Res (diet/methylcholanthrene, PMID 20994198), plus unrelated clinical papers by J.A. Strong; no retrievable primary study matching Peat's specific MMTV estrogen/progesterone claim.
- `search_web`: `"Strong" "Figge" "mammary tumor virus" OR "mammary cancer" "progesterone" "estrogen" C3H` → Confirmed L.C. Strong developed the C3H strain and collaborated with F.H.J. Figge on C3H/Fg sublines and porphyrin fluorescence; no specific paper by Strong establishing progesterone inhibition of MMTV expression was identified.
