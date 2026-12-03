---
type: source
source_id: SRC-0626
first_author: William
year: 1936
journal_or_venue: null
source_type: journal_article
doi: 10.1093/jn/16.6.511
pmid: null
pmcid: null
canonical_url: "https://doi.org/10.1093/jn/16.6.511"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0626: William Brown / Brown, et al. (1936)

## Bibliographic Metadata
- **Authors:** William
- **Year:** `1936` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `10.1093/jn/16.6.511` | PMCID `none`
- **URL:** https://doi.org/10.1093/jn/16.6.511
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Brown WR, Hansen AE, Burr GO, McQuarrie I (1938, J Nutr 16(6):511-524; DOI 10.1093/jn/16.6.511; misdated by Peat as 'Brown, et al., 1936'). Titled 'Effects of Prolonged Use of Extremely Low-Fat Diet on an Adult Human Subject.' Not indexed in PubMed, and OpenAlex confirms closed access with no digitized abstract; primary full text could not be retrieved to directly audit Peat's specific plasma-PUFA comparison in CLM-0496.

## Dependent Claims
- [[CLM-0489 - serum cholesterol inversely regulated by thyroid rate]] (`explicitly_cited`, fidelity: `unretrievable`, in [[sugar-issues]]) — Only bibliographic metadata and secondary summaries were retrieved (not indexed in PubMed; full PDF behind paywall). Notably, Peat's own prose acknowledges that Brown et al. concluded 'There was no essential change in the serum cholesterol as a result of the change in diet' and did not link their n=1 dietary experiment to thyroid regulation.
- [[CLM-0491 - pufa suppress metabolic rate impair sugar oxidation]] (`explicitly_cited`, fidelity: `unretrievable`, in [[sugar-issues]]) — Primary full text and publisher abstract of Brown et al. (1938, J Nutr 16(6):511-524; misdated by Peat as 1936) are paywalled and not indexed in PubMed or OpenAlex abstract records (metadata_only). Consequently, citation fidelity is scored unretrievable per protocol, though bibliographic indexing confirms it was an uncontrolled n=1 low-fat diet study rather than controlled proof that dietary PUFAs cause human diabetes.
- [[CLM-0496 - fructose oxidizes redox ethanol antioxidant endotoxin]] (`explicitly_cited`, fidelity: `unretrievable`, in [[sugar-issues]]) — Metadata-only 1938 n=1 study (misdated 1936 by Peat; not in PubMed; closed access with no abstract in OpenAlex); primary data cannot be directly audited.
- [[CLM-0505 - fructose sucrose lower phosphate enhance mineral bone]] (`explicitly_cited`, fidelity: `unretrievable`, in [[sugar-issues]]) — Duplicate/misdated (1936 vs Dec 1938) citation of Brown et al. (1938, J Nutr 16:511-524, DOI 10.1093/jn/16.6.511). Full text is paywalled and not indexed in PubMed (metadata_only), preventing independent verification of the reported serum inorganic phosphorus values.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `search_web`: `"Effects of prolonged use of extremely low-fat diet on an adult human subject" Brown Hansen Burr 1938 cholesterol` → Confirmed bibliographic citation and secondary summaries of Brown et al. (1938, J Nutr 16(6):511-524).
- `search_web`: `"10.1093/jn/16.6.511" OR ("Effects of prolonged use of extremely low-fat diet" "doi")` → Verified canonical DOI 10.1093/jn/16.6.511; neither PubMed abstract nor open full text retrieved.
- `pubmed_search.py`: `Brown[au] AND "low-fat diet" AND 1938[dp]` → 1938 J Nutr volume not indexed in PubMed.
- `search_web`: `"Brown" "Hansen" "Burr" "McQuarrie" 1938 "Effects of prolonged use of extremely low-fat diet on an adult human subject" "Journal of Nutrition"` → Verified bibliographic record (J Nutr 16(6):511-524, Dec 1938, DOI 10.1093/jn/16.6.511) and CABI/Scilit summary; full text paywalled; inorganic phosphorus values only surfaced via raypeat.com.
- `pubmed_search.py`: `Brown[au] AND Burr[au] AND 1938[dp]` → Not indexed in PubMed MEDLINE (pre-1946 coverage gap).
- `openalex`: `https://api.openalex.org/works/https://doi.org/10.1093/jn/16.6.511` → Confirmed 1938 Journal of Nutrition record (DOI 10.1093/jn/16.6.511), open_access=closed, abstract_inverted_index=null.
- `search_web`: `"Effects of prolonged use of extremely low-fat diet on an adult human subject" "Brown" "1938" full text pdf OR jn.nutrition.org` → Confirmed Oxford Academic paywalled publication (J Nutr 16(6):511-524, 1938) and secondary bibliographic summaries; no open primary full text or publisher abstract retrieved.
- `OpenAlex`: `https://api.openalex.org/works/https://doi.org/10.1093/jn/16.6.511` → Confirmed bibliographic metadata for Brown et al. (1938, J Nutr 16(6):511-524), closed access (is_oa=false, no abstract_inverted_index).
