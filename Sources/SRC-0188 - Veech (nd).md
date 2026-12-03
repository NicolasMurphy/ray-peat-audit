---
type: source
source_id: SRC-0188
first_author: Veech
year: null
journal_or_venue: null
source_type: other
doi: 10.1080/152165401753311780
pmid: 11569918
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/11569918/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - other
---

# SRC-0188: Veech RL. Redox state and bioenergetics (inline mention).

## Bibliographic Metadata
- **Authors:** Veech
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `11569918` | DOI `10.1080/152165401753311780` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/11569918/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `0` article(s)

## Verified Source Findings
Inline mention of Richard L. Veech's ketone-body bioenergetics program, matching Veech RL et al. (2001, IUBMB Life 51(4):241-247; PMID 11569918), Kashiwaya Y et al. (2000, PNAS 97(10):5440-5444; PMID 10805800), and Cahill GF & Veech RL (2003, Trans Am Clin Climatol Assoc 114:149-161; PMID 12813917). Veech and colleagues demonstrated that D-beta-hydroxybutyrate increases hydraulic efficiency and ATP hydrolysis energy in perfused working rat hearts and protects cultured hippocampal neurons from Abeta(1-42) toxicity and mesencephalic neurons from MPP+ toxicity, proposing synthetic oral ketone esters (~100-150 g/day) as potential therapeutic energy substrates while noting practical food-science and synthesis hurdles.

## Dependent Claims
- [[CLM-0219 - ketones stress hormone reduction prevent reverse alzheimers]] (`explicitly_cited`, fidelity: `extrapolates`, in [[serotonin-disease-aging-inflammation]]) — Accurately summarizes Veech's advocacy of ketone bodies/esters as an alternative energy substrate for stressed brain and heart and the manufacturing/cost challenge of pure synthetic ketone esters (matching Veech et al. 2001, PMID 11569918, and Cahill & Veech 2003, PMID 12813917). However, Peat extrapolates Veech's preclinical neuronal-culture A-beta protection (Kashiwaya et al. 2000, PMID 10805800) to suggest ketones plus lowering stress hormones might reverse human Alzheimer's disease by replacing a 'serotonin-mediated defensive shutdown'—a serotonin mechanism completely absent from Veech's papers.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Veech[au] AND ketone*[tiab] AND (Alzheimer*[tiab] OR heart[tiab] OR brain[tiab]) AND 2000:2011[dp]` → Resolved Veech RL's canonical ketone-body therapeutic reviews and primary studies (PMIDs 11569918, 10805800, 12813917, 20529850) matching Peat's inline reference.
