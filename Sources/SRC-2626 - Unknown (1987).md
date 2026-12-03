---
type: source
source_id: SRC-2626
first_author: Unknown
year: 1987
journal_or_venue: null
source_type: journal_article
doi: 10.1111/j.1528-1157.1987.tb03690.x
pmid: 3653063
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/3653063/"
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

# SRC-2626: Unknown (1987). J.J. Jacono and J. M. Robertson, "The effects of estrogen, progesterone, and ionized calcium on seizures during the menstrual cycle of epile.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1987` | **Venue:** Unknown
- **Identifiers:** PMID `3653063` | DOI `10.1111/j.1528-1157.1987.tb03690.x` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3653063/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Jacono JJ, Robertson JM (1987, Epilepsia 28(5):571-577) studied serum estrogen, progesterone, ionized calcium, and seizure frequency across the menstrual cycle in 15 institutionalized women with primary generalized epilepsy. Although the opening sentence noted prior research had suggested a positive estrogen-seizure link and negative Ca2+-seizure link, the authors' ACTUAL finding was the opposite: FEWER seizures occurred at midcycle when serum estrogen was elevated and Ca2+ was decreased. The paper does not address CO2, bicarbonate, altitude, urea, or polyamines.

## Dependent Claims
- [[CLM-0441 - carbon dioxide bicarbonate protect against edema ammonia p]] (`bibliography_inferred`, fidelity: `tangential`, in [[epilepsy-progesterone]]) — Jacono & Robertson (1987) examines menstrual-cycle estrogen/progesterone/ionized-calcium relations to seizures and never tests CO2, bicarbonate, altitude, urea, or polyamines (it was linked to CLM-0441 because Peat concatenated Jensen et al. 1991 and Wirrell et al. 1996 inside epilepsy-progesterone ref #40). Remarkably, in Peat's own raw reference #40 annotation, he quotes Jacono & Robertson's background sentence ('positive relation of serum estrogen and seizures') while omitting their actual empirical finding of FEWER seizures at midcycle when estrogen was high.
- [[CLM-0461 - estrogen and pufa amplify neural excitotoxicity and aging]] (`explicitly_cited`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #40): J.J. Jacono and J. M. Robertson, "The effects of estrogen, progesterone, and ionized calcium on seizures during the menstrual cycle of epileptic women," Epilepsia 28(5), 571-577, 1987. A positive relation of serum estrogen and seizures, negative relation between serum ionized calcium and seizures, and negative relation between serum estrogen and calcium. F. E. Jensen, et al., "Epileptogenic effect of hypoxia in the immature rodent brain," Ann. Neurol. 29(6),629-836, 1991. E. C. Wirrell, et al., "Will a critical level of hyperventilation-induced hypocapnia always induce an absence seizure?" Epilepsia 37(5), 459-462, 1996. A. Nehlig, et al., "Absence seizures induce a decrease in cerebral blood flow: Human and animal data," J. Cereb. Blood Flow Metab. 16(1), 147-155, 1996.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 3653063` → Retrieved complete PubMed abstract and DOI 10.1111/j.1528-1157.1987.tb03690.x for Jacono & Robertson (1987).
