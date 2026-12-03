---
type: source
source_id: SRC-3597
first_author: Follmar
year: 2006
journal_or_venue: null
source_type: journal_article
doi: 10.1089/ten.2006.12.3525
pmid: 17518688
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/17518688/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3597: Follmar (2006). Tissue Eng. 2006 Oct 1; [Epub ahead of print] Effects of Glutamine, Glucose, and Oxygen Concentration on the Metabolism and Proliferation of.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2006` | **Venue:** Unknown
- **Identifiers:** PMID `17518688` | DOI `10.1089/ten.2006.12.3525` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/17518688/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Follmar KE, Decroos FC, Prichard HL, Wang HT, Erdmann D, Olbrich KC (2006, Tissue Eng 12(12):3525-3533). Five-day culture of rabbit adipose-derived stem cells (ASCs) across glucose (4.8 vs. 21.5 mM), glutamine (0-6 mM), and O2 (20% normoxia vs. 0.1% severe hypoxia). Proliferation dropped markedly without glutamine, and hypoxia (0.1% O2) resulted in INCREASED cell death compared with 20% O2 normoxia (though some cells remained metabolically viable for short periods).

## Dependent Claims
- [[CLM-0761 - hayflick 50 division limit is environmental artifact not i]] (`explicitly_cited`, fidelity: `extrapolates`, in [[stemcells]]) — Short 5-day study of rabbit adipose stem-cell survival showing glutamine supports proliferation while extreme 0.1% O2 hypoxia actually increased cell death vs 20% O2; does not test Hayflick's 50-division limit or replicative senescence (and undermines any blanket claim that lower O2 universally improves stem-cell survival regardless of tension).
- [[CLM-0971 - physiological hypoxia and high altitude stimulate stem cel]] (`bibliography_inferred`, fidelity: `contradicts/phenomenon`, in [[stemcells]]) — Peat cites Follmar et al. (2006) in 'stemcells' supporting his thesis that oxygen deprivation stimulates stem-cell proliferation while 20% atmospheric oxygen suppresses it. In direct contradiction, Follmar et al. compared 0.1% O2 hypoxia against 20% O2 normoxia in rabbit adipose-derived stem cells and explicitly reported that 'Hypoxia resulted in increased cell death.'

## Raw Citations in Peat's Articles
- [[stemcells]] (ref #43): Tissue Eng. 2006 Oct 1; [Epub ahead of print] Effects of Glutamine, Glucose, and Oxygen Concentration on the Metabolism and Proliferation of Rabbit Adipose-Derived Stem Cells. Follmar KE, Decroos FC, Prichard HL, Wang HT, Erdmann D, Olbrich KC.

## Retrieval Search Log
- `pubmed_search.py`: `Follmar[au] AND Glutamine AND Glucose AND Oxygen` → Resolved PMID 17518688, DOI 10.1089/ten.2006.12.3525, and retrieved full abstract.
- `pubmed_search.py`: `--pmids 17518688` → Retrieved verified PubMed record and full abstract for Follmar et al. (2006, Tissue Eng 12:3525-3533, PMID 17518688).
