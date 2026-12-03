---
type: source
source_id: SRC-1035
first_author: Unknown
year: 1994
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 8083587
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8083587/"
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

# SRC-1035: Unknown (1994). J. J. C. Chiao, et al., "Iron delocalization occurs during ischemia and persists on reoxygenation of skeletal muscle," J. Lab. Clin. Med. 12.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1994` | **Venue:** Unknown
- **Identifiers:** PMID `8083587` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8083587/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Chiao JJ, Kirschner RE, Fantini GA (1994, J Lab Clin Med 124(3):432-438; PMID 8083587). In a rat infrarenal aortic-clamping hindlimb ischemia/reperfusion model, 120 min of ischemia significantly elevated transferrin iron saturation (35% vs 25% sham, p<0.05), persisting after 30 min of reperfusion (39% vs 27%, p<0.05), accompanying skeletal muscle membrane depolarization (-75.7 vs -92.6 mV, p<0.01) and confirming ischemia-induced iron delocalization.

## Dependent Claims
- [[CLM-0495 - reductive stress impaired electron flow free radicals]] (`bibliography_inferred`, fidelity: `supports`, in [[iron-dangers]]) — Bibliography-inferred citation in iron-dangers. Directly supports that ischemia/hypoxia induces iron delocalization in skeletal muscle that persists into reoxygenation.
- [[CLM-0592 - stored iron generates radiation like free radicals convert]] (`bibliography_inferred`, fidelity: `supports`, in [[iron-dangers]]) — Directly supports ischemia-reperfusion-induced iron delocalization in vivo in rat skeletal muscle (noting it does not test equivalence to ionizing radiation or experimental scleroderma).

## Raw Citations in Peat's Articles
- [[iron-dangers]] (ref #6): J. J. C. Chiao, et al., "Iron delocalization occurs during ischemia and persists on reoxygenation of skeletal muscle," J. Lab. Clin. Med. 124(3), 432-438, 1994.

## Retrieval Search Log
- `pubmed_search.py`: `Chiao[Author] AND 1994[PDAT] AND "Iron delocalization occurs during ischemia"` → Retrieved PubMed abstract for Chiao et al. (1994), PMID 8083587.
- `pubmed_search.py`: `--pmids 8083587` → Retrieved PubMed metadata and abstract confirming ischemic iron delocalization.
