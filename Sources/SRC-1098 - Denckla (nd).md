---
type: source
source_id: SRC-1098
first_author: Denckla
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1172/JCI107592
pmid: 11344572
pmcid: PMC301501
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/11344572/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1098: W. D. Denckla

## Bibliographic Metadata
- **Authors:** W
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `11344572` | DOI `10.1172/JCI107592` | PMCID `PMC301501`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/11344572/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
W. D. Denckla's peer-reviewed rat studies (Denckla 1974, J Clin Invest 53(2):572-581, PMID 11344572; Denckla 1977, Mech Ageing Dev, PMID 321890; Parker et al. 1978, Mech Ageing Dev, PMID 216857; Bolla & Denckla 1979, Biochem J 184:669-674, PMID 540057; Miller, Bolla & Denckla 1980, Biochem J 188:55-60, PMID 6157389) reported that hypophysectomy plus minimal hormone replacement restored peripheral thyroxine responsiveness (minimal O2 consumption), beta-adrenergic aortic relaxation, immune responses, and hepatic nuclear RNA synthesis in aging rats, and that bovine pituitary extracts reduced T4 responsiveness in immature rats. Crucially, Denckla never isolated his hypothesized thyroid-blocking factor ('DECO'), did not publish lifespan curves proving extension, and in Bolla & Denckla (1979, PMID 540057) explicitly reported that thyroid hormones and somatotropin (growth hormone) had an ADDITIVE positive effect on hepatic nuclear RNA synthesis in hypophysectomized rats.

## Dependent Claims
- [[CLM-0370 - hypophysectomy antiestrogenic slows aging degenerative diseases]] (`explicitly_cited`, fidelity: `extrapolates`, in [[osteoporosis-aging]]) — Supports that hypophysectomy plus T4 restored selected physiological biomarkers (T4 responsiveness, xenograft rejection, RNA synthesis) in adult rats, but Denckla hypothesized a pituitary thyroid-blocking factor (DECO) rather than an antiestrogenic mechanism, never isolated the putative hormone, and did not publish controlled lifespan-extension survival trials.
- [[CLM-0370 - hypophysectomy antiestrogenic slows aging degenerative diseases]] (`explicitly_cited`, fidelity: `extrapolates`, in [[growth-hormone]]) — Supports that hypophysectomy plus T4 restored selected physiological biomarkers (T4 responsiveness, xenograft rejection, RNA synthesis) in adult rats, but Denckla hypothesized a pituitary thyroid-blocking factor (DECO) rather than an antiestrogenic mechanism, never isolated the putative hormone, and did not publish controlled lifespan-extension survival trials.
- [[CLM-0941 - growth hormone prolactin family acts as denckla death horm]] (`explicitly_cited`, fidelity: `extrapolates`, in [[growth-hormone]]) — Denckla (1974, PMID 11344572) supports Peat's summary that Denckla proposed a pituitary factor reducing peripheral thyroid responsiveness and minimal O2 consumption with age and failed to isolate it. However, Peat extrapolates Denckla's unisolated factor onto growth hormone as an antithyroid 'death hormone' driving elevated FFAs and vascular leakiness—whereas Denckla never identified GH as the blocker, and Bolla & Denckla (1979, PMID 540057) actually found GH and thyroid hormone had an additive stimulatory effect on hepatic nuclear RNA synthesis in hypophysectomized rats.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Denckla WD[Author]` → Retrieved Denckla's published corpus including PMID 11344572 (JCI 1974), PMID 1089184 (Life Sci 1975), PMID 540057 (Biochem J 1979).
- `pubmed_search.py`: `Bilder[Author] AND Denckla[Author]` → Retrieved Bilder & Denckla 1977 (PMID 846231) abstract on hypophysectomy + T4 restoring immune/clearance biomarkers.
- `pubmed_search.py`: `--pmids 11344572,1089184` → Retrieved full PubMed abstract for Denckla 1974 (JCI, PMID 11344572, PMC301501) and metadata for Denckla 1975 (Life Sci, PMID 1089184).
- `pubmed_search.py`: `Denckla WD[au]` → Retrieved full abstracts for Parker et al. 1978 (PMID 216857), Bolla & Denckla 1979 (PMID 540057), Scott et al. 1979 (PMID 386005), and Miller et al. 1980 (PMID 6157389); no paper reporting isolation in the 'prolactin fraction' is indexed in PubMed.
