---
type: source
source_id: SRC-2749
first_author: Michon
year: 1967
journal_or_venue: "Archives of ophthalmology (Chicago, Ill. : 1960)"
source_type: journal_article
doi: 10.1001/archopht.1967.00980020806019
pmid: 6067381
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/6067381/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2749: Michon (1967). Cholinesterase in the lens. Archives of ophthalmology (Chicago, Ill. : 1960).

## Bibliographic Metadata
- **Authors:** Michon J Jr, Kinoshita JH
- **Year:** `1967` | **Venue:** Archives of ophthalmology (Chicago, Ill. : 1960)
- **Identifiers:** PMID `6067381` | DOI `10.1001/archopht.1967.00980020806019` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/6067381/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Michon J Jr, Kinoshita JH (1967, Arch Ophthalmol 77(6):804–808; verbatim publisher abstract retrieved via OpenAlex) identified true acetylcholinesterase (sensitive to low eserine, substrate-inhibited at high concentrations, preferentially hydrolyzing acetylthiocholine over propionyl/butyryl analogues) localized near the ocular lens surface within or closely bound to the lens capsule, and explicitly concluded: 'The physiologic role of the enzyme is unknown.' The study did not test acetylcholine synthesis, acetylcholine receptors, secretion, or tissue renewal.

## Dependent Claims
- [[CLM-0375 - ubiquitous non neuronal cholinesterase cell metabolism]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[cataracts-water-energy-light-aging]]) — Directly confirms true acetylcholinesterase localized near the ocular lens surface/capsule, but did not demonstrate lens acetylcholine synthesis, ACh receptors, active enzyme secretion, or a metabolic/tissue-renewal function (explicitly concluding its physiologic role was unknown).
- [[CLM-0868 - excess cholinergic acetylcholine stimulation causes catara]] (`explicitly_cited`, fidelity: `extrapolates`, in [[cataracts-water-energy-light-aging]]) — Supports the presence of acetylcholinesterase near the lens capsule, but states its physiologic role is unknown and does not demonstrate cholinergic cataractogenesis or natural ACh involvement.

## Raw Citations in Peat's Articles
- [[cataracts-water-energy-light-aging]] (ref #25): Arch Ophthalmol. 1967 Jun;77(6):804-8. Cholinesterase in the lens. Michon J Jr, Kinoshita JH.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 6067381` → Verified PMID 6067381 and DOI; PubMed record lacks abstract.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1001/archopht.1967.00980020806019` → Retrieved full publisher abstract confirming true cholinesterase near the lens capsule with unknown physiologic role.
- `pubmed_search.py`: `--pmids 6067381` → Confirmed PubMed metadata and DOI 10.1001/archopht.1967.00980020806019; MEDLINE record lacked abstract.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1001/archopht.1967.00980020806019` → Retrieved complete verbatim publisher abstract from OpenAlex abstract_inverted_index.
