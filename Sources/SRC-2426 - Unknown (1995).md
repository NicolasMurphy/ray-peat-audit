---
type: source
source_id: SRC-2426
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0891-5849(94)00106-t
pmid: 7744296
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7744296/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2426: Unknown (1995). J. H. Choi and B. P. Yu, "Brain synaptosomal aging: Free radicals and membrane fluidity," Free Radical Biol. Med. 18(2), 133-139, 1995 (".

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7744296` | DOI `10.1016/0891-5849(94)00106-t` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7744296/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Choi & Yu (1995, Free Radic Biol Med 18(2):133-139, PMID 7744296). Examined frontal-cortex synaptosomal membranes of 6- and 24-month-old Fischer 344 rats on ad libitum vs 40% dietary restriction (DR). Aging increased ROS and significantly DECREASED membrane fluidity in ad lib rats, whereas DR suppressed ROS and prevented fluidity loss despite equal cholesterol/phospholipid increases in both groups; authors concluded lipid peroxidation drives age-related loss of membrane fluidity.

## Dependent Claims
- [[CLM-0805 - pufa membrane fluidity reflects chaotropic protein damage]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[alzheimers2]]) — Although Peat quotes Choi & Yu's remark on peroxidation altering fluidity in alzheimers2, the study directly CONTRADICTS CLM-0805's core phenomenon and mechanism: Choi & Yu found lipid peroxidation DECREASED (did not chaotropically increase) synaptosomal membrane fluidity during aging, and treated preserving higher membrane fluidity (via dietary restriction) as beneficial rather than structural chaos.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #50): J. H. Choi and B. P. Yu, "Brain synaptosomal aging: Free radicals and membrane fluidity," Free Radical Biol. Med. 18(2), 133-139, 1995 ("...fluidity loss may be influenced by factors other than cholesterol. We suggest that lipid peroxidation may be a major factor in the change in fluidity during the aging process.")

## Retrieval Search Log
- `pubmed_search.py`: `Choi[au] AND Yu[au] AND 133[pg] AND 1995[dp]` → Resolved PMID 7744296 and retrieved PubMed abstract for Choi & Yu (1995).
