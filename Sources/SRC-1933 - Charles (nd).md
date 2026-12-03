---
type: source
source_id: SRC-1933
first_author: Charles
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
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1933: Charles E. Brown-Séquard

## Bibliographic Metadata
- **Authors:** Charles
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unspecified inline historical mention of physiologist Charles-Édouard Brown-Séquard (1817-1894) regarding his 1889 self-injection of aqueous animal testicular extracts (originally reported in Comptes Rendus Soc Biol and The Lancet 1889). Original 1889 full text was not retrieved directly; notably, modern biochemical replication of Brown-Séquard's exact aqueous dog-testis extraction (Cussons et al., 2002, Med J Aust, PMID 12463999) demonstrated testosterone concentrations four orders of magnitude below physiological activity, attributing his reported rejuvenation to placebo.

## Dependent Claims
- [[CLM-0660 - free hormone hypothesis invalid protein bound and rbc t3 a]] (`explicitly_cited`, fidelity: `unretrievable`, in [[tissue-bound-estrogen]]) — Bare inline historical mention without a specific 1889 citation retrieved directly (metadata_only); notably, Peat's contention that Brown-Séquard's aqueous extract solubilized biologically active hormone is refuted by modern experimental replication (Cussons et al., 2002, PMID 12463999).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `search_web`: `"Brown-Séquard" 1889 testicular extract water "Lancet" OR "Comptes Rendus" "testosterone" solubility` → Confirmed 1889 historical publication metadata and modern biochemical replication showing negligible testosterone in aqueous testicular extract.
- `pubmed_search.py`: `"Brown-Sequard"[ti] AND (testicular OR testosterone) AND (water OR solubility OR placebo)` → Retrieved Cussons et al. (2002, Med J Aust, PMID 12463999) empirically replicating Brown-Sequard's aqueous extraction and finding testosterone 4 orders of magnitude below physiological threshold.
