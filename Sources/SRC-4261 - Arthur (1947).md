---
type: source
source_id: SRC-4261
first_author: Arthur
year: 1947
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
sole_source_claim_count: 1
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-4261: Arthur C. Guyton (and J. E. Hall), Textbook of Medical Physiology (1947-1956 and subsequent editions)

## Bibliographic Metadata
- **Authors:** Arthur
- **Year:** `1947` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `0` article(s)

## Verified Source Findings
Arthur C. Guyton (and later John E. Hall), Textbook of Medical Physiology (1st ed. 1956, W.B. Saunders [misdated 1947 in citation record]; through 14th ed. Elsevier). Canonical copyrighted medical physiology textbook whose Chapter 16 ('The Microcirculation and Lymphatic System') is corroborated by Guyton's primary reviews (Physiol Rev 1971, PMID 4950077; Circ Res 1966, PMIDs 5914853, 5928542). Contrary to Peat's adversarial caricature, Guyton explicitly taught that >99% of normal interstitial fluid is immobilized inside a proteoglycan-hyaluronan 'tissue gel' rather than empty open chambers, with slight subatmospheric free-fluid pressure (~ -3 mm Hg; -6 mm Hg by implanted capsule) maintained by lymphatic drainage against elastic collagen-proteoglycan matrix recoil.

## Dependent Claims
- [[CLM-1077 - critique of guyton subatmospheric interstitial pressure vs]] (`explicitly_cited`, fidelity: `unretrievable`, in [[physiology-texts-and-the-real-world]]) — Adversarial citation to a copyrighted medical textbook monograph (Guyton & Hall, Textbook of Medical Physiology, 1st ed. 1956 through 14th ed. Elsevier); because verbatim full book text is not open-access in scholarly APIs, fidelity is conservatively scored unretrievable under strict Rule 1 (and adversarial critiques are not scored as own-source contradictions per Rule 2). Note, however, that textbook chapter summaries and Guyton's companion primary papers (Physiol Rev 1971, PMID 4950077; Circ Res 1966, PMIDs 5914853, 5928542) demonstrate that Peat severely strawmans Guyton: Guyton himself explicitly taught the proteoglycan 'tissue gel' model of the interstitium rather than empty open fluid chambers.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `search_web`: `"Guyton" "Textbook of Medical Physiology" "Gel in the Interstitium" "proteoglycan filaments" "negative" "lymphatic"` → Confirmed 1st edition publication year (1956) and Chapter 16 teaching ('Gel in the Interstitium': proteoglycan filaments composed of 98% hyaluronic acid/2% protein immobilizing interstitial fluid as tissue gel, with lymphatic pumping maintaining negative interstitial fluid pressure); copyrighted book full text is not open-access in PubMed/PMC.
- `pubmed_search.py`: `(Guyton AC[au] AND "interstitial fluid pressure" AND (1963[dp] OR 1965[dp] OR 1966[dp] OR 1971[dp]))` → Confirmed Guyton's companion primary publications on interstitial fluid pressure and tissue gel mobility (PMIDs 4950077, 5914853, 5928542).
