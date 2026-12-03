---
type: source
source_id: SRC-3546
first_author: Abram
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0003-9861(55)90070-9
pmid: 14350806
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14350806/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3546: Abram Hoffer

## Bibliographic Metadata
- **Authors:** Abram
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `14350806` | DOI `10.1016/0003-9861(55)90070-9` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14350806/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unreferenced inline attribution to psychiatrist Abram Hoffer in rosacea-inflammation-aging claiming Hoffer accidentally discovered niacin cured his bleeding gums, leading to its use in heart disease. Hoffer's classic indexed papers—Altschul, Hoffer & Stephen (1955, Arch Biochem Biophys 54(2):558-559, PMID 14350806, 'Influence of nicotinic acid on serum cholesterol in man') and Osmond & Hoffer (1962, Lancet 1(7224):316-319, PMID 14482545)—lack PubMed abstracts/open full text and notably tested NICOTINIC ACID (niacin), not niacinamide, for cholesterol lowering.

## Dependent Claims
- [[CLM-0500 - niacinamide lowers ffa regulates redox metabolic diseases]] (`explicitly_cited`, fidelity: `unretrievable`, in [[rosacea-inflammation-aging]]) — Peat gives no specific publication for Abram Hoffer, and Hoffer's indexed 1955/1962 papers lack PubMed abstracts or retrievable open full text (moreover, Hoffer's cardiovascular lipid work specifically used nicotinic acid, not niacinamide).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 14350806,13509726,14482545` → Verified bibliographic metadata for Hoffer's 1955/1958 nicotinic acid cholesterol papers and 1962 schizophrenia paper; all lack PubMed abstracts.
- `search_web`: `"Abram Hoffer" niacin OR niacinamide atherosclerosis OR cholesterol OR schizophrenia PubMed OR PMID` → Confirmed Hoffer's 1955 nicotinic acid cholesterol discovery and orthomolecular B3 schizophrenia work; primary bleeding-gums anecdote unverified in peer-reviewed abstracts.
