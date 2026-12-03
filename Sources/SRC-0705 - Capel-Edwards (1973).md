---
type: source
source_id: SRC-0705
first_author: Capel-Edwards
year: 1973
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0041-008x(73)90054-9
pmid: 4735809
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4735809/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0705: Capel-Edwards (1973). 6. Capel-Edwards, K., et al., Long-Term Administration Of Progesterone To The Female Beagle Dog. Toxicology and Applied Pharmacology 24:474-.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1973` | **Venue:** Unknown
- **Identifiers:** PMID `4735809` | DOI `10.1016/0041-008x(73)90054-9` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4735809/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Capel-Edwards K, Hall DE, Fellowes KP, Vallance DK, Davies MJ, Lamb D, Robertson WB (1973, Toxicol Appl Pharmacol 24(3):474-488). Bibliographic indexing confirmed via PubMed (PMID 4735809) and DOI 10.1016/0041-008x(73)90054-9, but PubMed holds no abstract and the 1973 paywalled Elsevier full text is not openly retrievable.

## Dependent Claims
- [[CLM-0517 - invasive injection implant irritation inflammation carcino]] (`explicitly_cited`, fidelity: `unretrievable`, in [[estrogen-progesterone-cancer]]) — Only bibliographic metadata exists in PubMed (no abstract; 1973 full text paywalled). Peat misdates the study as '1962' in prose (P81), and his quoted claims regarding benzyl alcohol/ethanol/ethyl oleate solvent crystallization, 518 daily 4 mL injections, sterile abscesses, and liver/kidney enlargement cannot be verified without retrieving the paywalled full text.
- [[CLM-0520 - progesterone insoluble crystallizes oil alcohol solvents]] (`explicitly_cited`, fidelity: `unretrievable`, in [[estrogen-progesterone-cancer]]) — Adversarial citation (also misdated as '1962' in body text of estrogen-progesterone-cancer p81 while cited as 1973 in ref 7): Peat invokes Capel-Edwards et al.'s benzyl alcohol/ethanol/ethyl oleate vehicle (>10% progesterone) to argue progesterone precipitated as unabsorbed crystals in tissue water, but neither an abstract nor the 1973 full text was retrievable to verify formulation or tissue-deposit findings.

## Raw Citations in Peat's Articles
- [[estrogen-progesterone-cancer]] (ref #7): 6. Capel-Edwards, K., et al., Long-Term Administration Of Progesterone To The Female Beagle Dog. Toxicology and Applied Pharmacology 24:474-488, 1973.

## Retrieval Search Log
- `pubmed_search.py`: `Capel-Edwards[Author] AND progesterone AND beagle` → Resolved to PMID 4735809, DOI 10.1016/0041-008x(73)90054-9; PubMed record contains no abstract.
- `search_web`: `"Capel-Edwards" 1973 "beagle" "mammary" "fibroadenoma" OR "adenocarcinoma" OR "nodules" OR "malignant" OR "benign"` → Confirmed historical significance regarding canine mammary nodules/hyperplasia; full 1973 text and vehicle precipitation details not publicly accessible.
- `pubmed_search.py`: `--pmids 4735809` → Confirmed PubMed metadata and DOI 10.1016/0041-008x(73)90054-9; abstract is null.
- `search_web`: `"Capel-Edwards" "Long-term administration of progesterone to the female beagle dog" "sterile abscesses" OR "vehicle" OR "subcutaneous"` → Confirmed bibliographic citation in Toxicol Appl Pharmacol (1973); only raypeat.com and mirrors contained the quoted sterile-abscess/vehicle excerpts; full text paywalled.
