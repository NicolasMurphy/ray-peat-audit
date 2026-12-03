---
type: source
source_id: SRC-0487
first_author: Hans
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: unretrievable
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0487: Hans Selye (canola oil and stearic acid cardiac necrosis study)

## Bibliographic Metadata
- **Authors:** Hans
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
No study by Hans Selye testing canola oil (developed/trademarked in 1978) and stearic acid preventing cardiac necrosis exists in PubMed or scholarly records. Selye published studies on corn oil and various fats sensitizing steroid/electrolyte-conditioned rats to myocardial necrosis (Selye 1958, Proc Soc Exp Biol Med, PMID 13554542; Selye et al. 1969, Am J Cardiol, PMID 5771043). Peat appears to have conflated/misattributed Selye's 1958-1969 conditioning experiments with the 1982-1983 Canadian studies by Farnworth/Kramer et al. (PMIDs 7057261, 7098776) and Clandinin & Yamashiro (1983, PMID 6686716), which fed male rats low-erucic rapeseed (canola) oil plus cocoa butter or tristearin and found reduced—not abolished—myocardial lesion incidence/severity.

## Dependent Claims
- [[CLM-0456 - pufa mobilized first in stress sfa preferentially oxidized]] (`explicitly_cited`, fidelity: `unretrievable`, in [[fats-functions-malfunctions]]) — No Hans Selye study of canola oil and stearic acid cardiac necrosis exists in PubMed or scholarly archives; Peat appears to have misattributed the 1982-1983 Canadian Kramer/Farnworth/Clandinin rapeseed-oil + cocoa-butter/tristearin rat studies to Hans Selye (whose actual 1958/1969 papers studied steroid/electrolyte conditioning with corn oil/various fats).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Selye H[au] AND (oil OR fat OR lipid OR fatty OR stearic OR palmitic OR rapeseed OR canola OR erucic) AND (cardiac OR myocardial OR heart)` → Returned Selye's corn-oil/fat sensitization papers (PMIDs 13554542 [1958], 5771043 [1969]) and steroid/DHT cardiopathy papers; zero Selye papers on canola oil, rapeseed oil, erucic acid, or stearic acid.
- `pubmed_search.py`: `(Kramer JK[au] OR Farnworth ER[au] OR Trenholm HL[au] OR Beare-Rogers[au]) AND (rapeseed OR canola) AND (stearic OR palmitic OR saturated) AND (myocardial OR cardiac OR heart)` → Identified actual 1982-1983 Canadian rapeseed-oil + saturated-fat rat myocardial lesion studies (Farnworth et al. 1982 PMID 7057261; Kramer et al. 1982 PMID 7098776; plus Clandinin & Yamashiro 1983 PMID 6686716 on tristearin).
- `search_web`: `"Selye" ("canola" OR "rapeseed" OR "erucic" OR "stearic acid") "myocardial" OR "cardiac necrosis" -peat -raypeat -forum -functionalps` → Confirmed no independent scholarly record of a Hans Selye canola-oil + stearic-acid heart necrosis study exists outside Ray Peat-derived web citations.
