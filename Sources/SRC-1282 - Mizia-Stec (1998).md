---
type: source
source_id: SRC-1282
first_author: Mizia-Stec
year: 1998
journal_or_venue: Przeglad lekarski
source_type: journal_article
doi: null
pmid: 9741192
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9741192/"
language: pol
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

# SRC-1282: Mizia-Stec (1998). [Mastopathy and simple goiter--mutual relationships]. Przeglad lekarski.

## Bibliographic Metadata
- **Authors:** Mizia-Stec K, Zych F, Widala E
- **Year:** `1998` | **Venue:** Przeglad lekarski
- **Identifiers:** PMID `9741192` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9741192/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** pol / Standard
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Mizia-Stec K, Zych F, Widala E (1998, Przegl Lek 55(5):250-258; PMID 9741192). Polish clinical study (with English abstract) evaluating 65 women with mastopathy and 30 healthy controls via thyroid palpation, ultrasonography, and serum prolactin, TSH, T3, and T4. Found non-toxic goiter in 80% of mastopathy patients (significantly higher thyroid volume vs controls) and significantly elevated serum prolactin across all mastopathy subgroups, with no differences in premenopausal TSH, T3, or T4 (only postmenopausal mastopathy patients had lower T3).

## Dependent Claims
- [[CLM-0658 - elevated tsh directly pathogenic proinflammatory healthy b]] (`bibliography_inferred`, fidelity: `pending`, in [[hypothyroidism]])
- [[CLM-0670 - t3 and t4 exert direct anti inflammatory and immune stabil]] (`bibliography_inferred`, fidelity: `tangential`, in [[hypothyroidism]]) — Mizia-Stec et al. (1998, PMID 9741192) studied non-toxic goiter prevalence and serum prolactin/thyroid hormones in women with mastopathy and did not investigate anti-inflammatory or immune-stabilizing effects of T3/T4. It was linked to CLM-0670 solely because Peat's bibliography ref 19 concatenated a second paper onto the same entry (Rittenhouse & Redei 1997, Endocrinology 138(4):1434-9, PMID 9075699). Notably, Rittenhouse & Redei (1997) showed L-T4-induced hyperthyroidism suppressed streptococcal cell wall-induced IL-1beta and MIP-1alpha in rats by stimulating the HPA axis and increasing endogenous glucocorticoids (ACTH and corticosterone), rather than via Peat's proposed non-stress 'energized cellular resting state.'

## Raw Citations in Peat's Articles
- [[hypothyroidism]] (ref #19): Przegl Lek. 1998;55(5):250-8. [Mastopathy and simple goiter--mutual relationships] [Article in Polish] Mizia-Stec K, Zych F, Widala E. Non-toxic goitre was found in 80% patients with mastopathy, and the results of palpation examination of thyroid were confirmed by thyroid ultrasonographic examination. Non-toxic goitre was significantly more often in patients with mastopathy in comparison with healthy women, and there was found significantly higher thyroid volume in these patients. Endocrinology. 1997 Apr;138(4):1434-9. Thyroxine administration prevents streptococcal cell wall-induced inflammatory responses. Rittenhouse PA, Redei E.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 9741192` → Retrieved verified PubMed English abstract for Mizia-Stec et al. (1998, Przegl Lek).
- `pubmed_search.py`: `Rittenhouse[au] AND Redei[au] AND 1997[dp] AND 1434[pg]` → Also retrieved concatenated second paper from Peat's raw ref 19 (Rittenhouse & Redei 1997, Endocrinology 138(4):1434-9; PMID 9075699) for audit completeness.
