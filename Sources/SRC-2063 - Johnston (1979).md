---
type: source
source_id: SRC-2063
first_author: Johnston
year: 1979
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2063: Johnston (1979). C. C. Johnston, et al., "Age-related bone loss," pages 91-100 in U. S. Barrel, editor, Osteoporosis II, Grune and Stratton, N. Y., 1979. E.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1979` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Johnston CC, Norton JA, Khairi RA, Longcope C (1979, 'Age-related bone loss', pp. 91-100 in Osteoporosis II, ed. U.S. Barzel, Grune & Stratton, NY) is a 1979 bone-loss book chapter confirmed bibliographically without retrievable abstract or open full text. It was linked to CLM-0778 solely because Peat's unsplit reference block #8 concatenated Johnston 1979 with four other references ending in P. W. Stacpoole (1997, Metabolism 46(3):306-321, PMID 9054475, 'Lactic acidosis and other mitochondrial disorders'), a general review of congenital/acquired mitochondrial disorders that does not attribute malignant hyperthermia to hypothyroidism or CO2 deficiency.

## Dependent Claims
- [[CLM-0551 - progesterone protects against calcification osteoporosis a]] (`explicitly_cited`, fidelity: `unretrievable`, in [[osteoporosis]]) — 1979 book chapter verified bibliographically, but original data tables and text were not retrievable to verify Peat's claim that progesterone alone (not estrone, estradiol, or androgens) was lower in rapid bone losers.
- [[CLM-0606 - osteoporosis caused by estrogen exposure not deficiency]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])
- [[CLM-0621 - osteoporosis lifelong deficiency of respiratory energy and]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])
- [[CLM-0778 - malignant hyperthermia driven by hypothyroid respiratory d]] (`explicitly_cited`, fidelity: `unretrievable`, in [[osteoporosis]]) — Canonical record Johnston et al. (1979) is a metadata-only book chapter unrelated to malignant hyperthermia (linked due to reference-block concatenation with Stacpoole 1997, PMID 9054475, a general lactic acidosis review that does not support Peat's hypothyroid/CO2-depletion MH thesis).

## Raw Citations in Peat's Articles
- [[osteoporosis]] (ref #8): C. C. Johnston, et al., "Age-related bone loss," pages 91-100 in U. S. Barrel, editor, Osteoporosis II, Grune and Stratton, N. Y., 1979. E. I. Barengolts, et al., "Progesterone antagonist RU 486 has bone-sparing effects in ovariectomized rats," Bone 17(1), 21-25, 1995. "...progesterone prevents ovariectomy-induced bone loss." M. Kasra and M. D. Grynpas, "The effects of androgens on the mechanical properties of primnate bone," Bone 17(3), 265-270, 1995. D. J. Rickard, et al., "Importance of 1,25-dihydroxyvitamin D-3 and the nonadherent cells of marrow for osteoblast differentiation from rat marrow stromal cells," Bone 16(6), 671-678, 1995. ("...growth could be stimulated by...1,25-dihydroxyvitamin D-3, but not dexamethasone, 17 beta-estradiol, or retinoic acid...." D-3 and glucocorticoids "may regulate osteogenesis from the bone marrow but a similar role for estrogen is not supported.") P. W. Stacpoole, "Lactic acidosis and other mitochondrial disorders," Metabolism 46(3), 306-321, 1997.

## Retrieval Search Log
- `search_web`: `"Johnston" "Age-related bone loss" "Osteoporosis II" 1979 "Barzel" progesterone` → Verified 1979 book chapter citation in Osteoporosis II (ed. Barzel); full chapter text/tables not publicly digitized.
- `pubmed_search.py`: `Stacpoole[au] AND Metabolism[ta] AND 1997[dp] AND 306[pg]` → Verified concatenated Stacpoole (1997, Metabolism, PMID 9054475) abstract; primary canonical record Johnston et al. (1979 book chapter) remains metadata_only without digitized text.
