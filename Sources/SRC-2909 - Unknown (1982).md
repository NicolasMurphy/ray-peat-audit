---
type: source
source_id: SRC-2909
first_author: Unknown
year: 1982
journal_or_venue: null
source_type: journal_article
doi: "10.1002/1097-0142(19821201)50:11<2417::aid-cncr2820501129>3.0.co;2-i"
pmid: 7139535
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7139535/"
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

# SRC-2909: Unknown (1982). H. W. Simpson, et al., "Bimodal age-frequency distribution of epitheliosis in cancer mastectomies, Cancer 50, 2417-2422, 1982; S. R. Welling.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1982` | **Venue:** Unknown
- **Identifiers:** PMID `7139535` | DOI `10.1002/1097-0142(19821201)50:11<2417::aid-cncr2820501129>3.0.co;2-i` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7139535/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Combined ref 29 in prostate-cancer cites three human breast pathology studies, all retrieved via PubMed: (1) Simpson HW et al. (1982, Cancer 50(11):2417-2422, PMID 7139535) audited 500 breast cancer mastectomies and found bimodal age-frequency concurrence of epitheliosis (high in early 40s, low late 50s, high in elderly), interpreting reproductive-age epitheliosis as ovary-dependent but noting elderly epitheliosis was only slightly higher than noncancerous post-mortem breasts and likely mostly indolent autonomous cancer (only a small proportion extraovarian estrogen); (2) Wellings SR, Jensen HM & Marcum RG (1975, J Natl Cancer Inst 55(2):231-273, PMID 169369) mapped terminal ductal-lobular units (TDLU) and atypical lobules as precancerous breast lesions; (3) Jensen HM, Rice JR & Wellings SR (1976, Science 191:295-297, PMID 1246614) confirmed atypical lobules form a continuum from normal breast epithelium to DCIS. None of the three papers examines prostate cancer, vitamin A, or thyroid hormone.

## Dependent Claims
- [[CLM-0886 - vitamin a antagonizes estrogen to restrain glandular epith]] (`explicitly_cited`, fidelity: `extrapolates`, in [[prostate-cancer]]) — Accurately reflects Simpson et al. (1982, PMID 7139535) on bimodal age distribution of breast epitheliosis and Wellings (1975)/Jensen (1976) on atypical breast TDLU lesions—though Simpson et al. explicitly noted elderly 'epitheliosis' is largely autonomous indolent cancer rather than estrogen-driven. None of the three breast pathology papers studies prostate tissue, vitamin A deficiency/supplementation, or thyroid prevention.

## Raw Citations in Peat's Articles
- [[prostate-cancer]] (ref #29): H. W. Simpson, et al., "Bimodal age-frequency distribution of epitheliosis in cancer mastectomies, Cancer 50, 2417-2422, 1982; S. R. Wellings, et al., "Atlas of subgross pathology of the human breast with special reference to possible precancerous lesions," J. Nat. Cancer Inst. 55, 231-273, 1975; H. M. Jensen, et al., "Preneoplastic lesions in the human breast," Science, N.Y. 191, 295-297,1976.

## Retrieval Search Log
- `pubmed_search.py`: `(Simpson[au] AND epitheliosis AND 1982[dp]) OR (Wellings[au] AND "Atlas of subgross pathology" AND 1975[dp]) OR (Jensen[au] AND "Preneoplastic lesions in the human breast" AND 1976[dp])` → Resolved all three bundled papers (PMIDs 7139535, 169369, 1246614) with full abstracts.
