---
type: source
source_id: SRC-1227
first_author: Katherina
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
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1227: Katherina Dalton

## Bibliographic Metadata
- **Authors:** Katherina
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline attribution to British physician Dr. Katharina Dalton in gelatin P43 (absent from bottom bibliography). PubMed confirms Dalton published clinical papers on premenstrual syndrome and progesterone therapy (e.g., Greene & Dalton 1953 BMJ PMID 13032605; Dalton 1954 BMJ PMID 13199382; Dalton 1990 Med Hypotheses PMID 2192240), but Peat cites no specific paper or book documenting progesterone preventing premenstrual spontaneous bruising.

## Dependent Claims
- [[CLM-0649 - stress estrogen and cortisol cause capillary fragility clo]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Bare author name without a specific cited article or monograph; no identifiable peer-reviewed Dalton trial on progesterone preventing premenstrual bruising can be retrieved to score fidelity.
- [[CLM-0840 - thyroid pregnenolone progesterone protein ms remyelination]] (`explicitly_cited`, fidelity: `unretrievable`, in [[multiple-sclerosis]]) — Author-only inline mention ('Katherina Dalton's work with progesterone') without a specific bibliographic citation; no peer-reviewed Dalton study on MS or Devic's disease exists in PubMed (metadata_only).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Dalton K[au] AND progesterone[tiab]` → Confirmed Katharina Dalton's PMS and prenatal progesterone publications; no single work cited by Peat.
- `pubmed_search.py`: `Dalton K[au] AND ("multiple sclerosis" OR neurological OR optic OR paralysis)` → Zero hits authored by Katharina Dalton on multiple sclerosis, neuromyelitis optica/Devic's disease, or demyelination (all hits belonged to other authors named K. Dalton).
- `search_web`: `"Katharina Dalton" progesterone "multiple sclerosis" OR "premenstrual syndrome" PubMed OR BMJ` → Confirmed Dalton's career focused on PMS and postnatal depression; no clinical trial or peer-reviewed MS treatment study identified.
- `pubmed_search.py`: `Dalton K[au] AND (toxaemia OR toxemia OR bruising OR premenstrual) AND progesterone` → Confirmed Dalton's PMS/progesterone publications on PubMed; none specifically indexed for premenstrual spontaneous bruising.
- `search_web`: `"Katharina Dalton" bruising premenstrual progesterone OR "spontaneous bruising" Dalton` → No primary peer-reviewed Dalton study on premenstrual bruising identified; web mentions trace back largely to raypeat.com.
