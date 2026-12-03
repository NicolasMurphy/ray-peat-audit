---
type: source
source_id: SRC-1277
first_author: Gharib
year: 2003
journal_or_venue: "Endocrine practice : official journal of the American College of Endocrinology and the American Association of Clinical Endocrinologists"
source_type: journal_article
doi: 10.4158/EP.9.1.64
pmid: 12917095
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/12917095/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1277: Gharib (2003). American Association of Clinical Endocrinologists medical guidelines for clinical practice for growth hormone use in adults and children--2003 update. Endocrine practice : official journal of the American College of Endocrinology and the American Association of Clinical Endocrinologists.

## Bibliographic Metadata
- **Authors:** Gharib H, Cook DM, Saenger PH, Bengtsson BA, Feld S, Nippoldt TB, Rodbard HW, Seibel JA, Vance ML, Zimmerman D, American Association of Clinical Endocrinologists Growth Hormone Task Force
- **Year:** `2003` | **Venue:** Endocrine practice : official journal of the American College of Endocrinology and the American Association of Clinical Endocrinologists
- **Identifiers:** PMID `12917095` | DOI `10.4158/EP.9.1.64` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/12917095/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Parser mis-resolution: DB-linked PMID 12917095 (Gharib et al., 2003, Endocr Pract 9(1):64-76, metadata only) is the 2003 AACE Growth Hormone guideline, unrelated to TSH. Peat's inline reference ('In 2003, the American Association of Clinical Endocrinologists changed their guidelines for the normal range to 0.3 to 3.0 microIU/ml') actually refers to the AACE Hyperthyroidism and Hypothyroidism Guidelines (Baskin HJ et al., Nov-Dec 2002, Endocr Pract 8(6):457-469, PMID 15260011, DOI 10.4158/1934-2403-8.6.457; publicized via AACE's Jan 2003 press release advocating 0.3-3.0 mIU/L). Baskin et al. (2002) state that serum TSH is the single best screening test for mild thyroid hormone excess or deficiency, recommend tailored levothyroxine replacement, and define an upper AND lower normal boundary (0.3-3.0 mIU/L) rather than endorsing TSH <1.0 or suppressed TSH as harmless.

## Dependent Claims
- [[CLM-0658 - elevated tsh directly pathogenic proinflammatory healthy b]] (`explicitly_cited`, fidelity: `extrapolates`, in [[hypothyroidism]]) — Note: DB PMID 12917095 is a parser mismatch (GH guideline); against Peat's actually intended 2002/2003 AACE thyroid guideline (Baskin et al., 2002, PMID 15260011), Peat accurately cites the 0.3-3.0 mIU/L reference-range revision as partial context/critique ('less arbitrary... still isn't based on an understanding'), while the guideline itself treats TSH strictly as a feedback biomarker with both upper and lower safety limits (0.3-3.0 mIU/L) rather than a direct inflammatory toxin whose suppression below 1.0 or near zero is harmless.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 12917095` → Confirmed PMID 12917095 is AACE 2003 Growth Hormone guideline (metadata only, parser mismatch).
- `pubmed_search.py`: `Baskin[Author] AND 2002[dp] AND "hypothyroidism" AND "Endocr Pract"[ta]` → Retrieved abstract for intended AACE thyroid guideline (Baskin et al., 2002, PMID 15260011 / 27762623).
