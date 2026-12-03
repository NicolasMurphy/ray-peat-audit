---
type: source
source_id: SRC-0751
first_author: Lieberman
year: 1984
journal_or_venue: null
source_type: journal_article
doi: 10.1210/edrv-5-1-128
pmid: 6368213
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/6368213/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0751: Lieberman (1984). 12. S. Lieberman, et aI., A heuristic proposal for understanding steroidogenic processes, Endocrine Reviews 5(1): 128-148, 1984.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1984` | **Venue:** Unknown
- **Identifiers:** PMID `6368213` | DOI `10.1210/edrv-5-1-128` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/6368213/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Lieberman S, Greenfield NJ, Wolfson A (1984, Endocr Rev 5(1):128-148; PMID 6368213, DOI 10.1210/edrv-5-1-128). PubMed lacks an abstract; OpenAlex indexes only the opening ~220-word introduction arguing that textbook linear steroidogenesis schemes oversimplify pathways by omitting sterol derivatives (e.g., cholesterol sulfate) and enzyme-complexed true intermediates. The full 21-page Oxford Academic review is paywalled, so Peat's specific assertion that pregnenolone acetate blocks pregnenolone-metabolizing enzymes could not be directly verified in the body text.

## Dependent Claims
- [[CLM-0534 - steroid acetates block steroid metabolizing enzymes danger]] (`explicitly_cited`, fidelity: `unretrievable`, in [[progesterone-deceptions]]) — Metadata/intro-snippet only: PubMed, OpenAlex, and Oxford Academic were searched, confirming bibliographic existence (Endocr Rev 5:128-148, 1984, PMID 6368213) and an opening snippet about cholesterol sulfate and enzyme-bound intermediates, but the paywalled 21-page full text could not be retrieved to verify Peat's specific claim that pregnenolone acetate blocks pregnenolone-metabolizing enzymes.

## Raw Citations in Peat's Articles
- [[progesterone-deceptions]] (ref #12): 12. S. Lieberman, et aI., A heuristic proposal for understanding steroidogenic processes, Endocrine Reviews 5(1): 128-148, 1984.

## Retrieval Search Log
- `pubmed_search.py`: `Lieberman[au] AND steroidogenic[ti] AND 1984[dp]` → Resolved exact bibliographic record (PMID 6368213, Endocr Rev 5:128-148, 1984), confirmed PubMed abstract is absent.
- `openalex_api`: `https://api.openalex.org/works/https://doi.org/10.1210/edrv-5-1-128` → Retrieved opening ~220-word introduction snippet (discussing cholesterol sulfate and enzyme-complexed intermediates) but no open-access full text.
- `search_web`: `site:academic.oup.com "A Heuristic Proposal for Understanding Steroidogenic Processes" Lieberman 1984 "pregnenolone acetate"` → Confirmed Oxford Academic review is paywalled; body text evaluating pregnenolone acetate enzyme inhibition is not publicly accessible.
