---
type: source
source_id: SRC-1344
first_author: Kuwabara
year: 2008
journal_or_venue: null
source_type: journal_article
doi: 10.1007/s00198-008-0764-2
pmid: 18825300
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/18825300/"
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

# SRC-1344: Kuwabara (2008). Osteoporos Int. 2008 Sep 30. High prevalence of vitamin K and D deficiency and decreased BMD in inflammatory bowel disease. Kuwabara A, Tana.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `2008` | **Venue:** Unknown
- **Identifiers:** PMID `18825300` | DOI `10.1007/s00198-008-0764-2` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/18825300/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Kuwabara A et al. (2009 [Epub Sep 2008], Osteoporos Int 20(6):935-42; PMID 18825300). Cross-sectional study of 70 patients with inflammatory bowel disease (IBD). Crohn's disease patients had significantly lower plasma vitamin K and 25(OH)D, higher serum PTH, PIVKA-II, and undercarboxylated osteocalcin, and lower BMD despite adequate dietary intake. Concluded that intestinal malabsorption of fat-soluble vitamins K and D in IBD causes hypovitaminosis K/D, secondary PTH elevation, and decreased BMD. Does not attribute IBD inflammation, lipolysis, or diabetes to PTH.

## Dependent Claims
- [[CLM-0541 - pth excess drives calcium influx hormonal inflammatory cas]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[glucose-sucrose-diabetes]]) — Peat explicitly cites Kuwabara (2008) in glucose-sucrose-diabetes as acknowledging 'the contribution of PTH to inflammation and degeneration... the mechanism undoubtedly involves the fact that it is lipolytic.' Kuwabara et al. directly invert that causal arrow: intestinal malabsorption in pre-existing IBD caused vitamin K and D deficiency, secondary PTH elevation, and low BMD, with zero mention of PTH causing inflammation, lipolysis, or diabetes.

## Raw Citations in Peat's Articles
- [[glucose-sucrose-diabetes]] (ref #20): Osteoporos Int. 2008 Sep 30. High prevalence of vitamin K and D deficiency and decreased BMD in inflammatory bowel disease. Kuwabara A, Tanaka K, Tsugawa N, Nakase H, Tsuji H, Shide K, Kamao M, Chiba T, Inagaki N, Okano T, Kido S.

## Retrieval Search Log
- `pubmed_search.py`: `Kuwabara[au] AND "inflammatory bowel disease" AND "vitamin K" AND Osteoporos Int[ta]` → Retrieved full PubMed abstract, PMID 18825300, DOI 10.1007/s00198-008-0764-2.
