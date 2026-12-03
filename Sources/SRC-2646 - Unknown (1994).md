---
type: source
source_id: SRC-2646
first_author: Unknown
year: 1994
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

# SRC-2646: Unknown (1994). R. D. Brinton, "The neurosteroid 3-alpha-hydroxy-5-alpha-pregnan-20-one induces cytoarchitectural regression in cultured fetal hippocampal n.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1994` | **Venue:** Unknown
- **Identifiers:** PMID `3370499` | DOI `10.1016/0361-9230(88)90172-4` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3370499/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Concatenated bibliography block containing Brinton RD (1994, J Neurosci 14:2763-74; PMID 7910201, PMC6577501, on allopregnanolone GABA-Cl channel neurite retraction reversed by estradiol—unrelated to adenosine) followed by Phillis JW, O'Regan MH (1988, Brain Res Bull 20(2):151-5; PMID 3370499)—the exact paper Peat cites inline for CLM-0852 (also duplicated as SRC-2647 with misprinted year 1966). Phillis & O'Regan (1988) found iontophoretic 17beta-estradiol depressed spontaneous firing of ~50% of rat cortical neurons, potentiated adenosine in 26%, antagonized adenosine in 42%, and antagonized uptake-resistant NECA in 76%, concluding that antagonism of endogenous adenosine may account for 17beta-estradiol's excitant CNS actions.

## Dependent Claims
- [[CLM-0852 - estrogen antagonizes endogenous adenosine driving brain ex]] (`explicitly_cited`, fidelity: `supports`, in [[epilepsy-progesterone]]) — Phillis & O'Regan (1988, embedded in this concatenated ref block) directly supports Peat's statement that 17beta-estradiol antagonizes purine/adenosine inhibition in a substantial subset of rat cortical neurons and may exert excitant actions via adenosine antagonism (though omitting that estradiol itself depressed spontaneous firing in ~50% of neurons and potentiated adenosine in 26%).

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #7): R. D. Brinton, "The neurosteroid 3-alpha-hydroxy-5-alpha-pregnan-20-one induces cytoarchitectural regression in cultured fetal hippocampal neurons," J. of Neuroscience 145(5 part 1), 2763-2774, 1994. J. W. Phillis and M. H. O'Regan, "Effects of estradiol on certain cortical neurons and their responses to adenosine," Br. Res. Bull. 20(2), 151-155, 1988.

## Retrieval Search Log
- `pubmed_search.py`: `Phillis[au] AND estradiol[ti] AND adenosine[ti] AND 1988[dp]` → Retrieved verified PubMed record and abstract for Phillis & O'Regan (1988, Brain Res Bull, PMID 3370499).
- `pubmed_search.py`: `Brinton[au] AND 1994[dp] AND "J Neurosci"[ta]` → Retrieved verified PubMed record and abstract for Brinton (1994, J Neurosci, PMID 7910201).
