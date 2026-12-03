---
type: source
source_id: SRC-3589
first_author: "Physicians'"
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=A040646"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: full_text
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3589: Physicians' Desk Reference (corticosteroid indications across arthritic disorders)

## Bibliographic Metadata
- **Authors:** Physicians'
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=A040646
- **Retrieval Status:** `full_text` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Official FDA-approved oral Hydrocortisone Tablets labeling (ANDA040646; see also Solu-Cortef NDA009866), which is the exact regulatory text reprinted in the Physicians' Desk Reference (PDR). Under Section 2 (Rheumatic Disorders), oral hydrocortisone is indicated 'As adjunctive therapy for short-term administration (to tide the patient over an acute episode or exacerbation) in: Psoriatic arthritis, Rheumatoid arthritis (including juvenile rheumatoid arthritis), Ankylosing spondylitis, Acute and subacute bursitis, Acute nonspecific tenosynovitis, Acute gouty arthritis, Post-traumatic osteoarthritis, Synovitis of osteoarthritis, Epicondylitis.' Under Clinical Pharmacology (NDA009866), corticosteroids are used for replacement in primary/secondary adrenocortical insufficiency and for pharmacological anti-inflammatory effects in rheumatic disorders—NOT because rheumatic disorders stem from hypothyroidism-induced adrenal exhaustion.

## Dependent Claims
- [[CLM-0967 - thyroid hypoglycemia adrenal axis drives stress cortisone]] (`explicitly_cited`, fidelity: `extrapolates`, in [[tissue-destruction]]) — Directly confirms Peat's verbatim enumeration of the 9 FDA/PDR rheumatic indications for short-term adjunctive hydrocortisone therapy. However, Peat extrapolates these anti-inflammatory drug indications as evidence that arthritis, allergies, and colitis arise from hypothyroidism-induced 'adrenal exhaustion' / cortisone deficiency curable by thyroid, vitamin A, protein, or red/orange skin light—none of which is supported by FDA corticosteroid labeling.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `openfda_search.py`: `openfda.generic_name:"HYDROCORTISONE" AND openfda.route:"ORAL"` → Retrieved full FDA Indications and Usage and Warnings sections for oral Hydrocortisone Tablets (ANDA040646, ANDA220329), matching all 9 rheumatic disorders listed by Peat verbatim.
- `openfda_search.py`: `openfda.brand_name:"CORTEF"` → Retrieved FDA Clinical Pharmacology and Indications for Solu-Cortef (NDA009866) distinguishing endocrine replacement from anti-inflammatory rheumatic indications.
