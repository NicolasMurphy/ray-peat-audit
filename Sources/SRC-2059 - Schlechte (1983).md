---
type: source
source_id: SRC-2059
first_author: Schlechte
year: 1983
journal_or_venue: null
source_type: journal_article
doi: 10.1210/jcem-56-6-1120
pmid: 6404918
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/6404918/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2059: Schlechte (1983). J. A. Schlechte, et al., "Bone density in amenorrheic women with and without hyperprolactinemia," J. Clin. Endocrinol. & Metabolism 56, 1120.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1983` | **Venue:** Unknown
- **Identifiers:** PMID `6404918` | DOI `10.1210/jcem-56-6-1120` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/6404918/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Schlechte JA, Sherman B, Martin R (1983, J Clin Endocrinol Metab 56(6):1120-1123; PMID 6404918, DOI 10.1210/jcem-56-6-1120) found reduced radial bone mineral content in women with prolactin-secreting pituitary tumors (both cured and persistently hyperprolactinemic) compared with controls and normoprolactinemic amenorrheic women; all subjects had normal thyroid function. Note Peat's raw ref 7 also concatenates Body JJ et al. (1986, JCEM 62(4):700, PMID 3949951), which showed calcitonin deficiency in autoimmune primary hypothyroidism persisted equally in euthyroid T4-treated patients (while pituitary hypothyroidism had normal calcitonin), reflecting autoimmune C-cell destruction rather than thyroid-hormone lack.

## Dependent Claims
- [[CLM-0551 - progesterone protects against calcification osteoporosis a]] (`explicitly_cited`, fidelity: `tangential`, in [[osteoporosis]]) — Investigates prolactin-secreting pituitary tumors and radial bone density in amenorrheic women; does not measure progesterone, tissue CO2, glucocorticoids, soft-tissue calcification, or abnormal blood clotting.
- [[CLM-0606 - osteoporosis caused by estrogen exposure not deficiency]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])
- [[CLM-0608 - thyroid t3 copper cytochrome oxidase stimulate bone format]] (`bibliography_inferred`, fidelity: `tangential`, in [[osteoporosis]]) — Schlechte et al. (1983) studied radial bone density in euthyroid prolactinoma/amenorrheic women and did not investigate thyroid hormone, copper, or cytochrome c oxidase. Even the concatenated Body et al. (1986, PMID 3949951) found calcitonin deficiency persisted equally during euthyroid T4 replacement (and was absent in pituitary hypothyroidism), pointing to autoimmune C-cell loss rather than low T3.
- [[CLM-0617 - prolactin inhibits thyroid oxidative metabolism causes ost]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])

## Raw Citations in Peat's Articles
- [[osteoporosis]] (ref #7): J. A. Schlechte, et al., "Bone density in amenorrheic women with and without hyperprolactinemia," J. Clin. Endocrinol. & Metabolism 56, 1120, 1983. (Evidence for a direct effect of prolactin on bone.) P. S. Dannies, "Control of prolactin production by estrogen," chapter 9, p. 289, in Biochemical Actions of Hormones XII, Academic Press, 1985. J.-J. Body, et al., "Calcitonin deficiency in primary hypothyroidism," J. Clin. Endocrinology and Metabolism 62(4), 700, 1986. ("We conclude that the process that causes hypothyroidism in patients with autoimmune thyroid disease can also cause marked CT deficiency.") T. Nencioni and F. Polvani, "Rationale for the use of calcitonin in the prevention of post-menopausal osteoporosis," in Calcitonin, A. Pecile, editor, Elsevier Science Publ., 1985.

## Retrieval Search Log
- `pubmed_search.py`: `Schlechte[Author] AND 1983[dp] AND amenorrheic AND bone` → Resolved to PMID 6404918, DOI 10.1210/jcem-56-6-1120, and retrieved complete PubMed abstract.
- `pubmed_search.py`: `Schlechte[au] AND "Bone density in amenorrheic women" AND 1983[dp]` → Retrieved verified PubMed abstract and DOI 10.1210/jcem-56-6-1120 for Schlechte et al. 1983.
- `pubmed_search.py`: `Body[au] AND "Calcitonin deficiency in primary hypothyroidism" AND 1986[dp]` → Retrieved verified PubMed abstract (PMID 3949951) for the concatenated Body et al. 1986 reference.
