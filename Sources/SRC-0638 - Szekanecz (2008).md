---
type: source
source_id: SRC-0638
first_author: Szekanecz
year: 2008
journal_or_venue: "Arthritis research & therapy"
source_type: journal_article
doi: 10.1186/ar2515
pmid: 18947376
pmcid: PMC2592799
canonical_url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2592799/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: full_text
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0638: Szekanecz (2008). Vascular involvement in rheumatic diseases: 'vascular rheumatology'. Arthritis research & therapy.

## Bibliographic Metadata
- **Authors:** Szekanecz Z, Koch AE
- **Year:** `2008` | **Venue:** Arthritis research & therapy
- **Identifiers:** PMID `18947376` | DOI `10.1186/ar2515` | PMCID `PMC2592799`
- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC2592799/
- **Retrieval Status:** `full_text` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
[CONCATENATED REF NOTE: sugar-issues ref_index 21 merges Szekanecz Z & Koch AE (2008, Arthritis Res Ther 10(5):224, PMID 18947376, PMCID PMC2592799, DB head record—full text verified in prior wave: reviews endothelial activation, vascular permeability, and accelerated atherosclerosis in rheumatic diseases with zero mention of fructose) with Peat's inline-cited review for CLM-0502, Tappy L & Jéquier E (1993, Am J Clin Nutr 58(5 Suppl):766S-770S, PMID 8213608, DOI 10.1093/ajcn/58.5.766S).] Tappy & Jéquier (1993, PMID 8213608) reviewed human carbohydrate thermogenesis, concluding that acute fructose ingestion induces greater obligatory thermogenesis than glucose due to higher hepatic ATP hydrolysis cost (3.5-4.5 mol ATP/mol fructose vs 2.5 mol ATP/mol glucose stored as glycogen), and that obese and T2DM subjects with blunted glucose-induced thermogenesis retain normal acute thermogenesis after fructose because initial hepatic fructose metabolism is insulin-independent.

## Dependent Claims
- [[CLM-0498 - fructose reduces capillary leakage vascular integrity]] (`explicitly_cited`, fidelity: `supports`, in [[sugar-issues]]) — Supports Peat's adduced background statement that inflammatory diseases involve increased vascular permeability/leakage; contains zero evidence on dietary fructose or fructose-mediated capillary integrity.
- [[CLM-0502 - fructose sucrose raise thermogenesis less fattening]] (`explicitly_cited`, fidelity: `extrapolates`, in [[sugar-issues]]) — DB head record Szekanecz & Koch (2008, PMID 18947376) is an unrelated rheumatic vasculature review merged via bibliography concatenation. Peat's actual inline-cited review in ref_index 21—Tappy & Jéquier (1993, PMID 8213608)—directly supports greater acute postprandial thermogenesis from fructose vs glucose and preserved acute fructose thermogenesis in obese/T2DM humans, but attributes this to higher obligatory hepatic ATP hydrolysis cost of glycogen storage (3.5-4.5 vs 2.5 mol ATP/mol) and provides zero support for chronic caloric-surplus weight-gain immunity or clinical fructose therapy in shock/infection.

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #21): Arthritis Res Ther 2008; 10(5);224. Vascular involvement in rheumatic diseases: 'vascular rheumatology.' Szekanecz Z, Koch AE.Am J Clin Nutr 1993 Nov;58(5 Suppl):766S-770S. Fructose and dietary thermogenesis. Tappy L, Jequier E.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 18947376` → Retrieved PubMed metadata, abstract, and PMCID PMC2592799.
- `NCBI PMC efetch`: `db=pmc&id=PMC2592799` → Retrieved full text XML (39,027 body chars); verified vascular permeability review in rheumatic inflammation with zero mention of fructose.
- `pubmed_search.py`: `--pmids 18947376` → Verified DB head record Szekanecz & Koch (2008, PMID 18947376, PMCID PMC2592799).
- `pubmed_search.py`: `Tappy[au] AND Jequier[au] AND 1993[dp] AND 766S[pg]` → Resolved Peat's inline-cited paper in concatenated ref_index 21: Tappy & Jéquier (1993, PMID 8213608) and retrieved full abstract.
