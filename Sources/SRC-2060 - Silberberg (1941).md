---
type: source
source_id: SRC-2060
first_author: Silberberg
year: 1941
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
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2060: Silberberg (1941). M. Silberberg and R. Silberberg, Arch. Path. 31(1), 85-92, 1941. (Progesterone counteracts aging of bone in guinea pig.) M. Silberberg and R.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1941` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Silberberg M, Silberberg R (1941, Arch Pathol 31(1):85-92, 'Effects of progesterone on growing cartilage and bone in immature guinea pigs'; Peat's raw ref 14 also bundles Silberberg & Silberberg 1940 Growth 4(3):1305-14 and Coryn 1939). Bibliographically verified via Washington University institutional archives, but not indexed in PubMed and neither abstracts nor digitized open full texts were retrievable.

## Dependent Claims
- [[CLM-0551 - progesterone protects against calcification osteoporosis a]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[osteoporosis]]) — 1941 Archives of Pathology paper verified bibliographically (note title concerns growing epiphyseal cartilage/bone in immature guinea pigs), but primary abstract and full text were not retrievable.
- [[CLM-0608 - thyroid t3 copper cytochrome oxidase stimulate bone format]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[osteoporosis]]) — 1939–1941 Arch Pathol / Growth / Annales d'anatomie pathol papers lack PubMed indexing, abstracts, and digitized open full text (metadata_only); cannot verify Peat's claim that excessive thyroid doses prevented age-related joint disease in rats.

## Raw Citations in Peat's Articles
- [[osteoporosis]] (ref #14): M. Silberberg and R. Silberberg, Arch. Path. 31(1), 85-92, 1941. (Progesterone counteracts aging of bone in guinea pig.) M. Silberberg and R. Silberberg, Growth 4(3), 1305-14, 1940. (Decreased severity and incidence of old-age changes in the joints of normal mice.) G. Coryn, "Recherche experimentale sur l'influence des glands endocrines sur l'histologie du cartilage de conjugaison," Annales d'anatomie pathol. 16, 27, 1939.

## Retrieval Search Log
- `pubmed_search.py`: `Silberberg[Author] AND 1941[dp]` → Only returned a different 1941 Am J Pathol paper (PMID 19970553 on anterior pituitary extracts); Arch Pathol 31:85-92 not indexed on PubMed.
- `search_web`: `"Silberberg" 1941 "Effects of progesterone on growing cartilage and bone in immature guinea pigs" "Arch" results OR ossification OR aging` → Verified title and bibliographic citation via wustl.edu bibliography; no digitized abstract or full text retrievable.
- `pubmed_search.py`: `Silberberg[au] AND (progesterone OR thyroid OR joint) AND 1939:1945[dp]` → Only returned an unrelated 1941 Am J Pathol hypophysis paper (PMID 19970553); Arch Pathol 31:85-92 and Growth 1940 are not indexed in PubMed.
- `search_web`: `"Silberberg" "1941" "Arch. Path" "85-92" progesterone OR "Growth" "1940" "1305" joint` → Confirmed Washington University archival citation metadata for Silberberg & Silberberg (1941) Arch Pathol 31:85-92; no open abstract or full text available.
