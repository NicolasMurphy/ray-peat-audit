---
type: source
source_id: SRC-0045
first_author: ERSPAMER
year: 1954
journal_or_venue: British journal of pharmacology and chemotherapy
source_type: journal_article
doi: 10.1111/j.1476-5381.1954.tb00812.x
pmid: 13149772
pmcid: PMC1509372
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/13149772/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0045: ERSPAMER (1954). Identification of the stable antidiuretic substance (stable ADS) of serum with 5-hydroxytryptamine. British journal of pharmacology and chemotherapy.

## Bibliographic Metadata
- **Authors:** ERSPAMER V, SALA G
- **Year:** `1954` | **Venue:** British journal of pharmacology and chemotherapy
- **Identifiers:** PMID `13149772` | DOI `10.1111/j.1476-5381.1954.tb00812.x` | PMCID `PMC1509372`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/13149772/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Erspamer V, Sala G (1954, Br J Pharmacol Chemother 9(1):31-6; PMID 13149772, PMCID PMC1509372). Bibliographic record confirmed on PubMed and PMC (title: 'Identification of the stable antidiuretic substance (stable ADS) of serum with 5-hydroxytryptamine'); no PubMed abstract exists and PMC XML download is publisher-restricted.

## Dependent Claims
- [[CLM-0168 - carcinoid excess serotonin flushing sweating diarrhea nausea pain]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Bibliographic indexing and title confirm Erspamer & Sala (1954, PMID 13149772) identified serum stable antidiuretic substance with 5-HT, but neither abstract nor full text could be retrieved via PubMed or PMC XML to audit experimental species, dosing, or clinical applicability.

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #17): Br. J. Pharmacol Chemother. 1954; 9(1):31-6. Identification of the stable antidiuretic substance (stable ADS) of serum with 5-hydroxytryptamine, Erspamer V, Sala G.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 13149772` → Verified PubMed metadata for Erspamer & Sala (1954, Br J Pharmacol Chemother 9:31-6, PMID 13149772, PMCID PMC1509372); no abstract indexed.
- `ncbi_pmc_efetch`: `db=pmc&id=PMC1509372` → PMC XML returned publisher restriction notice (no full-text body downloadable).
- `search_web`: `"Erspamer" "Sala" 1954 "stable antidiuretic substance" "5-hydroxytryptamine" PMC1509372` → Confirmed classic 1954 identification of serum stable ADS as 5-HT; original full text not directly retrieved.
