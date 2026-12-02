---
type: source
source_id: SRC-0052
first_author: GADDUM
year: 1953
journal_or_venue: The Journal of physiology
source_type: journal_article
doi: null
pmid: 13085323
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/13085323/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0052: GADDUM (1953). Antagonism between lysergic acid diethylamide and 5-hydroxytryptamine. The Journal of physiology.

## Bibliographic Metadata
- **Authors:** GADDUM JH
- **Year:** `1953` | **Venue:** The Journal of physiology
- **Identifiers:** PMID `13085323` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/13085323/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Gaddum JH (1953, J Physiol 121(1):15P; PMID 13085323) is a brief Physiological Society proceedings communication titled 'Antagonism between lysergic acid diethylamide and 5-hydroxytryptamine.' Note that Peat misstated the journal name as 'Quart J exp Physiol 1953, 121, 15P' instead of The Journal of Physiology. Direct retrieval of the verbatim primary text was not possible: PubMed contains bibliographic metadata and MeSH terms only (no abstract, no DOI, no PMCID); OpenAlex (W2416727632) confirms no DOI, no abstract, and no open-access repository copy; PMC indexes 63 items from J Physiol 1953 vol 121 (including 1P–2P and 19P–20P) but omits 15P as an indexed record; and web/Internet Archive/Wiley searches did not yield the verbatim text of 15P. Peer-reviewed historical reviews (Green 2008, Br J Pharmacol 154:1583–1599, PMC2518468; Nichols 2016, Pharmacol Rev 68:264–355, PMC4813425) document that Gaddum (1953) 15P reported LSD antagonism of 5-HT in peripheral smooth muscle, whereas Peat's verbatim CNS quotation ('that the mental effects of lysergic acid diethylamide are due to interference with the normal action of this HT') actually comes from Amin, Crawford & Gaddum (1954, J Physiol 126:596–618, PMC1365880).

## Dependent Claims
- [[CLM-0157 - serotonin intestinal smooth muscle vascular contraction]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Only MEDLINE bibliographic metadata/MeSH (PMID 13085323) could be retrieved after checking PubMed, PMC (J Physiol 1953 vol 121), OpenAlex (W2416727632), Wiley, and Internet Archive; verbatim full text of page 15P was not directly accessible for primary fidelity verification.
- [[CLM-0158 - lsd antagonizes serotonin smooth muscle contraction]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Only MEDLINE metadata/MeSH (PMID 13085323) was directly retrievable after searching PubMed, PMC, OpenAlex, Wiley, and Internet Archive; although the title and secondary historical reviews (Green 2008 PMC2518468; Nichols 2016 PMC4813425) indicate peripheral smooth-muscle LSD–5-HT antagonism, verbatim primary text was not directly inspected.
- [[CLM-0160 - lsd mental effects via central serotonin interference]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Verbatim text of Gaddum (1953) 15P was not directly retrievable from PubMed, PMC, OpenAlex, Wiley, or Internet Archive. Note that historical reviews (Green 2008 PMC2518468; Nichols 2016 PMC4813425) indicate 15P reported peripheral tissue antagonism, and Peat's exact verbatim quotation ('that the mental effects of lysergic acid diethylamide are due to interference with the normal action of this HT') actually originates from Amin, Crawford & Gaddum (1954, J Physiol 126:596–618), not Gaddum (1953) 15P.

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #24): Quart J exp Physiol 1953, 121, 15P, Antagonism between lysergic acid diethylamide and 5- hydroxytryptamine, Gaddum JH.

## Retrieval Search Log
- `pubmed`: `PMID 13085323 (live efetch verification)` → Verified MEDLINE bibliographic indexing (J Physiol 1953 Jul;121(1):15P) and MeSH terms; no abstract, no DOI, no PMCID.
- `pmc`: `"J Physiol"[Journal] AND 1953[dp] AND 121[vol] (esearch + esummary on all 63 items)` → PMC digitized J Physiol 1953 vol 121 articles and selected proceedings (1P–2P PMC1365891, 19P–20P PMC1365888), but did not index page 15P individually.
- `openalex`: `pmid:13085323 (W2416727632)` → Confirmed doi=None, is_oa=False, any_repository_has_fulltext=False, and no abstract.
- `web_search`: `site:physoc.onlinelibrary.wiley.com OR site:archive.org "Antagonism between lysergic acid diethylamide and 5-hydroxytryptamine" Gaddum 15P` → No accessible verbatim full text of 15P retrieved; historical reviews in PMC (Green 2008 PMC2518468; Nichols 2016 PMC4813425) corroborate that 15P reported peripheral smooth-muscle 5-HT antagonism by LSD.
