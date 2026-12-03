---
type: source
source_id: SRC-2572
first_author: Parkinson
year: 1997
journal_or_venue: "Journal of molecular medicine (Berlin, Germany)"
source_type: journal_article
doi: 10.1007/s001090050102
pmid: 9106074
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9106074/"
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

# SRC-2572: Parkinson (1997). The role of nitric oxide in multiple sclerosis. Journal of molecular medicine (Berlin, Germany).

## Bibliographic Metadata
- **Authors:** Parkinson JF, Mitrovic B, Merrill JE
- **Year:** `1997` | **Venue:** Journal of molecular medicine (Berlin, Germany)
- **Identifiers:** PMID `9106074` | DOI `10.1007/s001090050102` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9106074/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Parkinson JF, Mitrovic B, Merrill JE (1997, J Mol Med 75(3):174-186) reviewed the dual role of nitric oxide in CNS glia in MS and experimental autoimmune encephalomyelitis (EAE): elevated NO is implicated as a potential mediator of microglia-dependent primary demyelination, yet NO is ALSO immunoregulatory (suppressing proinflammatory macrophages and T lymphocytes) and NOS-inhibitor trials in EAE yielded equivocal results. Does not address serotonin, mitochondrial respiration, estrogen/progesterone/thyroid NOS regulation, or CO2.

## Dependent Claims
- [[CLM-0064 - serotonin multiple sclerosis nerve damage]] (`explicitly_cited`, fidelity: `tangential`, in [[ms]]) — Reviews nitric oxide (not serotonin) in MS and EAE glial demyelination—while emphasizing equivocal NOS-inhibitor results due to NO's immunoregulatory effects—and provides no evidence implicating serotonin, mast cells, platelets, or estrogen/progesterone ratios in MS.
- [[CLM-0782 - estrogen stimulates nitric oxide synthase progesterone inh]] (`explicitly_cited`, fidelity: `extrapolates`, in [[ms]]) — Supports the implicated role of excessive glial NO in MS demyelination, but Peat omits the review's explicit emphasis on NO's protective immunoregulatory role and equivocal NOS-inhibitor results in EAE, and extrapolates to serotonin neurotoxicity, mitochondrial respiration, and estrogen/progesterone/CO2 claims absent from the review.

## Raw Citations in Peat's Articles
- [[ms]] (ref #41): J Mol Med 1997 Mar;75(3):174-86. The role of nitric oxide in multiple sclerosis. Parkinson JF, Mitrovic B, Merrill JE "Elevated nitric oxide bio-synthesis has been associated with nonspecific immune-mediated cellular cytotoxicity and the pathogenesis of chronic, inflammatory autoimmune diseases including rheumatoid arthritis, insulin-dependent diabetes, inflammatory bowel disease, and multiple sclerosis."

## Retrieval Search Log
- `pubmed_search.py`: `PMID 9106074 (PubMed efetch)` → Verified complete PubMed abstract and DOI 10.1007/s001090050102.
- `pubmed_search.py`: `--pmids 9106074` → Retrieved complete PubMed abstract for Parkinson et al. (1997).
