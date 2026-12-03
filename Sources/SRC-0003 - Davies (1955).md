---
type: source
source_id: SRC-0003
first_author: Davies
year: 1955
journal_or_venue: The Lancet
source_type: journal_article
doi: 10.1016/s0140-6736(55)92118-8
pmid: 14392947
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14392947/"
language: en
region_note: null
resolution_method: crossref
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0003: Davies (1955). RESERPINE IN THE TREATMENT OF ANXIOUS AND DEPRESSED PATIENTS. The Lancet.

## Bibliographic Metadata
- **Authors:** Davies D.L., Shepherd Michael
- **Year:** `1955` | **Venue:** The Lancet
- **Identifiers:** PMID `14392947` | DOI `10.1016/s0140-6736(55)92118-8` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14392947/
- **Retrieval Status:** `metadata_only` (resolved via `crossref`)
- **Language / Region:** en / Standard
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Davies DL, Shepherd M (1955, Lancet 266(6881):117-120; PMID 14392947; DOI 10.1016/s0140-6736(55)92118-8; note Peat wrote vol. 269). Confirmed MEDLINE and OpenAlex (W2058861638) bibliographic indexing for this early randomized placebo-controlled trial of reserpine in anxious and depressed outpatients, but neither PubMed nor OpenAlex provides an abstract or open-access full text (paywalled 1955 Lancet article). Peer-reviewed historical psychopharmacology analyses (e.g., Baumeister et al., 2003, J Hist Neurosci, PMID 12953623) note that Davies & Shepherd (1955) reported symptomatic improvement in anxious/depressed outpatients treated with reserpine in a 54-patient controlled trial.

## Dependent Claims
- [[CLM-0044 - ssri serotonin elevation does not explain antidepressant effect]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-depression-aggression]]) — Only MEDLINE and OpenAlex bibliographic metadata were directly retrievable for Davies & Shepherd (1955, Lancet, PMID 14392947); no abstract or open-access full text is available to verify exact patient outcomes or depression-vs-anxiety breakdown, though secondary historical literature confirms it was an early controlled trial reporting benefit of reserpine in anxious/depressed outpatients.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #3): The Lancet 269 (1955): 117-20. "Reserpine in the Treatment of Anxious and Depressed Patients," Davies DL and Shepherd M.

## Retrieval Search Log
- `pubmed_search.py`: `Davies DL[au] AND Shepherd M[au] AND reserpine AND 1955[dp]` → Confirmed PMID 14392947 and DOI 10.1016/s0140-6736(55)92118-8 in The Lancet (1955); abstract is null on PubMed.
- `OpenAlex`: `https://api.openalex.org/works/https://doi.org/10.1016/s0140-6736(55)92118-8` → Confirmed OpenAlex record W2058861638; abstract_inverted_index is null and no open-access full text is available.
- `search_web`: `"Davies" "Shepherd" "Reserpine in the Treatment of Anxious and Depressed Patients" Lancet 1955` → Confirmed historical descriptions of Davies & Shepherd (1955) as a 54-patient controlled outpatient trial reporting improvement with reserpine; original Lancet text remains paywalled.
