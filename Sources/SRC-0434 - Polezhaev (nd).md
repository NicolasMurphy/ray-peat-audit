---
type: source
source_id: SRC-0434
first_author: Polezhaev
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
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0434: L.V. Polezhaev

## Bibliographic Metadata
- **Authors:** L
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline mention of Soviet developmental biologist L. V. Polezhaev in meat-physiology-stress paragraph 25 without a specific publication, title, year, or bibliography entry. PubMed confirms Polezhaev's general corpus on tissue regeneration and 'regeneration by induction' (e.g., Ontogenez 1975 PMID 768857; Sov J Dev Biol 1975 PMID 1124421; Zh Obshch Biol 1966 PMID 6004426), where Polezhaev reviewed morphallaxis, epimorphosis, and inductive regeneration in cranial bone and myocardium while noting mechanisms remained unclear, without linking induction to polyamines.

## Dependent Claims
- [[CLM-0437 - polyamines stress tissue stimulants biphasic healing vs by]] (`explicitly_cited`, fidelity: `unretrievable`, in [[meat-physiology-stress]]) — Peat names L. V. Polezhaev inline without citing a specific study, chapter, or bibliography entry, precluding paper-level fidelity verification (Polezhaev's indexed regeneration-by-induction reviews did not attribute regenerative induction or stem-cell activation to polyamines or energy-dependent bystander carcinogenesis).
- [[CLM-0660 - free hormone hypothesis invalid protein bound and rbc t3 a]] (`explicitly_cited`, fidelity: `unretrievable`, in [[tissue-bound-estrogen]]) — Bare inline name mention without a specific publication title, year, or volume (metadata_only); Polezhaev's mammalian regeneration literature is unrelated to the free-hormone hypothesis or thyroid/progesterone blood assays.
- [[CLM-0880 - adult organs and oocytes undergo continuous streaming rege]] (`explicitly_cited`, fidelity: `unretrievable`, in [[adaptive-substance]]) — Author-only inline mention ('Polezhaev') without a specific bibliographic citation; full source text not retrievable for fidelity audit.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Polezhaev[Author] AND regeneration` → Confirmed PubMed-indexed regeneration literature by LV Polezhaev (e.g., PMIDs 768857, 1124421, 6126968); no specific paper cited by Peat.
- `search_web`: `"Polezhaev" regeneration "Filatov" tissue therapy cell transplantation` → Confirmed historical biography and mammalian inductive regeneration work of L.V. Polezhaev.
- `search_web`: `"Polezhaev" "Loss and Restoration of Regenerative Capacity in Tissues and Organs of Animals" 1972` → Confirmed L.V. Polezhaev's monograph on regeneration and tissue dedifferentiation (Harvard Univ Press 1972); bare inline mention lacks specific paper/page citation.
- `pubmed_search.py`: `(Filatov VP[au] AND tissue therapy) OR (Polezhaev LV[au] AND regeneration)` → Confirmed PubMed records for Polezhaev LV (PMID 768857, 1975; PMID 1124421, 1975; PMID 6004426, 1966), though Peat cited no specific article or monograph.
