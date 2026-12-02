---
type: source
source_id: SRC-1653
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 14850955
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14850955/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1653: Unknown (n.d.). Hertz R, Cromer J.K., Young J.P. and Westfall B.B., pages 366-374, in Symposium on Steroids in Experimental and Clinical Practice, Abraham W.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `14850955` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14850955/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bibliographic indexing confirmed: Hertz R, Cromer JK, Young JP, Westfall BB, 'Observations on the effect of progesterone on carcinoma of the cervix,' published in J Natl Cancer Inst 1951 Apr;11(5):867-875 (PMID 14850955) and reprinted pp. 366-374 in Symposium on Steroids in Experimental and Clinical Practice, ed. Abraham White (Blakiston, 1951). Neither PubMed nor open-access web archives provide an abstract or digitized full text of the 1951 JNCI article or Blakiston symposium chapter, so exact patient outcomes, histologic regression rates, funding disclosures, and the verbatim concluding sentence quoted by Peat could not be independently verified.

## Dependent Claims
- [[CLM-0514 - progesterone protects against cancer not carcinogenic]] (`explicitly_cited`, fidelity: `unretrievable`, in [[cancer-progesterone]]) — Bibliographic existence of Hertz et al. (1951, JNCI PMID 14850955; Blakiston symposium pp. 366-374) is confirmed, but no abstract or open-access full text could be retrieved to verify the extent of cervical tumor regression or continuous-vs-intermittent dosing claims.
- [[CLM-0525 - estrogen industry pr campaign pricing whi compounding peti]] (`explicitly_cited`, fidelity: `unretrievable`, in [[cancer-progesterone]]) — Because neither an abstract nor digitized full text of Hertz et al. (1951) is retrievable open-access, Peat's verbatim quotation ('We do not consider the regressive changes observed to be sufficient...') and his framing of it as evidence of anti-progesterone institutional bias cannot be independently verified against the primary text.

## Raw Citations in Peat's Articles
- [[cancer-progesterone]] (ref #29): Hertz R, Cromer J.K., Young J.P. and Westfall B.B., pages 366-374, in Symposium on Steroids in Experimental and Clinical Practice, Abraham White, Blakiston, 195.

## Retrieval Search Log
- `pubmed_search.py`: `Hertz[Author] AND Cromer[Author] AND cervix` → Confirmed PMID 14850955 (Hertz et al., J Natl Cancer Inst 1951 Apr;11(5):867-875) with no abstract indexed.
- `search_web`: `"Symposium on Steroids in Experimental and Clinical Practice" "Hertz" "Cromer" "366" progesterone carcinoma cervix` → Confirmed the Blakiston 1951 symposium republication (pp. 366-374) of Hertz et al. (1951 JNCI); no open-access full text retrieved.
- `search_web`: `"Observations on the Effect of Progesterone on Carcinoma of the Cervix" site:academic.oup.com/jnci OR "10.1093/jnci"` → Confirmed metadata-only JNCI 1951 record; full text behind paywall/print archive.
