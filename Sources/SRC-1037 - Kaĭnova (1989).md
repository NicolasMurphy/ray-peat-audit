---
type: source
source_id: SRC-1037
first_author: Kaĭnova
year: 1989
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 2334794
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2334794/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1037: Kaĭnova (1989). G. M. Kainova, et al., "Activation of endogenous lipid peroxidation in the brain during oxidation stress induced by iron and its prevention.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1989` | **Venue:** Unknown
- **Identifiers:** PMID `2334794` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2334794/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Kaĭnova GM, Markovska D, Staneva D, Kagan VE (1990 [Peat wrote 1989], Biull Eksp Biol Med 109(1):43-45, PMID 2334794, '[Activation of endogenous lipid peroxidation in the brain in oxidation stress caused by administration of iron and its prevention by vitamin E]'). In rats, a single intramuscular injection of iron complex (Ferum Hausman, 50 mg/kg) did not induce brain lipid peroxidation, whereas 4-day IM administration significantly elevated primary (lipid peroxides) and final (fluorescent) lipid peroxidation products in brain tissue; pretreatment with alpha-tocopherol abolished this iron-induced lipid peroxidation, while nifedipine had no effect.

## Dependent Claims
- [[CLM-0592 - stored iron generates radiation like free radicals convert]] (`explicitly_cited`, fidelity: `supports`, in [[iron-dangers]]) — Directly supports repeated high-dose iron inducing brain lipid peroxidation and fluorescent age-pigment-like products in rats and prevention by vitamin E (while not testing ionizing-radiation equivalence or scleroderma, and noting a single dose had no effect).
- [[CLM-0594 - excess iron and aluminum involved in neurodegenerative bra]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[iron-dangers]]) — Supports Peat's oxidative-peroxidation mechanism in an acute high-dose parenteral iron rat model (4 x 50 mg/kg i.m.), but does not establish causal involvement of iron or aluminum in human Parkinson's, ALS, Huntington's, or Alzheimer's disease.
- [[CLM-0602 - vitamin e and low pufa protect against iron toxicity]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[iron-dangers]]) — Supports the narrow preclinical finding that alpha-tocopherol pretreatment prevents rat brain lipid peroxidation induced by 4-day high-dose intramuscular iron injections (50 mg/kg/day), but extrapolates far beyond the paper to claim oral/gastric destruction of vitamin E by dietary iron, a human ~100 mg/day dosing protocol separated from iron-rich meals, age-escalating vitamin E requirements, and dietary PUFA restriction.

## Raw Citations in Peat's Articles
- [[iron-dangers]] (ref #12): G. M. Kainova, et al., "Activation of endogenous lipid peroxidation in the brain during oxidation stress induced by iron and its prevention by vitamin E," Bull. Exp. Biol. & Med. 109(1), 43-45, 1989.

## Retrieval Search Log
- `pubmed_search.py`: `Kainova[Author] AND (1989[PDAT] OR 1990[PDAT]) AND iron AND "vitamin E"` → Retrieved complete English PubMed abstract for Kainova et al. (1990), PMID 2334794.
- `pubmed_search.py`: `--pmids 2334794` → Retrieved verified PubMed abstract and PMID 2334794 for Kaĭnova et al. (1990).
- `pubmed_search.py`: `--pmids 2334794` → Retrieved full English PubMed abstract for Kaĭnova et al. (1990, Biull Eksp Biol Med 109(1):43-45, PMID 2334794).
