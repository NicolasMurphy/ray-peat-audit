---
type: source
source_id: SRC-1047
first_author: Ozsoylu
year: 1994
journal_or_venue: null
source_type: journal_article
doi: 10.1159/000204327
pmid: 8091940
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8091940/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1047: Ozsoylu (1994). M. Bartal, et al., "Lipid peroxidation in iron deficiency anemia--Reply," Acta Haematol. 91(3), 170, 1994.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1994` | **Venue:** Unknown
- **Identifiers:** PMID `8091940` | DOI `10.1159/000204327` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8091940/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bartal M, Mazor D, Dvilansky A, Meyerstein N (1994, Acta Haematol 91(3):170, DOI 10.1159/000204327, indexed under PMID 8091940 together with S. Ozsoylu's comment). One-page correspondence reply ('Lipid peroxidation in iron deficiency anemia--Reply') with no PubMed abstract and paywalled Karger text. Notably, the underlying 1993 primary study by the same authors (Bartal et al., Acta Haematol 1993, PMID 8285025) actually reported that red blood cells from IRON-DEFICIENT anemia patients—not iron-overloaded patients—had decreased antioxidant enzymes and heightened susceptibility to in vitro oxidative stress and malondialdehyde (MDA) formation.

## Dependent Claims
- [[CLM-0599 - anemia rarely iron deficiency thyroid estrogen hemolytic i]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[iron-dangers]]) — Bibliographic record for the 1994 1-page reply (Acta Haematol 91(3):170, PMID 8091940, DOI 10.1159/000204327) is confirmed as metadata_only with no retrievable abstract or open full text, so direct fidelity is scored unretrievable per strict Rule 1 (though Bartal et al.'s preceding 1993 study, PMID 8285025, actually found enhanced oxidative lipid peroxidation susceptibility in iron-DEFICIENT rather than iron-replete erythrocytes).

## Raw Citations in Peat's Articles
- [[iron-dangers]] (ref #2): M. Bartal, et al., "Lipid peroxidation in iron deficiency anemia--Reply," Acta Haematol. 91(3), 170, 1994.

## Retrieval Search Log
- `pubmed_search.py`: `(Bartal[au] AND "Acta Haematol"[ta] AND 1994[dp]) OR (Bartal[au] AND "iron deficiency" AND peroxidation)` → Retrieved Bartal et al. 1993 primary paper (PMID 8285025, abstract showing IDA erythrocytes are more susceptible to oxidative stress) and confirmed the 1994 Acta Haematol 91(3):170 exchange is indexed under PMID 8091940 with no abstract.
- `search_web`: `"10.1159/000204327" "Ozsoylu" OR "Bartal" abstract OR text` → Confirmed Karger correspondence DOI 10.1159/000204327 (Acta Haematol 1994;91(3):170) has no structured abstract or open-access full text.
