---
type: source
source_id: SRC-3654
first_author: Jaiswal
year: 1996
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 9046364
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9046364/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3654: Jaiswal K, Krishna A, 1996 (embedded in body_paragraphs[63] REFERENCES: Acta Physiol Hung 1996;84(2):183-90. Effects of hormones on the number, distribution and degranulation of mast cells in the ovarian complex of mice.)

## Bibliographic Metadata
- **Authors:** Jaiswal
- **Year:** `1996` | **Venue:** Unknown
- **Identifiers:** PMID `9046364` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9046364/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Jaiswal K, Krishna A (1996, Acta Physiol Hung 84(2):183-190) compared LH, FSH, TSH, ACTH, and 17-beta-estradiol on mast cell number and degranulation in mouse ovarian compartments. LH, FSH, TSH, and E2 increased mast cell count and degranulation in the ovarian hilum; HOWEVER, increased mast cell number across the whole ovarian complex occurred ONLY after FSH and E2 (not TSH), and TSH (like ACTH) FAILED to increase mast cell degranulation in the ovarian medulla, bursa, or cortex.

## Dependent Claims
- [[CLM-0174 - estrogen increased serotonin synthesis activity]] (`explicitly_cited`, fidelity: `supports`, in [[autonomic-systems]]) — Directly supports Peat's explicit statement in autonomic-systems para 33 that 17beta-estradiol was the most potent hormone tested for inducing ovarian mast cell degranulation in mice (though histamine and serotonin levels were not directly assayed in the abstract).
- [[CLM-0658 - elevated tsh directly pathogenic proinflammatory healthy b]] (`explicitly_cited`, fidelity: `extrapolates`, in [[autonomic-systems]]) — Supports a compartment-specific increase in mast cell count and degranulation in the mouse ovarian hilum after TSH injection, but Peat omits that TSH failed to increase whole-ovary mast cell numbers or mast cell degranulation in the medulla, bursa, or cortex, and extrapolates this mouse reproductive finding to systemic human TSH-induced mastocytosis, fibrosis, cancer, and safe TSH suppression.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Jaiswal[Author] AND Krishna[Author] AND "mast cells in the ovarian complex" AND 1996[dp]` → Resolved to PMID 9046364 with complete abstract.
- `pubmed_search.py`: `--pmids 9046364` → Retrieved complete PubMed abstract for Jaiswal & Krishna (1996).
