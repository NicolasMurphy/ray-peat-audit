---
type: source
source_id: SRC-2751
first_author: Michon
year: 1968
journal_or_venue: "Archives of ophthalmology (Chicago, Ill. : 1960)"
source_type: journal_article
doi: 10.1001/archopht.1968.03850040081020
pmid: 5688725
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/5688725/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2751: Michon (1968). Experimental miotic cataract. I. Effects of miotics on lens structure, cation content, and hydration. Archives of ophthalmology (Chicago, Ill. : 1960).

## Bibliographic Metadata
- **Authors:** Michon J Jr, Kinoshita JH
- **Year:** `1968` | **Venue:** Archives of ophthalmology (Chicago, Ill. : 1960)
- **Identifiers:** PMID `5688725` | DOI `10.1001/archopht.1968.03850040081020` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/5688725/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Michon J Jr & Kinoshita JH (1968, Arch Ophthalmol 79(1):79-86). Demonstrated in isolated rabbit lens organ culture that demecarium bromide and echothiophate iodide dose-dependently produced subcapsular vacuoles, increased lens sodium, decreased potassium, and increased lens water—but EXPLICITLY concluded: 'Although a cholinesterase is present at the lens surface, inhibition of the enzyme appears to have no direct role in the pathogenesis of the drug-induced cataract.'

## Dependent Claims
- [[CLM-0868 - excess cholinergic acetylcholine stimulation causes catara]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[cataracts-water-energy-light-aging]]) — While confirming demecarium bromide and echothiophate increase lens Na+ and water and lower K+ in cultured rabbit lenses (without reporting Ca2+ uptake), Michon & Kinoshita explicitly concluded that 'inhibition of the enzyme [cholinesterase] appears to have no direct role in the pathogenesis of the drug-induced cataract'—directly contradicting Peat's causal inference that these miotics cause cataracts via acetylcholine/cholinergic excitation.

## Raw Citations in Peat's Articles
- [[cataracts-water-energy-light-aging]] (ref #26): Arch Ophthalmol. 1968 Jan;79(1):79-86. Experimental miotic cataract. I. Effects of miotics on lens structure, cation content, and hydration. Michon J Jr, Kinoshita JH.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 5688725` → Verified PMID 5688725 and DOI; PubMed record lacks abstract.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1001/archopht.1968.03850040081020` → Retrieved full publisher abstract confirming cation/water shifts and explicitly ruling out cholinesterase inhibition as a direct cause of miotic cataractogenesis.
