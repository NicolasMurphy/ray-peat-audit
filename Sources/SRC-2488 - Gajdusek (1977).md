---
type: source
source_id: SRC-2488
first_author: Gajdusek
year: 1977
journal_or_venue: null
source_type: journal_article
doi: 10.1126/science.142303
pmid: 142303
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/142303/"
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

# SRC-2488: Gajdusek (1977). Science 197: 943-960(1977). Unconventional viruses and the origin and disappearance of kuru. Gajdusek, D.C.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1977` | **Venue:** Unknown
- **Identifiers:** PMID `142303` | DOI `10.1126/science.142303` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/142303/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Gajdusek DC (1977, Science 197(4307):943-960, 'Unconventional viruses and the origin and disappearance of kuru', PMID 142303, DOI 10.1126/science.142303). Published version of Gajdusek's Dec 13, 1976 Nobel Lecture summarizing Fore kuru epidemiology, endocannibalism transmission, and experimental transmission of kuru and CJD to primates. PubMed has bibliographic metadata only (no abstract) and the 1977 Science full text is paywalled.

## Dependent Claims
- [[CLM-0828 - field and alper established nucleic acid free scrapie befo]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[madcow]]) — Adversarial citation (Peat critiques Gajdusek's 1976 Nobel Prize as an award for an invalid 'slow virus' theory), but the 1977 Science article carries metadata only on PubMed and paywalled full text, preventing direct text-level fidelity scoring.
- [[CLM-0829 - gajdusek slow virus cannibalism kuru theory military cover]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[madcow]]) — Adversarial citation: Peat cites Gajdusek's 1977 Nobel lecture review solely to attack the transmissible/endocannibalism theory of kuru as 'scientific junk'. Because PubMed has metadata only and Science 1977 is paywalled (metadata_only), citation_fidelity is scored unretrievable.

## Raw Citations in Peat's Articles
- [[madcow]] (ref #47): Science 197: 943-960(1977). Unconventional viruses and the origin and disappearance of kuru. Gajdusek, D.C.

## Retrieval Search Log
- `pubmed_search.py`: `Gajdusek[Author] AND 1977[dp] AND Science[ta] AND kuru` → Verified PMID 142303 and DOI 10.1126/science.142303; PubMed carries no abstract and Science full text is paywalled.
- `pubmed_search.py`: `--pmids 142303` → Confirmed PubMed metadata for Gajdusek DC (1977, Science 197:943-960, PMID 142303); abstract is null.
