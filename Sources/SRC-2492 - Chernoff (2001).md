---
type: source
source_id: SRC-2492
first_author: Chernoff
year: 2001
journal_or_venue: Mutation research
source_type: journal_article
doi: 10.1016/s1383-5742(00)00060-0
pmid: 11223404
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/11223404/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2492: Chernoff (2001). Mutation processes at the protein level: is Lamarck back?. Mutation research.

## Bibliographic Metadata
- **Authors:** Chernoff YO
- **Year:** `2001` | **Venue:** Mutation research
- **Identifiers:** PMID `11223404` | DOI `10.1016/s1383-5742(00)00060-0` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/11223404/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Chernoff YO (2001, Mutat Res 488(1):39-64, PMID 11223404) reviews prion/amyloid protein-based inheritance and Hsp70/Hsp100 chaperones in yeast and mammals without discussing estrogen or SAP. Concatenated inside the same raw bibliography entry #15 is Coe JE, Ross MJ (1985, J Clin Invest 76(1):66-74, PMID 4019787, DOI 10.1172/JCI111978), which Peat cites inline: it shows Syrian hamster 'female protein' (FP), a pentraxin homologous to human CRP/SAP under sex-steroid control, is deposited in hamster amyloid and enhanced in females or DES-treated males—explicitly characterizing this sex-limited pentraxin control as 'unique' to Syrian hamsters.

## Dependent Claims
- [[CLM-0580 - postwar us suppression of warburg koch metabolic cancer re]] (`bibliography_inferred`, fidelity: `tangential`, in [[madcow]]) — Chernoff (2001) is a molecular review of yeast/mammalian prion-conformation inheritance and heat-shock chaperones; it makes no mention of Otto Warburg, W.F. Koch, Albert Szent-Gyorgyi, cancer metabolism, or political motives to conceal food industrialization or radiation hazards (Peat only uses its title in madcow#p48 to speculate about establishment motives).
- [[CLM-0832 - estrogen drives amyloidosis acute phase proteins sap and f]] (`explicitly_cited`, fidelity: `extrapolates`, in [[madcow]]) — Chernoff (2001) does not discuss estrogen or SAP; the concatenated Coe & Ross (1985) paper supports estrogen/DES raising Syrian hamster 'female protein' (SAP homolog) and amyloid deposition in Syrian hamsters, but explicitly terms this sex-limited pentraxin expression 'unique' to hamsters—extrapolating it to human female amyloidosis mortality is unsupported (human SAP is actually lower in women than men).

## Raw Citations in Peat's Articles
- [[madcow]] (ref #15): Mutat Res. 2001 Mar; 488(1): 39-64. Mutation processes at the protein level: is Lamarck back? Chernoff YO. “The experimental evidence accumulated for the last half of the century clearly suggests that inherited variation is not restricted to the changes in genomic sequences. The prion model, originally based on unusual transmission of certain neurodegenerative diseases in mammals, provides a molecular mechanism for the template-like reproduction of alternative protein conformations. Recent data extend this model to protein-based genetic elements in yeast and other fungi.” “Prion-forming abilities appear to be conserved in evolution, despite the divergence of the corresponding amino acid sequences. Moreover, a wide variety of proteins of different origins appear to possess the ability to form amyloid-like aggregates, that in certain conditions might potentially result in prion-like switches. This suggests a possible mechanism for the inheritance of acquired traits, postulated in the Lamarckian theory of evolution.” J Clin Invest. 1985 Jul;76(1):66-74. Hamster female protein, a sex-limited pentraxin, is a constituent of Syrian hamster amyloid. Coe JE, Ross MJ.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 11223404` → Retrieved complete PubMed abstract for Chernoff YO (2001).
- `pubmed_search.py`: `--pmids 11223404` → Retrieved Chernoff 2001 PubMed metadata, DOI, and abstract.
- `pubmed_search.py`: `Coe JE[au] AND Ross MJ[au] AND "Hamster female protein" AND 1985[dp]` → Retrieved concatenated Coe & Ross 1985 (PMID 4019787, PMC423708) metadata, DOI, and full abstract.
