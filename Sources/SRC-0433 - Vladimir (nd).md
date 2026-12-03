---
type: source
source_id: SRC-0433
first_author: Vladimir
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

# SRC-0433: Vladimir Filatov

## Bibliographic Metadata
- **Authors:** Vladimir
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline mention of Soviet ophthalmologist Vladimir P. Filatov (1875-1956) in meat-physiology-stress paragraph 25 with no specific publication, year, or bibliography entry. PubMed indexes historical titles by Filatov on 'tissue therapy' and preserved tissue implantation (e.g., Med Gen Fr 1951, PMID 14815007; Am Rev Sov Med 1946, PMID 20985828; Surg Clin North Am 1959, PMID 13635278), none of which have indexed abstracts or open digitized full text in PubMed/PMC.

## Dependent Claims
- [[CLM-0437 - polyamines stress tissue stimulants biphasic healing vs by]] (`explicitly_cited`, fidelity: `unretrievable`, in [[meat-physiology-stress]]) — Peat cites Vladimir Filatov only by name inline without referencing a specific publication, and Filatov's 1940s-1950s Soviet tissue-therapy papers indexed on PubMed lack abstracts or open full text; fidelity to a specific primary paper cannot be audited (and Filatov's historical 'biogenic stimulators' hypothesis never chemically identified those factors as polyamines).
- [[CLM-0880 - adult organs and oocytes undergo continuous streaming rege]] (`explicitly_cited`, fidelity: `unretrievable`, in [[adaptive-substance]]) — Author-only inline mention ('Filatov') without a specific paper, book, or page citation; cannot audit citation fidelity against a specific source text.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Filatov VP[au] AND tissue therapy` → Confirmed MEDLINE indexing of Filatov VP on tissue therapy (PMID 14815007, 1951); no specific work cited by Peat.
- `pubmed_search.py`: `(Filatov VP[au] AND tissue therapy) OR (Polezhaev LV[au] AND regeneration)` → Confirmed historical PubMed bibliographic entries for Filatov VP (PMID 14815007, 1951; PMID 20985828, 1946; PMID 13635278, 1959), all lacking abstracts; no specific work was cited by Peat.
