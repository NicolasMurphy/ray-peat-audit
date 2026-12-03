---
type: source
source_id: SRC-0485
first_author: Prasad
year: 2010
journal_or_venue: Journal of cellular physiology
source_type: journal_article
doi: 10.1002/jcp.22290
pmid: 20589836
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/20589836/"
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

# SRC-0485: Prasad (2010). Role of calcium and ROS in cell death induced by polyunsaturated fatty acids in murine thymocytes. Journal of cellular physiology.

## Bibliographic Metadata
- **Authors:** Prasad A, Bloom MS, Carpenter DO
- **Year:** `2010` | **Venue:** Journal of cellular physiology
- **Identifiers:** PMID `20589836` | DOI `10.1002/jcp.22290` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/20589836/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Prasad A, Bloom MS, Carpenter DO (2010, J Cell Physiol 225(3):829-836) exposed isolated mouse thymocytes to 20 uM free n-3 and n-6 PUFAs for 1 h, observing cell death (LNA > DHA > ARA > EPA > ALA) accompanied by increased [Ca2+]i and ROS. Crucially, removing extracellular calcium did NOT prevent [Ca2+]i elevation or cell death, whereas BAPTA (intracellular chelator) and thapsigargin (ER calcium depletion) blocked both, proving calcium arose from intracellular ER stores rather than extracellular entry across a leaky membrane.

## Dependent Claims
- [[CLM-0455 - pufa increase cell barrier permeability swelling ca death]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[fats-functions-malfunctions]]) — Supports that 20 uM unesterified PUFAs elevate [Ca2+]i, ROS, and cell death in isolated murine thymocytes, but DIRECTLY CONTRADICTS CLM-0455's proposed mechanism of whole-cell permeability and extracellular calcium entry ('allowing more calcium to enter the cell'): removing extracellular Ca2+ had no effect on [Ca2+]i elevation or cell death, whereas ER Ca2+ depletion with thapsigargin blocked both, demonstrating internal ER Ca2+ release rather than plasma-membrane calcium leak.

## Raw Citations in Peat's Articles
- [[fats-functions-malfunctions]] (ref #68): J Cell Physiol. 2010 Nov;225(3):829-36. Role of calcium and ROS in cell death induced by polyunsaturated fatty acids in murine thymocytes. Prasad A, Bloom MS, Carpenter DO.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 20589836` → Retrieved complete PubMed abstract and DOI 10.1002/jcp.22290.
