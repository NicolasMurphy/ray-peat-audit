---
type: source
source_id: SRC-2629
first_author: Halliwell
year: 1987
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 2824268
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2824268/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2629: Halliwell (1987). B. Halliwell, "Oxidants and human disease: Some new concepts," FASEB J. 1, 358-364, 1987. "...injury to the brain causes release of metal io.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1987` | **Venue:** Unknown
- **Identifiers:** PMID `2824268` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2824268/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Halliwell B (1987, FASEB J 1(5):358-64, PMID 2824268) reviews oxidant species and lipid peroxidation in rheumatoid arthritis, reperfusion injury, lung/kidney immune injury, and cerebral trauma/ischemia, cautioning against overemphasizing lipid peroxidation as the primary mechanism of oxidant injury. Concatenated in Peat's raw ref #22 is Chan PH & Fishman RA (1982, Brain Res 248:151, PMID 6289988, DOI 10.1016/0006-8993(82)91156-8), which showed exogenous arachidonic acid inhibited Na+/K+-ATPase and disrupted intracellular Na+/K+ and volume in cultured C-6 glioma and N18TG2 neuroblastoma cells in vitro, without testing albumin, estrogen, or seizures.

## Dependent Claims
- [[CLM-0461 - estrogen and pufa amplify neural excitotoxicity and aging]] (`explicitly_cited`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`explicitly_cited`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — General review of oxidants in cerebral trauma/ischemia and systemic inflammatory diseases (warning against overemphasis on lipid peroxidation); does not study epilepsy, deny genetic/structural etiologies, or test hypothyroid/estrogen-induced brain edema.
- [[CLM-0853 - estrogen blocks hepatic albumin synthesis raising ffa brai]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — Halliwell (1987) is tangential to albumin, estrogen, and epilepsy; the concatenated Chan & Fishman (1982) paper supports arachidonic acid disrupting Na+/K+-ATPase and cell volume in cultured glioma and neuroblastoma lines in vitro, which Peat extrapolates to systemic estrogen-induced hypoalbuminemia, FFA brain edema, and clinical seizure susceptibility.

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #22): B. Halliwell, "Oxidants and human disease: Some new concepts," FASEB J. 1, 358-364, 1987. "...injury to the brain causes release of metal ions that stimulate lipid peroxidation." "..lipid peroxidation...could be important in spreading injury to adjacent cells...." P.H. Chan, et al., "Effects of excitatory neurotransmitter amino acids on swelling of rat brain cortical slices," J. Neurochem. 33, 1309, 1979. P. H. Chan and R. A. Fishman, "Alterations of membrane integrity and cellular constituents by arachidonic acid in neuroblastoma and glioma cells," Brain Res. 248, 151, 1982.

## Retrieval Search Log
- `pubmed_search.py`: `Halliwell[au] AND 1987[dp] AND "FASEB J"[ta] AND 358[pg]` → Resolved PMID 2824268 and retrieved full abstract.
- `pubmed_search.py`: `--pmids 2824268` → Retrieved Halliwell 1987 PubMed metadata and abstract.
- `pubmed_search.py`: `Chan PH[au] AND Fishman RA[au] AND arachidonic AND neuroblastoma AND 1982[dp]` → Retrieved concatenated Chan & Fishman 1982 (PMID 6289988) metadata, DOI, and full abstract.
