---
type: source
source_id: SRC-3588
first_author: Hans
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1136/bmj.2.4637.1129
pmid: 15396087
pmcid: PMC2051665
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/15396087/"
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

# SRC-3588: Hans Selye (rat adrenal exhaustion causing arthritis and degenerative diseases)

## Bibliographic Metadata
- **Authors:** Hans
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `15396087` | DOI `10.1136/bmj.2.4637.1129` | PMCID `PMC2051665`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/15396087/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Inline mention of Hans Selye's rat arthritis work in tissue-destruction paragraph 12 (no bibliography). PubMed confirms Selye's seminal arthritis papers (Selye 1949, Br Med J 2(4637):1129-1135, PMID 15396087, PMC2051665; Coutu & Selye 1950, Rev Can Biol, PMID 14776346; Ducommun, Jacot, Coutu, Koch & Selye 1952, Rev Can Biol, PMID 12994322), without PubMed abstracts (and PMC BioC full-text endpoint blocked by policy). Secondary bibliographic summaries note Selye induced experimental arthritis in rats via mineralocorticoid (desoxycorticosterone acetate, DOCA) overdosage, which glucocorticoids (cortisone) antagonized.

## Dependent Claims
- [[CLM-0967 - thyroid hypoglycemia adrenal axis drives stress cortisone]] (`explicitly_cited`, fidelity: `unretrievable`, in [[tissue-destruction]]) — Bare inline citation to Selye's rat arthritis experiments without a bibliography entry; Selye's 1949-1952 arthritis papers in PubMed (e.g., PMID 15396087) contain metadata only without retrievable abstract or full text.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Selye[au] AND arthritis AND (desoxycorticosterone OR cortisone OR adrenal)` → Confirmed PubMed metadata for Selye 1949 BMJ (PMID 15396087, PMC2051665), Coutu & Selye 1950 (PMID 14776346), and Ducommun et al. 1952 (PMID 12994322); all lack PubMed abstracts.
- `search_web`: `"Selye" "1949" "Further studies concerning the participation of the adrenal cortex in the pathogenesis of arthritis" "desoxycorticosterone" OR "cortisone"` → Confirmed bibliographic context of Selye's 1949 BMJ paper (mineralocorticoid DOCA excess vs glucocorticoid cortisone antagonism); primary full text not directly retrieved.
