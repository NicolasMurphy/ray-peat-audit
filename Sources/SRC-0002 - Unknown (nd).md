---
type: source
source_id: SRC-0002
first_author: Unknown
year: null
journal_or_venue: null
source_type: regulator_doc
doi: null
pmid: null
pmcid: null
canonical_url: "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=018936"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: full_text
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - regulator_doc
---

# SRC-0002: Unknown (n.d.). From the PDR on Prozac: "Pharmacodynamics: The antidepressant and antiobsessive-compulsive action of fluoxetine is presumed to be linked to its inhibition of CNS neuronal uptake of.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=018936
- **Retrieval Status:** `full_text` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Official FDA Prescribing Information for Prozac (fluoxetine hydrochloride, NDA 018936, reproduced verbatim in the Physicians' Desk Reference [PDR]). Section 12.1/12.2 states that although the exact mechanism of fluoxetine is unknown, its antidepressant and antiobsessive-compulsive action is presumed to be linked to inhibition of CNS neuronal uptake of serotonin, and notes that clinically relevant doses in humans block uptake of serotonin into human platelets while animal studies show much greater potency for serotonin than norepinephrine uptake inhibition. Does not claim that free plasma serotonin accumulates pathologically or that SSRI platelet inhibition models multiple sclerosis or Alzheimer's disease.

## Dependent Claims
- [[CLM-0085 - ssris inhibit platelet serotonin uptake presumed cns effect]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[serotonin-depression-aggression]]) — Accurately reproduces the FDA/PDR wording that fluoxetine blocks human platelet serotonin uptake and that its antidepressant action is 'presumed' linked to CNS neuronal uptake inhibition, but extrapolates far beyond the label by asserting that SSRIs leave serotonin elevated/free in plasma, reproduce MS/Alzheimer's platelet pathology, and lack verified CNS SERT engagement.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #2): From the PDR on Prozac: "Pharmacodynamics: The antidepressant and antiobsessive-compulsive action of fluoxetine is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin. Studies at clinically relevant doses in man have demonstrated that fluoxetine blocks the uptake of serotonin into human platelets. Studies in animals also suggest that fluoxetine is a much more potent uptake inhibitor of serotonin than of norepinephrine."

## Retrieval Search Log
- `openfda_search.py`: `--endpoint label --search 'openfda.brand_name:"Prozac"' --limit 2` → Retrieved official FDA Prozac (fluoxetine HCl, NDA 018936) prescribing information confirming verbatim Mechanism of Action and Pharmacodynamics text quoted by Peat from the PDR.
