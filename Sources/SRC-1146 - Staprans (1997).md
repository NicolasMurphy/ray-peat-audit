---
type: source
source_id: SRC-1146
first_author: Staprans
year: 1997
journal_or_venue: null
source_type: journal_article
doi: 10.1161/01.atv.20.3.708
pmid: 10712395
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/10712395/"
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

# SRC-1146: Staprans (1997). Atherosclerosis, November 1997, vol. 135, no. 1, pp. 1-7(7) Oxidized Cholesterol in the Diet Accelerates the Development of Atherosclerosis.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1997` | **Venue:** Unknown
- **Identifiers:** PMID `10712395` | DOI `10.1161/01.atv.20.3.708` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/10712395/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Staprans I, Pan XM, Rapp JH, Grunfeld C & Feingold KR (2000, Arterioscler Thromb Vasc Biol 20(3):708-14; mis-cited by Peat as 'Atherosclerosis, Nov 1997, vol. 135(1):1-7', which is actually Finking & Hanke 1997, PMID 9395267) fed LDLR-/- and ApoE-/- mice cholesterol-containing diets with or without 5% oxidized cholesterol: control mice fed UNOXIDIZED cholesterol still developed 15.93% (LDLR-/-) and 15.01% (ApoE-/-) aortic fatty streak lesion area, while adding 5% oxidized cholesterol accelerated lesions by 32-38% (to 21.00% and 20.70%).

## Dependent Claims
- [[CLM-0632 - oxidized cholesterol and fish oil oxidized ldl cause ather]] (`explicitly_cited`, fidelity: `contradicts/phenomenon`, in [[fishoil]]) — Peat cites this study (with a garbled 1997 Atherosclerosis citation actually belonging to Finking & Hanke's Anitschkow review) to argue 'it is oxidized cholesterol that damages the arteries' rather than unoxidized cholesterol. Yet Staprans et al.'s own unoxidized-cholesterol control mice developed extensive aortic lesions (15.0-15.9% area), with oxidized cholesterol adding a 32-38% acceleration rather than exonerating unoxidized cholesterol.

## Raw Citations in Peat's Articles
- [[fishoil]] (ref #48): Atherosclerosis, November 1997, vol. 135, no. 1, pp. 1-7(7) Oxidized Cholesterol in the Diet Accelerates the Development of Atherosclerosis in LDL Receptor and Apolipoprotein EDeficient Mice. Staprans, I; Pan, X-M; Rapp, JH; Grunfeld, C; Feingold, KR.

## Retrieval Search Log
- `pubmed_search.py`: `Staprans[Author] AND 2000[dp] AND "LDL receptor"` → Resolved Staprans et al. mouse paper to PMID 10712395 (ATVB 2000;20:708-14) and retrieved complete abstract.
- `pubmed_search.py`: `"Atherosclerosis"[Journal] AND 1997[dp] AND 135[vi] AND 1[pg]` → Confirmed Atherosclerosis 1997;135(1):1-7 is actually Finking & Hanke (PMID 9395267) on Anitschkow's cholesterol-fed rabbit model.
