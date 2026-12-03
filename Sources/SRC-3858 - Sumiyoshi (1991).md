---
type: source
source_id: SRC-3858
first_author: Sumiyoshi
year: 1991
journal_or_venue: "Virchows Archiv. B, Cell pathology including molecular pathology"
source_type: journal_article
doi: 10.1007/BF02890422
pmid: 2038291
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2038291/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3858: Sumiyoshi (1991). Alpha-interferon in Kikuchi's disease. Virchows Archiv. B, Cell pathology including molecular pathology.

## Bibliographic Metadata
- **Authors:** Sumiyoshi Y, Kikuchi M, Takeshita M, Ohshima K, Masuda Y
- **Year:** `1991` | **Venue:** Virchows Archiv. B, Cell pathology including molecular pathology
- **Identifiers:** PMID `2038291` | DOI `10.1007/BF02890422` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2038291/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
[DB AUTO-MATCH CORRECTION: Input staging erroneously linked Peat's inline '(Kikuchi, et al., 1991)' to Sumiyoshi Y, Kikuchi M et al., 1991, Virchows Arch B 61(3):201-208, PMID 1685281, 'Alpha-interferon in Kikuchi's disease', an unrelated lymph-node pathology study. The actual 1991 paper matching Peat's text is Kikuchi J, Ouchi K, Matsuno S (1991, Nihon Geka Gakkai Zasshi 92(4):437-445; PMID 2038291), '[Effects of mitochondrial lipoperoxidation on liver regeneration after partial hepatectomy of the cirrhotic rat liver]'.] In normal and cirrhotic rats undergoing partial hepatectomy, massive cirrhotic resection caused high mitochondrial lipid peroxidation and progressive fall in ATP-synthetic activity; inhibiting lipoperoxidation with alpha-tocopherol significantly improved mitochondrial respiratory activity.

## Dependent Claims
- [[CLM-0531 - vitamin e progesterone shared mitochondrial coupling oxyge]] (`explicitly_cited`, fidelity: `extrapolates`, in [[vitamin-e]]) — Evaluated against the true Kikuchi et al. (1991, PMID 2038291) paper (correcting the DB auto-match to Kikuchi's disease): supports Peat's sub-claim that alpha-tocopherol improves impaired mitochondrial respiratory activity after cirrhotic rat partial hepatectomy, specifically via inhibiting mitochondrial lipid peroxidation. Contains no data on progesterone, progesterone-sparing, or a shared progesterone/vitamin E mitochondrial binding site.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 1685281` → Confirmed DB-assigned PMID 1685281 (Sumiyoshi 1991, Kikuchi's disease) was an automated name-collision error unrelated to vitamin E or mitochondria.
- `pubmed_search.py`: `Kikuchi[au] AND ("vitamin E" OR tocopherol) AND 1991[dp]` → Resolved actual cited paper Kikuchi J, Ouchi K, Matsuno S (1991, PMID 2038291) on alpha-tocopherol protecting hepatic mitochondrial respiration via lipoperoxidation inhibition; fetched full abstract.
