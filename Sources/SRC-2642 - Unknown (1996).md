---
type: source
source_id: SRC-2642
first_author: Unknown
year: 1996
journal_or_venue: null
source_type: journal_article
doi: 10.1007/BF02522978
pmid: 8869885
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8869885/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 7
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2642: Unknown (1996). L. G. Cleland, et al., "Effects of dietary n-9 eicosatrienoic acid on the fatty acid composition of plasma lipid fractions and tissue plasma.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1996` | **Venue:** Unknown
- **Identifiers:** PMID `8869885` | DOI `10.1007/BF02522978` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8869885/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `7` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Concatenated bibliography block (epilepsy-progesterone ref 26) headed by Cleland LG et al. (1996, Lipids 31(8):829-837; PMID 8869885, feeding rats fungal n-9 Mead acid with no thyroid/progesterone/epilepsy testing) and critically appending Starkov AA, Simonyan RA, Dedukhova VI, Mansurova SE, Palamarchuk LA, Skulachev VP (1997, Biochim Biophys Acta 1318(1-2):173-183; PMID 9030262, DOI 10.1016/s0005-2728(96)00135-1). In Starkov et al. (1997), androgens and progesterone RECOUPLED protonophore-uncoupled rat mitochondria, whereas THYROXINE STIMULATED UNCOUPLING; the authors explicitly concluded that recoupling mediates anabolic actions of progesterone/androgens 'just as uncoupling takes part in the catabolic activity of thyroid hormones.'

## Dependent Claims
- [[CLM-0412 - progesterone protects restores mitochondria brain opposes]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0461 - estrogen and pufa amplify neural excitotoxicity and aging]] (`explicitly_cited`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0530 - progesterone controls epilepsy safer than teratogenic anti]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0605 - antioxidants chain breakers saturated fats block free radi]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0637 - endogenous omega9 fats protect against inflammatory pufa]] (`explicitly_cited`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — Cited inline in epilepsy-progesterone for 'Coconut oil lowers the requirement for vitamin E, and reduces the toxicity of the unsaturated fats (see Cleland, et al.)'; however, Cleland et al. (1996) fed exogenous fungal ETrA oil (not coconut oil), never tested vitamin E, seizures, thyroid, or progesterone, and only proposed ETrA warrants future study in n-6 inflammatory models.
- [[CLM-0709 - vitamin e antiestrogenic protects against pufa toxicity an]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0854 - thyroid hormone protects against seizures and epilepsy]] (`bibliography_inferred`, fidelity: `contradicts/mechanism`, in [[epilepsy-progesterone]]) — Primary header Cleland (1996) is unrelated to thyroid/epilepsy; critically, Peat's parenthetical summary of the appended Starkov et al. (1997, PMID 9030262) claims 'Thyroid and progesterone improve respiratory efficiency, lowering oxygen consumption which restoring energy production'—whereas Starkov et al.'s verified abstract explicitly shows thyroid hormone and progesterone exert OPPOSITE effects on mitochondrial coupling (progesterone recouples; thyroxine stimulates uncoupling as part of its catabolic activity).

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #26): L. G. Cleland, et al., "Effects of dietary n-9 eicosatrienoic acid on the fatty acid composition of plasma lipid fractions and tissue plasma lipids," Lipids 31(8), 829-837, 1996. "Dietary enrichment with ETrA warrants further investigation for possible beneficial effects in models of inflammation and autoimmunity, as well as in other conditions in which mediators derived from n-6 fatty acids can affect homeostasis adversely." A. A. Starkov, et al., "Regulation of the energy coupling in mitochondria by some steroid and thyroid hormones," Bioch. Biophys. Acta 1318(1-2), 173-183, 1997. (Thyroid and progesterone improve respiratory efficiency, lowering oxygen consumption which restoring energy production.) R. B. Gibbs, et al., "Effects of estrogen on potassium stimulated acetylcholine release in the hippocampus and overlying cortex of adult rats," Brain Res. 749(1), 143-146, 1997. (Increased response.) I. V. Gusakov, et al., "Investigation of the role of free-radical processes in epilepsy and epileptogenesis," Bull. Exp. Biol. & Medicine 117(2), 206, 1994.

## Retrieval Search Log
- `pubmed_search.py`: `Cleland[Author] AND 1996[dp] AND eicosatrienoic AND Lipids[ta]` → Resolved to PMID 8869885 (DOI 10.1007/BF02522978) with complete abstract.
- `pubmed_search.py`: `--pmids 8869885` → Retrieved verified abstract for primary header Cleland et al. (1996, PMID 8869885).
- `pubmed_search.py`: `Starkov AA[au] AND 1997[dp] AND mitochondria AND thyroid` → Retrieved full verified abstract for appended Starkov et al. (1997, Biochim Biophys Acta 1318:173-183, PMID 9030262) showing thyroxine stimulates mitochondrial uncoupling (opposite to progesterone recoupling).
