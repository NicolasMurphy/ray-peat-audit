---
type: source
source_id: SRC-1234
first_author: Campanella
year: 1974
journal_or_venue: Rivista di patologia nervosa e mentale
source_type: journal_article
doi: null
pmid: 4470265
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4470265/"
language: ita
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1234: Campanella (1974). [Uptake and release of C14-dopamine in platelets of normal subjects and in patients with Parkinson's syndrome (author's transl)]. Rivista di patologia nervosa e mentale.

## Bibliographic Metadata
- **Authors:** Campanella G, Yamada K, Butterworth R, Barbeau A
- **Year:** `1974` | **Venue:** Rivista di patologia nervosa e mentale
- **Identifiers:** PMID `4470265` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4470265/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** ita / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Raw Peat reference is 'Neurol. 1974; 24:392. Preliminary study of glycine administration in patients with spasticity. Barbeau A.'—a 1974 American Academy of Neurology conference abstract in Neurology Vol. 24, p. 392 that is not independently indexed in PubMed and whose verbatim abstract text is unavailable online. Note: automated database ingestion erroneously attached PMID 4470265 (Campanella G, Yamada K, Butterworth R, Barbeau A, 1974, Riv Patol Nerv Ment, an unrelated Italian paper on platelet C14-dopamine uptake in Parkinson's disease).

## Dependent Claims
- [[CLM-0651 - glycine gelatin neuroinhibitory sleep stroke epilepsy spas]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[gelatin]]) — Original 1974 Neurology conference abstract (Barbeau A, Neurology 24:392) is unindexed in PubMed and verbatim text could not be retrieved (DB PMID 4470265 is an unrelated Campanella/Barbeau Parkinson's platelet paper); fidelity cannot be verified from title/metadata alone.

## Raw Citations in Peat's Articles
- [[gelatin]] (ref #2): Neurol. 1974; 24:392. Preliminary study of glycine administration in patients with spasticity. Barbeau A.

## Retrieval Search Log
- `pubmed_search.py`: `Barbeau[au] AND glycine[ti] AND spasticity[ti]` → Zero PubMed hits for Barbeau 1974 Neurology 24:392 meeting abstract; confirmed DB PMID 4470265 is a mis-mapped Italian Parkinson's platelet paper.
- `search_web`: `"Preliminary study of glycine administration in patients with spasticity" Barbeau 1974 Neurology` → Confirmed bibliographic existence of Barbeau A (1974, Neurology 24:392) conference abstract on oral glycine in spasticity via secondary citations, but no verbatim abstract or full text is retrievable.
