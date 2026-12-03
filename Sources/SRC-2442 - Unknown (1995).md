---
type: source
source_id: SRC-2442
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1006/nlme.1995.1046
pmid: 7582815
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7582815/"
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

# SRC-2442: Unknown (1995). C. A. Frye and J. D. Sturgis, "Neurosteroids affect spatial reference, working, and long-term memory of female rats," Neurobiol. Learn. Memo.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7582815` | DOI `10.1006/nlme.1995.1046` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7582815/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Frye CA & Sturgis JD (1995, Neurobiol Learn Mem 64(1):83-96) investigated why 'Female rats take longer to acquire a spatial task during behavioral estrus, when GABA-active progesterone and metabolites are elevated.' Testing six neuroactive steroids in ovariectomized rats (s.c. and icv), icv implants of THP (allopregnanolone, the primary GABA-active progesterone metabolite) IMPAIRED spatial and working memory (longer latencies/distances in Morris water maze and lower percent correct in Y-maze), whereas DHEAS improved spatial/working memory; estrogen was not tested. (Raw ref #18 also concatenates Warner & Gustafsson 1995, Front Neuroendocrinol 16(3):224-236, PMID 7556851, reviewing brain P450 neurosteroid synthesis.)

## Dependent Claims
- [[CLM-0645 - progesterone reinforces gaba glycine while estrogen genist]] (`bibliography_inferred`, fidelity: `pending`, in [[alzheimers2]])
- [[CLM-0816 - estrogen exposure and progesterone loss increase alzheimer]] (`bibliography_inferred`, fidelity: `contradicts/both`, in [[alzheimers2]]) — Directly contradicts CLM-0816 on both phenomenon and mechanism: Peat truncates the first sentence right before 'when GABA-active progesterone and metabolites are elevated' to cite Frye & Sturgis as evidence that 'Memory is impaired by an excess of estrogen' while progesterone is protective. In fact, Frye & Sturgis never tested estrogen, explicitly attributed behavioral-estrus spatial impairment to elevated GABA-active progesterone and its metabolites, and demonstrated that central implants of the progesterone metabolite allopregnanolone (THP) directly impaired spatial and working memory.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #18): C. A. Frye and J. D. Sturgis, "Neurosteroids affect spatial reference, working, and long-term memory of female rats," Neurobiol. Learn. Memory 64(1), 83-96, 1995. [Female rats take longer to acquire a spatial task during behavioral estrus.] M. Warner and J. A. Gustafsson, "Cytochrome P450 in the brain: Neuroendocrine functions," Front Neuroendocrinol 16(3), 224-236, 1995. [Discusses the GABA(A) receptor active steroids, and the accumulation of pregnenolone in the brain.]

## Retrieval Search Log
- `pubmed_search.py`: `Frye[Author] AND Sturgis[Author] AND "Neurosteroids affect spatial"` → Resolved to PMID 7582815 (DOI 10.1006/nlme.1995.1046) with complete abstract.
- `pubmed_search.py`: `Warner[Author] AND Gustafsson[Author] AND "Cytochrome P450 in the brain" AND 1995[dp]` → Retrieved concatenated Warner & Gustafsson (1995, PMID 7556851) abstract.
