---
type: source
source_id: SRC-0556
first_author: Holley
year: 1974
journal_or_venue: Proceedings of the National Academy of Sciences of the United States of America
source_type: journal_article
doi: 10.1073/pnas.71.10.3976
pmid: 4530277
pmcid: PMC434309
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4530277/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0556: Holley (1974). Control of growth of a tumor cell by linoleic acid. Proceedings of the National Academy of Sciences of the United States of America.

## Bibliographic Metadata
- **Authors:** Holley RW, Baldwin JH, Kiernan JA
- **Year:** `1974` | **Venue:** Proceedings of the National Academy of Sciences of the United States of America
- **Identifiers:** PMID `4530277` | DOI `10.1073/pnas.71.10.3976` | PMCID `PMC434309`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4530277/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Holley RW, Baldwin JH, Kiernan JA (1974, Proc Natl Acad Sci U S A 71(10):3976-8; PMID 4530277, PMCID PMC434309). Demonstrated that mouse myeloma XS 63.5 cells cultured in low-serum-lipid medium arrest in G1/G0 quiescence, and adding linoleic acid (or other unsaturated fatty acids) reinitiates DNA synthesis and proliferation.

## Dependent Claims
- [[CLM-0471 - lactic acid excitatory inflammatory angiogenic cancer]] (`explicitly_cited`, fidelity: `tangential`, in [[cancer-disorder-energy]]) — Holley et al. (1974) examines linoleic acid rescuing growth of lipid-starved mouse myeloma cells in vitro and never addresses lactic acid signaling; it became linked to CLM-0471 only because Peat concatenated Jensen et al. (1990, lactic acidosis increasing TNF in vitro) inside the same reference block (cancer-disorder-energy ref 19).
- [[CLM-0472 - cancer fat glutamine metabolism sugar starvation fails]] (`explicitly_cited`, fidelity: `extrapolates`, in [[cancer-disorder-energy]]) — Directly shows linoleic acid stimulates proliferation of lipid-deprived mouse myeloma cells in vitro (and lipid deprivation induces quiescence), but Peat extrapolates a single cultured myeloma line to dietary essential-fatty-acid deprivation retarding human tumors in vivo.
- [[CLM-0473 - radiation surgery chemo imaging trigger pro tumor cascades]] (`explicitly_cited`, fidelity: `extrapolates`, in [[cancer-disorder-energy]]) — Peat explicitly cites the concatenated Huang et al. (2011, PMID 21725296) paper inside ref #19, which genuinely supports that apoptotic dying tumor cells during radiotherapy emit caspase-3-dependent PGE2 growth signals driving tumor repopulation. However, Peat extrapolates this radiotherapy apoptosis/PGE2 mechanism to single dental X-rays, MRI contrast, serotonin/NO/local estrogen-cortisol cascades, and blanket rejection of cytotoxic therapy (while the canonical-parsed Holley 1974 entry is an unrelated myeloma linoleic-acid cell-culture study).

## Raw Citations in Peat's Articles
- [[cancer-disorder-energy]] (ref #19): Proc Natl Acad Sci U S A. 1974 Oct;71(10):3976-8. Control of growth of a tumor cell by linoleic acid. Holley RW, Baldwin JH, Kiernan JA. "The growth of mouse myeloma XS 63.5 cells in cell culture is dependent on serum. Among the several growth factors present in serum, the lipid fraction is highly active. The growth factor(s) provided by the serum lipid fraction can be replaced by unsaturated fatty acids." Nat Med. 2011 Jul 3;17(7):860-6. Caspase 3-medxiated stimulation of tumor cell repopulation during cancer radiotherapy. Huang Q, Li F, Liu X, Li W, Shi W, Liu FF, O'Sullivan B, He Z, Peng Y, Tan AC, Zhou L, Shen J, Han G, Wang XJ, Thorburn J, Thorburn A, Jimeno A, Raben D, Bedford JS, Li CY. "In cancer treatment, apoptosis is a well-recognized cell death mechanism through which cytotoxic agents kill tumor cells. Here we report that dying tumor cells use the apoptotic process to generate potent growth-stimulating signals to stimulate the repopulation of tumors undergoing radiotherapy." J Surg Res. 1990 Oct;49(4):350-3. Lactic acidosis increases tumor necrosis factor secretion and transcription in vitro. Jensen JC, Buresh C, Norton JA.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4530277` → Retrieved complete PubMed abstract for Holley et al. (1974).
- `pubmed_search.py`: `Huang[Author] AND "Caspase 3" AND repopulation AND 2011[dp]` → Retrieved complete PubMed abstract for concatenated Huang et al. (2011, Nat Med, PMID 21725296).
- `pubmed_search.py`: `--pmids 4530277` → Retrieved complete PubMed abstract, DOI 10.1073/pnas.71.10.3976, and PMCID PMC434309.
- `pubmed_search.py`: `--pmids 4530277` → Retrieved verified PubMed metadata, DOI, PMCID, and abstract confirming linoleic acid reinitiates growth of lipid-starved XS 63.5 mouse myeloma cells in vitro.
