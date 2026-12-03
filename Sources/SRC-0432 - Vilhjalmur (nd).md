---
type: source
source_id: SRC-0432
first_author: Vilhjalmur
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1001/jama.1918.02600470013006
pmid: null
pmcid: null
canonical_url: "https://doi.org/10.1001/jama.1918.02600470013006"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0432: Vilhjalmur Stefansson (polar expedition observations)

## Bibliographic Metadata
- **Authors:** Vilhjalmur
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `10.1001/jama.1918.02600470013006` | PMCID `none`
- **URL:** https://doi.org/10.1001/jama.1918.02600470013006
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `0` article(s)

## Verified Source Findings
Vilhjálmur Stefánsson (1918, JAMA 71(21):1715-1718, 'Observations on Three Cases of Scurvy', DOI 10.1001/jama.1918.02600470013006). Bibliographic metadata and opening paragraph (describing the 1916-1917 Canadian Arctic Expedition winter on Melville Island living on fresh/dried musk-ox, reindeer, seal, and bear meat) verified live via OpenAlex; pre-MEDLINE 1918 article is not indexed in PubMed and full four-page text was not directly retrieved.

## Dependent Claims
- [[CLM-0436 - fresh meat prevents scurvy more effectively than stored pr]] (`explicitly_cited`, fidelity: `unretrievable`, in [[meat-physiology-stress]]) — Bibliographic record and opening excerpt of Stefansson's 1918 JAMA report were verified via OpenAlex (metadata_only), but the complete 1918 paper and book accounts of his polar expeditions were not directly retrieved to audit exact comparative claims verbatim.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Stefansson[Author] AND scurvy` → Pre-MEDLINE 1918 JAMA article by Stefansson not indexed in PubMed.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1001/jama.1918.02600470013006` → Confirmed bibliographic record (JAMA 1918;71(21):1715-1718) and opening excerpt describing the 1916-1917 Melville Island winter meat diet; full text not directly read.
