---
type: source
source_id: SRC-2738
first_author: ABBOTT
year: 1962
journal_or_venue: The Journal of physiology
source_type: journal_article
doi: 10.1113/jphysiol.1962.sp006893
pmid: 13858824
pmcid: PMC1359602
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/13858824/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2738: ABBOTT (1962). Volume changes in frog muscle during contraction. The Journal of physiology.

## Bibliographic Metadata
- **Authors:** ABBOTT BC, BASKIN RJ
- **Year:** `1962` | **Venue:** The Journal of physiology
- **Identifiers:** PMID `13858824` | DOI `10.1113/jphysiol.1962.sp006893` | PMCID `PMC1359602`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/13858824/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Abbott BC, Baskin RJ (1962, J Physiol 161(3):379-391; PMID 13858824; PMC1359602). Bibliographic metadata confirmed on PubMed, OpenAlex, and PMC, but no abstract is indexed and Wiley restricts PMC XML full-text download. Secondary web summary indicates the paper measured minute triphasic (~10^-5 cc/g) volume changes during frog sartorius muscle twitches linked to the active state of muscle contraction, unrelated to ocular lens cataracts.

## Dependent Claims
- [[CLM-0867 - cataracts are inflammatory energy deficit water disorderin]] (`explicitly_cited`, fidelity: `unretrievable`, in [[cataracts-water-energy-light-aging]]) — Direct abstract and full text of Abbott & Baskin (1962) could not be retrieved from PubMed, PMC XML, or OpenAlex due to missing historical abstract and Wiley XML restriction; fidelity is scored unretrievable per strict source-audit rules.
- [[CLM-0953 - entropy driven water protein contraction and atp mediated]] (`explicitly_cited`, fidelity: `extrapolates`, in [[phosphate-activation-aging]]) — Supports Peat's narrow observation that contracting frog muscle undergoes a minute transient volume decrease (~0.002%) linked to the active state, but Peat omits the preceding initial volume increase and isotonic shortening volume increase and extrapolates this tiny biophysical volume dip into a non-ATPase vicinal-to-bulk water phase transition.

## Raw Citations in Peat's Articles
- [[cataracts-water-energy-light-aging]] (ref #1): J Physiology 1962; 161, 379-391. Volume changes in frog muscle during contraction. Abbott C & Baskin RJ.
- [[phosphate-activation-aging]] (ref #1): J Physiology 1962; 161, 379-391. Volume changes in frog muscle during contraction. Abbott C & Baskin RJ.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 13858824` → Confirmed PubMed metadata, DOI, and PMCID PMC1359602 (historical 1962 scanned paper with no indexed PubMed abstract).
- `search_web`: `"Volume changes in frog muscle during contraction" "Abbott" "Baskin" "SUMMARY" "1." "volume"` → Verified PMC-indexed summary of biphasic isometric volume change (~10^-5 cm3/g: initial increase, active-state decrease, return; isotonic shortening increase).
- `pubmed_search.py`: `--pmids 13858824` → PubMed metadata confirmed (J Physiol 1962); abstract is null.
- `NCBI PMC efetch`: `db=pmc&id=1359602` → PMC returned publisher restriction notice prohibiting full-text XML download.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1113/jphysiol.1962.sp006893` → OpenAlex metadata confirmed; abstract_inverted_index is null.
