---
type: source
source_id: SRC-1216
first_author: Unknown
year: 1999
journal_or_venue: null
source_type: journal_article
doi: 10.1093/carcin/20.11.2075
pmid: 10545408
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/10545408/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1216: Unknown (1999). Carcinogenesis, Vol. 20, No. 11, 2075-2081, November 1999. Dietary glycine prevents the development of liver tumors caused by the peroxisome.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1999` | **Venue:** Unknown
- **Identifiers:** PMID `10545408` | DOI `10.1093/carcin/20.11.2075` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/10545408/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Garbled concatenated reference in Peat's 'gelatin' essay merging two unrelated papers onto one line: (1) Rose ML, Cattley RC, Dunn C, Wong V, Li X, Thurman RG (1999, Carcinogenesis 20(11):2075-2081; PMID 10545408; DOI 10.1093/carcin/20.11.2075), showing 5% dietary glycine inhibited WY-14,643-induced hepatic tumor progression by 23-80% in male F344 rats at 51 weeks; and (2) Simpson RK Jr, Gondo M, Robertson CS, Goodman JC (1995, Neurochem Res 20(10):1203-1210; PMID 8746806; DOI 10.1007/BF00995384), showing 4-hour cisterna magna intrathecal infusion of 100 uM glycine (as well as D-serine and MK-801) depressed posterior tibial H-reflexes in rabbits with acute ischemic spinal cord injury, whereas strychnine heightened H-waves.

## Dependent Claims
- [[CLM-0642 - collagen breakdown factors and glycine inhibit tumor invas]] (`bibliography_inferred`, fidelity: `supports`, in [[gelatin]]) — The primary paper in this duplicated/garbled entry (Rose et al., 1999, PMID 10545408) directly supports dietary glycine inhibiting WY-14,643 rat liver tumor progression; the accidentally appended Simpson et al. (1995, PMID 8746806) spinal-spasticity reference is unrelated to oncology.
- [[CLM-0651 - glycine gelatin neuroinhibitory sleep stroke epilepsy spas]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[gelatin]]) — Rose et al. (1999) concerns rat liver tumors (unrelated to neurology), while the concatenated Simpson et al. (1995) study tested direct intrathecal cisterna magna CSF infusion of 100 uM glycine in rabbits with acute ischemic spinal cord injury; Peat extrapolates direct intrathecal rabbit electrophysiology to oral dietary glycine/gelatin alleviating clinical human multiple sclerosis and spinal cord injury spasticity.

## Raw Citations in Peat's Articles
- [[gelatin]] (ref #11): Carcinogenesis, Vol. 20, No. 11, 2075-2081, November 1999. Dietary glycine prevents the development of liver tumors caused by the peroxisome proliferator WY-14,643. M.L.Rose, R.C.Cattley1, C.Dunn, V.Wong, Xiang Li and R.G.Thurman. Simpson RK Jr, Gondo M, Robertson CS, Goodman JC. The influence of glycine and related compounds on spinal cord injury-related spasticity.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 10545408` → Confirmed first paper in concatenated citation is Rose et al. (1999, Carcinogenesis 20:2075-2081, PMID 10545408).
- `pubmed_search.py`: `Simpson[au] AND glycine AND spasticity` → Identified the concatenated second citation as Simpson et al. (1995, Neurochem Res, PMID 8746806) on glycine and spinal cord injury spasticity, unrelated to cancer.
- `pubmed_search.py`: `--pmids 10545408,8746806` → Retrieved verified PubMed abstracts for both concatenated papers: Rose et al. 1999 (PMID 10545408) and Simpson et al. 1995 (PMID 8746806).
