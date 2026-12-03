---
type: source
source_id: SRC-0089
first_author: Shansky
year: 2010
journal_or_venue: "Cerebral cortex (New York, N.Y. : 1991)"
source_type: journal_article
doi: 10.1093/cercor/bhq003
pmid: 20139149
pmcid: PMC2951843
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/20139149/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0089: Shansky (2010). Estrogen promotes stress sensitivity in a prefrontal cortex-amygdala pathway. Cerebral cortex (New York, N.Y. : 1991).

## Bibliographic Metadata
- **Authors:** Shansky RM, Hamo C, Hof PR, Lou W, McEwen BS, Morrison JH
- **Year:** `2010` | **Venue:** Cerebral cortex (New York, N.Y. : 1991)
- **Identifiers:** PMID `20139149` | DOI `10.1093/cercor/bhq003` | PMCID `PMC2951843`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/20139149/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Shansky RM, Hamo C, Hof PR, Lou W, McEwen BS, Morrison JH (2010, Cereb Cortex 20(11):2560-7). Retrograde-tracing morphometric study in ovariectomized (OVX) female rats treated with estradiol or vehicle and subjected to 10 days of 2-h immobilization stress or rest. Estradiol interacted with stress to increase apical dendritic length at intermediate branches and spine density specifically in basolateral amygdala (BLA)-projecting layer III medial prefrontal cortex neurons (which were resilient in male rats), and also increased spine density in unstressed animals. Serotonin, serotonin uptake, ACTH, and glucocorticoids were not measured.

## Dependent Claims
- [[CLM-0012 - serotonin stimulates acth cortisol secretion]] (`explicitly_cited`, fidelity: `extrapolates`, in [[serotonin-disease-aging-inflammation]]) — Inline citation in serotonin-disease-aging-inflammation for female stress susceptibility linked to reduced serotonin uptake increasing glucocorticoids and ACTH. Shansky et al. (2010) support only that estradiol sensitizes a specific female mPFC-to-BLA dendritic pathway to immobilization stress; the study contains zero measurements of serotonin uptake, ACTH, cortisol/corticosterone, or aldosterone.
- [[CLM-0202 - reduced serotonin uptake sert polymorphism stress depression]] (`explicitly_cited`, fidelity: `misrepresents`, in [[serotonin-disease-aging-inflammation]]) — Peat cites Shansky et al. (2010) inline alongside Figueiredo et al. (2007) to claim that females 'have reduced uptake of serotonin (prolonging its effects), which increases glucocorticoids and ACTH.' While Shansky et al. show estrogen increases stress-induced dendritic remodeling in female rat mPFC-to-BLA projection neurons, the study never measured serotonin, serotonin reuptake, glucocorticoids, or ACTH.

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #63): Cerebral Cortex 2010 Nov;20(11):2560-7. Estrogen promotes stress sensitivity in a prefrontal cortex-amygdala pathway,Shansky RM, Hamo C, Hof PR, Lou W, McEwen BS, Morrison JH.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 20139149` → Retrieved verified PubMed metadata, DOI, PMCID, and full abstract for Shansky et al. 2010.
- `pubmed_search.py`: `--pmids 20139149` → Retrieved verified PubMed metadata, DOI 10.1093/cercor/bhq003, PMCID PMC2951843, and full abstract.
- `ncbi_pmc_efetch`: `db=pmc&id=PMC2951843` → Returned metadata-only XML (7,871 bytes, publisher restricts XML body); zero mention of serotonin, uptake, ACTH, or glucocorticoids in abstract/metadata.
