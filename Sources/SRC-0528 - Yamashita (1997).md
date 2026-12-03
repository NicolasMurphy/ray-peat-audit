---
type: source
source_id: SRC-0528
first_author: Yamashita
year: 1997
journal_or_venue: Biochemical pharmacology
source_type: journal_article
doi: 10.1016/s0006-2952(96)00793-9
pmid: 9105408
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9105408/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0528: Yamashita (1997). Inhibition of UDP-glucuronosyltransferase activity by fatty acyl-CoA. Kinetic studies and structure-activity relationship. Biochemical pharmacology.

## Bibliographic Metadata
- **Authors:** Yamashita A, Nagatsuka T, Watanabe M, Kondo H, Sugiura T, Waku K
- **Year:** `1997` | **Venue:** Biochemical pharmacology
- **Identifiers:** PMID `9105408` | DOI `10.1016/s0006-2952(96)00793-9` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9105408/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Yamashita et al. (1997, Biochem Pharmacol 53(4):561-570, PMID 9105408). Demonstrated that fatty acyl-CoAs concentration-dependently inhibit rat liver microsomal and purified UGT isoforms across multiple substrates by binding specifically via the intact acyl-CoA moiety (acyl-3-dephosphoCoA had no effect) and inducing conformational changes. Does not demonstrate inhibition by free arachidonic acid or selective PUFA inhibition vs monounsaturated/saturated acyl-CoAs.

## Dependent Claims
- [[CLM-0463 - oleic acid activates glucuronidation pufa inhibit ugt]] (`explicitly_cited`, fidelity: `misrepresents`, in [[fats-functions-malfunctions]]) — Peat cites Yamashita et al. (1997) as showing UGT is inhibited specifically by 'the PUFA, arachidonic acid' in contrast to oleic acid, whereas the study investigated general fatty acyl-CoA binding/conformational inhibition requiring the intact CoA moiety (acyl-3-dephosphoCoA failed to inhibit), not free arachidonic acid selectively.

## Raw Citations in Peat's Articles
- [[fats-functions-malfunctions]] (ref #96): Biochem Pharmacol. 1997 Feb 21;53(4):561-70. Inhibition of UDP-glucuronosyltransferase activity by fatty acyl-CoA. Kinetic studies and structure-activity relationship. Yamashita A, Nagatsuka T, Watanabe M, Kondo H, Sugiura T, Waku K.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 9105408` → Retrieved PubMed abstract for Yamashita et al. (1997).
- `pubmed_search.py`: `Yamashita[au] AND "acyl-CoA" AND glucuronosyltransferase` → Retrieved Yamashita et al. (1995 PMID 7492328 and 1997 PMID 9105408) confirming mechanism is intact fatty acyl-CoA binding/conformational change.
