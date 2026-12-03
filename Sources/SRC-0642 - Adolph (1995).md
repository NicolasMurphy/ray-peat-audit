---
type: source
source_id: SRC-0642
first_author: Adolph
year: 1995
journal_or_venue: Der Anaesthesist
source_type: journal_article
doi: 10.1007/s001010050212
pmid: 8678268
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8678268/"
language: ger
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0642: Adolph (1995). [Fructose vs. glucose in total parenteral nutrition in critically ill patients]. Der Anaesthesist.

## Bibliographic Metadata
- **Authors:** Adolph M, Eckart A, Eckart J
- **Year:** `1995` | **Venue:** Der Anaesthesist
- **Identifiers:** PMID `8678268` | DOI `10.1007/s001010050212` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8678268/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** ger / Standard
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Adolph M, Eckart A, Eckart J (1995, Anaesthesist 44(11):770-81). Randomized crossover trial in 20 aseptic surgical ICU patients comparing isocaloric intravenous fructose+lipids vs glucose+lipids total parenteral nutrition over 10 h. Parenteral fructose produced a significantly smaller rise in blood glucose and a LESS pronounced rise in serum insulin than parenteral glucose, and concomitant lipid administration did NOT impair glucose utilization. Note: this record was linked to CLM-0510 only because Peat's sugar-issues bibliography ref 1 concatenated Adolph et al. (1995) directly onto Al-Waili (2004, J Med Food 7(1):100-7, PMID 15117561), which is the paper Peat actually cites inline for honey.

## Dependent Claims
- [[CLM-0502 - fructose sucrose raise thermogenesis less fattening]] (`explicitly_cited`, fidelity: `pending`, in [[sugar-issues]])
- [[CLM-0510 - honey anti inflammatory lowers crp homocysteine lipids]] (`explicitly_cited`, fidelity: `tangential`, in [[sugar-issues]]) — Linked to CLM-0510 solely via a bibliography line-concatenation artifact merging Adolph et al. (1995, PMID 8678268, IV fructose vs glucose TPN in surgical ICU patients) with Peat's actual inline citation Al-Waili (2004, J Med Food 7(1):100-7, PMID 15117561). Adolph et al. (1995) does not evaluate honey, ulcers, colitis, CRP, or homocysteine (and found IV fructose raised insulin less than glucose). Notably, Peat's intended inline source Al-Waili (2004, PMID 15117561) DOES report small pilot (n=5-9) reductions in CRP, homocysteine, glucose, and lipids and higher insulin than sucrose in 5 diabetic subjects, yet found 'artificial honey' (pure free glucose + free fructose) INCREASED triglycerides and LDL-C in hyperlipidemic subjects—directly undercutting Peat's proposed free-fructose/free-glucose mechanism.

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #1): Anaesthesist 1995 Nov;44(11):770-81. [Fructose vs. glucose in total parenteral nutrition in critically ill patients] Adolph M, Eckart A, Eckart J. J Med Food. 2004 Spring;7(1):100-7. Natural honey lowers plasma glucose, C-reactive protein, homocysteine, and blood lipids in healthy, diabetic, and hyperlipidemic subjects: comparison with dextrose and sucrose.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 8678268` → Retrieved PubMed metadata, DOI, and complete abstract for Adolph et al. (1995).
- `pubmed_search.py`: `"Natural honey lowers plasma glucose" AND Al-Waili[au]` → Also retrieved the concatenated second paper in ref 1: Al-Waili NS (2004, J Med Food 7(1):100-7, PMID 15117561) reporting pilot reductions in CRP, homocysteine, glucose, and lipids with natural honey (n=5-9), whereas artificial honey (pure free glucose + free fructose) raised TG and LDL-C in hyperlipidemic patients.
