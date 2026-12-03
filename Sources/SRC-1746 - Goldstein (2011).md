---
type: source
source_id: SRC-1746
first_author: Goldstein
year: 2011
journal_or_venue: null
source_type: journal_article
doi: 10.1093/qjmed/hcr039
pmid: 21398662
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/21398662/"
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

# SRC-1746: Goldstein (2011). QJM (2011) 104 (9): 811-815. Surgery and cancer promotion: are we trading beauty for cancer? Goldstein MR and Mascitelli L.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2011` | **Venue:** Unknown
- **Identifiers:** PMID `21398662` | DOI `10.1093/qjmed/hcr039` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/21398662/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Goldstein MR, Mascitelli L (2011, QJM 104(9):811-815) is a commentary reviewing observational and animal evidence that perioperative surgical stress triggers catecholamine/beta2-adrenergic signaling that elevates VEGF angiogenesis and impairs cell-mediated immunity, potentially awakening dormant microscopic tumors; it contains verbatim the sentence Peat quotes ('Occult microscopic cancers are exceedingly common in the general population and are held in a dormant state by a balance between cell proliferation and cell death and also an intact host immune surveillance').

## Dependent Claims
- [[CLM-0473 - radiation surgery chemo imaging trigger pro tumor cascades]] (`explicitly_cited`, fidelity: `extrapolates`, in [[the-cancer-matrix]]) — Accurately reflects Goldstein & Mascitelli's commentary hypothesis that surgical stress might promote dormant tumor growth, though it is an unverified hypothesis article centered on catecholamine/beta2-adrenergic VEGF signaling rather than radiation, chemotherapy, imaging, serotonin/NO, or local estrogen/cortisol synthesis.
- [[CLM-0475 - host vitality governs tumor rejection occult cancers]] (`explicitly_cited`, fidelity: `supports`, in [[the-cancer-matrix]]) — Accurately quotes Goldstein & Mascitelli (2011) verbatim on prevalent dormant microscopic cancers held in check by proliferation/death balance and immune surveillance (noting the source is a perspective commentary focused on perioperative beta-blockade rather than primary autopsy proof that everyone over 50 has cancer or that cancer biopsies lack scientific basis).

## Raw Citations in Peat's Articles
- [[the-cancer-matrix]] (ref #6): QJM (2011) 104 (9): 811-815. Surgery and cancer promotion: are we trading beauty for cancer? Goldstein MR and Mascitelli L.

## Retrieval Search Log
- `pubmed_search.py`: `Goldstein[Author] AND Mascitelli[Author] AND "Surgery and cancer promotion"` → Resolved to PMID 21398662 (DOI 10.1093/qjmed/hcr039) with complete abstract.
- `pubmed_search.py`: `--pmids 21398662` → Retrieved complete PubMed abstract and DOI 10.1093/qjmed/hcr039.
