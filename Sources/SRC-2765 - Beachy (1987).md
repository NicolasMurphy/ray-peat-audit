---
type: source
source_id: SRC-2765
first_author: Beachy
year: 1987
journal_or_venue: Photochemistry and photobiology
source_type: journal_article
doi: 10.1111/j.1751-1097.1987.tb07399.x
pmid: 3602115
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/3602115/"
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

# SRC-2765: Beachy (1987). Photoperoxidation of lens lipids: inhibition by aspirin. Photochemistry and photobiology.

## Bibliographic Metadata
- **Authors:** Beachy NA, Morris SM, Richards RD, Varma SD
- **Year:** `1987` | **Venue:** Photochemistry and photobiology
- **Identifiers:** PMID `3602115` | DOI `10.1111/j.1751-1097.1987.tb07399.x` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3602115/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Beachy NA, Morris SM, Richards RD, Varma SD (1987, Photochem Photobiol 45(5):677-678; PMID 3602115). Organ-cultured rat lenses exposed to light versus dark demonstrated light-stimulated peroxidative degradation of lens lipids (measured as malonaldehyde), which was prevented by aspirin.

## Dependent Claims
- [[CLM-0870 - pufa lipid peroxidation nitric oxide and oxidants drive ca]] (`bibliography_inferred`, fidelity: `supports`, in [[cataracts-water-energy-light-aging]]) — Directly supports photoperoxidation of lens lipids (malonaldehyde formation) in organ-cultured rat lenses under light exposure. Scope note: did not test dietary PUFAs, NO, endotoxin, pro-oxidant metals, or human cataractogenesis.
- [[CLM-0872 - metabolic anti inflammatory and anti no agents prevent cat]] (`explicitly_cited`, fidelity: `supports`, in [[cataracts-water-energy-light-aging]]) — Directly supports aspirin inhibiting light-stimulated lipid photoperoxidation (MDA) in organ-cultured rat lenses; extrapolates regarding clinical cataract prevention in humans and nitric oxide inhibition.

## Raw Citations in Peat's Articles
- [[cataracts-water-energy-light-aging]] (ref #7): Photochem Photobiol. 1987 May;45(5):677-8. Photoperoxidation of lens lipids: inhibition by aspirin. Beachy NA, Morris SM, Richards RD, Varma SD.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 3602115` → Verified PMID 3602115 and DOI; PubMed record lacked abstract.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1111/j.1751-1097.1987.tb07399.x` → Retrieved full publisher abstract confirming aspirin inhibited light-stimulated MDA lipid peroxidation in organ-cultured rat lenses.
- `pubmed_search.py`: `--pmids 3602115` → PubMed metadata confirmed (PMID 3602115); PubMed abstract field was null.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1111/j.1751-1097.1987.tb07399.x` → Retrieved full peer-reviewed abstract via OpenAlex inverted index for Beachy et al. (1987).
