---
type: source
source_id: SRC-0545
first_author: Endres
year: 1986
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0304-3940(86)90100-x
pmid: 2421206
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2421206/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0545: Endres, et al. (1986)

## Bibliographic Metadata
- **Authors:** Endres
- **Year:** `1986` | **Venue:** Unknown
- **Identifiers:** PMID `2421206` | DOI `10.1016/0304-3940(86)90100-x` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2421206/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Endres W, Grafe P, Bostock H, ten Bruggencate G (1986, Neurosci Lett 64(2):201-205, PMID 2421206) measured EXTRACELLULAR pH during repetitive electrical stimulation of isolated rat vagus nerves, finding a small initial extracellular alkaline shift followed by prolonged ouabain-sensitive acidification—too small to materially alter vagal C-fiber conduction velocity. Notably, the same group's companion 1986 study directly measuring INTRACELLULAR pH during excitation (Endres W, Ballanyi K, Serve G, Grafe P, 1986, Neurosci Lett 72(1):54-58, PMID 2880318) found that excitatory amino acids (NMDA, quisqualate, kainate) produced concentration-dependent INTRACELLULAR ACIDIFICATION (the opposite of internal alkalinity).

## Dependent Claims
- [[CLM-0470 - excitation alkalinization gel swelling vs hyperosmotic]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[cancer-disorder-energy]]) — Direct own-source contradiction on both phenomenon and mechanism: Peat cites Endres et al. (1986) inline in cancer-disorder-energy (p0) for 'The electrical activation of a nerve causes a quick shift towards internal alkalinity (Endres, et al., 1986).' In fact, Endres et al. (1986, PMID 2421206) recorded a small initial EXTRACELLULAR (not internal) alkaline shift followed by prolonged acidification in rat vagus nerve, and the same authors' companion 1986 paper measuring intracellular pH during excitation (PMID 2880318) documented intracellular ACIDIFICATION rather than internal alkalinity.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Endres W[Author] AND pH AND (1985:1987[PDAT])` → Identified both 1986 Neurosci Lett nerve-pH papers by W. Endres & P. Grafe: PMID 2421206 (extracellular pH on electrical stimulation) and PMID 2880318 (intracellular acidification on excitatory amino acids).
