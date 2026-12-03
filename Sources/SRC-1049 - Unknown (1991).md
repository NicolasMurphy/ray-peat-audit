---
type: source
source_id: SRC-1049
first_author: Unknown
year: 1991
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0891-5849(91)90142-p
pmid: 1663903
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/1663903/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1049: Unknown (1991). Z. Maskos and W. H. Koppenol, "Oxyradicals and multivitamin tablets," Free Radical Biol. & Med. 11, 669-670, 1991.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1991` | **Venue:** Unknown
- **Identifiers:** PMID `1663903` | DOI `10.1016/0891-5849(91)90142-p` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/1663903/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Maskos Z & Koppenol WH (1991, Free Radic Biol Med 11(6):609-610 [Peat misprinted pages as 669-670], PMID 1663903, DOI 10.1016/0891-5849(91)90142-p, 'Oxyradicals and multivitamin tablets'). Bibliographic record verified via PubMed and OpenAlex, but neither PubMed nor OpenAlex contains an abstract and the two-page ScienceDirect communication is paywalled without directly retrieved full text.

## Dependent Claims
- [[CLM-0600 - added reactive iron in grains multivitamins iron pans dest]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[iron-dangers]]) — Verified bibliographic indexing (PMID 1663903, DOI 10.1016/0891-5849(91)90142-p; actual pages 609-610), but neither abstract nor primary full text was directly retrieved (metadata_only).

## Raw Citations in Peat's Articles
- [[iron-dangers]] (ref #18): Z. Maskos and W. H. Koppenol, "Oxyradicals and multivitamin tablets," Free Radical Biol. & Med. 11, 669-670, 1991.

## Retrieval Search Log
- `pubmed_search.py`: `Maskos[Author] AND Koppenol[Author] AND multivitamin` → Verified PMID 1663903 and DOI 10.1016/0891-5849(91)90142-p (pages 609-610, not 669-670); PubMed abstract is null.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1016/0891-5849(91)90142-p` → Verified OpenAlex record W2075640267; abstract is null and full text is paywalled.
