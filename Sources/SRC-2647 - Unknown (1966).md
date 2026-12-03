---
type: source
source_id: SRC-2647
first_author: Unknown
year: 1966
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0361-9230(88)90172-4
pmid: 3370499
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/3370499/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2647: Unknown (1966). J. W. Phillis and M. H. O'Regan, "Effects of estradiol on cerebral cortex neurons and their responses to adenosine," Br. Res. Bull. 20(2), 1.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1966` | **Venue:** Unknown
- **Identifiers:** PMID `3370499` | DOI `10.1016/0361-9230(88)90172-4` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3370499/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Phillis JW, O'Regan MH (1988, Brain Res Bull 20(2):151-5; PMID 3370499; duplicated in Peat's ref 10 with misprinted year 1966). Iontophoretic 17alpha- and 17beta-estradiol esters depressed spontaneous firing of ~50% of rat cerebral cortical neurons; 17beta-estradiol potentiated adenosine on 26%, antagonized adenosine on 42%, and antagonized uptake-resistant analog NECA on 76% of neurons, leading authors to propose that antagonism of endogenous adenosine may account for 17beta-estradiol's CNS excitant actions.

## Dependent Claims
- [[CLM-0852 - estrogen antagonizes endogenous adenosine driving brain ex]] (`explicitly_cited`, fidelity: `supports`, in [[epilepsy-progesterone]]) — Directly matches Peat's inline hypothesis (verbatim echo of the abstract's concluding sentence) that antagonism of endogenous adenosine may contribute to 17beta-estradiol's excitant CNS actions, while omitting that iontophoretic estradiol depressed spontaneous firing in ~half of tested cortical neurons and potentiated adenosine in 26%.

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #10): J. W. Phillis and M. H. O'Regan, "Effects of estradiol on cerebral cortex neurons and their responses to adenosine," Br. Res. Bull. 20(2), 151-155, 1966. (Antagonism to endogenous adenosine may account for the excitant actions of estradiol in the brain.)

## Retrieval Search Log
- `pubmed_search.py`: `Phillis[au] AND estradiol[ti] AND adenosine[ti] AND 1988[dp]` → Resolved misprinted-year duplicate (1966 -> 1988) to Phillis & O'Regan (1988, PMID 3370499) and retrieved abstract.
