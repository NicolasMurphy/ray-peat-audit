---
type: source
source_id: SRC-2269
first_author: Hanes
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

# SRC-2269: Hanes (chloroform immunity in puppies via cholesterin esters, cited via MacCallum)

## Bibliographic Metadata
- **Authors:** Hanes
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Secondary inline attribution via MacCallum (1937) to 'Hanes' claiming relative immunity of puppies to chloroform poisoning is due to high tissue cholesterin esters and transferable to adult animals. PubMed searches of Frederic M. Hanes's 1911-1914 Johns Hopkins publications (PMIDs 19867415, 19867416, 19867430, 19867459, 19867488, 19867748) found studies on testis lipids and tissue culture but NO chloroform study; conversely, Johns Hopkins pathologist G. H. Whipple (1912, J Exp Med 15:259-269, PMID 19867521) published the landmark paper 'Insusceptibility of Pups to Chloroform Poisoning During the First Three Weeks of Life' attributing puppy resistance to hepatic hematopoietic blood islands (and later Miller & Whipple 1942, PMID 19871248, linked chloroform protection to hepatic sulfur/methionine and glycogen, not cholesterin esters). No primary Hanes chloroform paper could be retrieved.

## Dependent Claims
- [[CLM-0806 - cholesterol and protective steroids exert direct antitoxic]] (`explicitly_cited`, fidelity: `unretrievable`, in [[oils-in-context]]) — No primary publication by Hanes on puppy chloroform immunity via cholesterin esters could be retrieved in PubMed or web archives (the contemporaneous Johns Hopkins puppy-chloroform study was Whipple 1912, PMID 19867521, which proposed hepatic blood islands rather than cholesterin esters).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `(Whipple[au] AND chloroform AND pups) OR (Hanes[au] AND chloroform)` → Found Whipple 1912 (PMID 19867521) and Miller & Whipple 1942 (PMID 19871248) on pup chloroform insusceptibility, but zero primary chloroform papers by F. M. Hanes.
- `pubmed_search.py`: `Hanes FM[au] OR (Hanes[au] AND Rosenbloom[au]) OR (Whipple[au] AND "Insusceptibility of Pups")` → Retrieved F. M. Hanes's 1911-1914 J Exp Med papers (testis lipids, tissue culture, pneumococcus) and Whipple 1912; none report cholesterin-ester protection against chloroform.
- `search_web`: `"Hanes" "chloroform" "cholesterin esters" "puppies" "MacCallum"` → Only raypeat.com/secondary mirrors repeat the MacCallum quote; no primary bibliographic record for a Hanes chloroform-cholesterin ester paper was located.
