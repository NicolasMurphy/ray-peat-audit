---
type: source
source_id: SRC-2439
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1152/jn.1995.74.3.1095
pmid: 7500135
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7500135/"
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

# SRC-2439: Unknown (1995). S. S. Smith, "Sensorimotor-correlated discharge recorded from ensembles of cerebellar Purkinje cells varies across the estrous cycle of the.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7500135` | DOI `10.1152/jn.1995.74.3.1095` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7500135/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Smith SS (1995, J Neurophysiol 74(3):1095-1108) recorded cerebellar Purkinje cell ensembles in adult female rats across estrous cycles and after exogenous 17beta-estradiol (30 ng IV). Endogenous proestrus/estrus E2 elevations increased locomotor-correlated discharge by 47-67%, and exogenous E2 enhanced Purkinje responses to glutamate/quisqualate fourfold and forepaw stimulation by 150%.

## Dependent Claims
- [[CLM-0645 - progesterone reinforces gaba glycine while estrogen genist]] (`explicitly_cited`, fidelity: `extrapolates`, in [[alzheimers2]]) — Accurately supports the mechanistic sub-claim that 17beta-estradiol augments excitatory glutamatergic/quisqualate responses and sensorimotor discharge in rat cerebellar Purkinje cells, but does not demonstrate GABA/glycine antagonism, genistein effects, seizures, tetany, psychosis, or breast cancer outcomes.
- [[CLM-0816 - estrogen exposure and progesterone loss increase alzheimer]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[alzheimers2]]) — Supports that 17beta-estradiol augments glutamate-evoked excitatory responses in rat cerebellar Purkinje cells, but does not test memory impairment, excitotoxic neurodegeneration, Alzheimer's disease, glucose oxidation, or a cocaine-like cognitive masking artifact.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #86): S. S. Smith, "Sensorimotor-correlated discharge recorded from ensembles of cerebellar Purkinje cells varies across the estrous cycle of the rat," J. Neurophysiol. 74(3), 1095-1108, 1995. "...estradiol augments excitatory responses of cerebellar Purkinje cells to...glutamate...."

## Retrieval Search Log
- `pubmed_search.py`: `Smith[Author] AND "Sensorimotor-correlated discharge" AND 1995[dp]` → Resolved to PMID 7500135 (DOI 10.1152/jn.1995.74.3.1095) with complete abstract.
- `pubmed_search.py`: `--pmids 7500135` → Retrieved complete PubMed abstract and DOI 10.1152/jn.1995.74.3.1095.
