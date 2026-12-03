---
type: source
source_id: SRC-2403
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1093/ajcn/62.3.647
pmid: 7661130
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7661130/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2403: Unknown (1995). J. Masse, "Nutrition, thyroid hormones, body temperature, and mortality of elderly patients with acute illnesses," Am. J. Clin. Nutr. 62(3),.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7661130` | DOI `10.1093/ajcn/62.3.647` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7661130/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Massé J (1995, Am J Clin Nutr 62(3):647-648; PMID 7661130, DOI 10.1093/ajcn/62.3.647). Indexed in PubMed as a Comment/Letter without an abstract and confirmed closed-access with no abstract or open repository full text in OpenAlex. Comments on Nogués et al. (1995, Am J Clin Nutr 61(3):597-602; PMID 7872226), which examined hypoalbuminemia, low T3/high rT3 (non-thyroidal illness), mild hypothermia (<36.5 C), and in-hospital mortality in 67 acutely ill elderly patients.

## Dependent Claims
- [[CLM-0819 - cold brain syndrome dementia misdiagnosis hormonal reversa]] (`bibliography_inferred`, fidelity: `unretrievable`, in [[alzheimers2]]) — Massé (1995, PMID 7661130) is a paywalled Comment/Letter with no PubMed abstract or open full text (metadata_only), so its exact contents cannot be audited directly. Its bibliographic target (Nogués et al. 1995, PMID 7872226) examined nutrition, non-thyroidal illness (low T3/high rT3), hypothermia, and acute in-hospital mortality in elderly patients—not cognitive dementia or rapid reversal of epileptic/senile dementia with progesterone, pregnenolone, and thyroid hormone.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #25): J. Masse, "Nutrition, thyroid hormones, body temperature, and mortality of elderly patients with acute illnesses," Am. J. Clin. Nutr. 62(3), 647-648, 1995.

## Retrieval Search Log
- `pubmed_search.py`: `Masse[au] AND 1995[dp] AND "Am J Clin Nutr"[ta] AND 647[pg]` → Resolved exact PubMed record PMID 7661130 and DOI 10.1093/ajcn/62.3.647 (Comment/Letter, no abstract).
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1093/ajcn/62.3.647` → Confirmed closed-access status (is_oa=false) with no abstract or repository full text.
- `pubmed_search.py`: `Nogues[au] AND "rectal temperature" AND 1995[dp]` → Retrieved target paper commented upon by Massé (Nogués et al. 1995, PMID 7872226) showing acute-illness hypothermia and low T3/high rT3 predicted hospital mortality in elderly patients (unrelated to dementia reversal).
