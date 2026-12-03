---
type: source
source_id: SRC-1208
first_author: Unknown
year: 2003
journal_or_venue: null
source_type: journal_article
doi: 10.1097/00075197-200303000-00013
pmid: 12589194
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/12589194/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1208: Unknown (2003). Zhong Z, Wheeler MD, Li X, Froh M, Schemmer P, Yin M, Bunzendaul H, Bradford B, Lemasters JJ., "L-Glycine: a novel antiinflammatory, immunom.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2003` | **Venue:** Unknown
- **Identifiers:** PMID `12589194` | DOI `10.1097/00075197-200303000-00013` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/12589194/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Zhong Z, Wheeler MD, Li X, Froh M, Schemmer P, Yin M, Bunzendaul H, Bradford B, Lemasters JJ (2003, Curr Opin Clin Nutr Metab Care 6(2):229-240; PMID 12589194; citation header paired with split abstract entry SRC-1207). Narrative review of preclinical L-glycine anti-inflammatory, immunomodulatory, and cytoprotective mechanisms (macrophage Cl- channel hyperpolarization blunting L-type Ca2+ entry, ROS, and inflammatory cytokines, plus blockade of necrotic pores) in rodent models including peptidoglycan-polysaccharide arthritis.

## Dependent Claims
- [[CLM-0328 - glycine protective anti inflammatory effects act as antiserotonin]] (`bibliography_inferred`, fidelity: `pending`, in [[gelatin]])
- [[CLM-0641 - glycine alanine nonmetabolic physical lipophilic cytoprote]] (`bibliography_inferred`, fidelity: `pending`, in [[gelatin]])
- [[CLM-0652 - glycine and gelatinous beef broth alleviate gi diseases an]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[gelatin]]) — Supports the preclinical finding that L-glycine protects the gastric mucosa against chemically and stress-induced ulcers (in animal models), but does not establish human clinical efficacy of glycine or gelatinous beef broth for colitis, dysentery, peptic ulcer disease, or celiac disease, and reports that glycine inhibits (rather than stimulates) gastric secretion.
- [[CLM-0653 - gelatin and glycine rapidly relieve arthritic rheumatic an]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[gelatin]]) — Supports preclinical anti-inflammatory activity of L-glycine in experimental rodent arthritis, but Peat extrapolates animal L-glycine studies to assert rapid, cortisol/aspirin-like clinical pain recovery in humans taking 10-15 g/day oral gelatin.

## Raw Citations in Peat's Articles
- [[gelatin]] (ref #27): Zhong Z, Wheeler MD, Li X, Froh M, Schemmer P, Yin M, Bunzendaul H, Bradford B, Lemasters JJ., "L-Glycine: a novel antiinflammatory, immunomodulatory, and cytoprotective agent." Curr Opin Clin Nutr Metab Care. 2003 Mar;6(2):229-40.

## Retrieval Search Log
- `pubmed_search.py`: `Zhong Z[au] AND "L-Glycine" AND 2003[dp]` → Resolved PMID 12589194, DOI 10.1097/00075197-200303000-00013, and retrieved verified PubMed abstract.
- `pubmed_search.py`: `--pmids 12589194` → Retrieved verified PubMed record and abstract for Zhong et al. (2003, Curr Opin Clin Nutr Metab Care, PMID 12589194).
