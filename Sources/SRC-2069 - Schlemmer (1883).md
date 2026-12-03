---
type: source
source_id: SRC-2069
first_author: Schlemmer
year: 1883
journal_or_venue: null
source_type: journal_article
doi: 10.1002/jbmr.5650091207
pmid: 7872053
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7872053/"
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

# SRC-2069: Schlemmer (1883). A. Schlemmer, et al., "Posture, age, menopause, and osteopenia do not influence the circadian variation in the urinary excretion of pyridini.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1883` | **Venue:** Unknown
- **Identifiers:** PMID `7872053` | DOI `10.1002/jbmr.5650091207` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7872053/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Schlemmer A et al. (1994, J Bone Miner Res 9(12):1883-8; PMID 7872053), showing circadian variation in urinary pyridinium crosslinks is independent of bed rest, age, menopause, or osteopenia. In osteoporosis ref #16, this citation was concatenated with Weiss NS et al. (1980, N Engl J Med 303(21):1195-8; PMID 7421945, DOI 10.1056/NEJM198011203032102), a case-control study of 327 hip/lower-forearm fracture women vs 567 random community controls (NOT hospitalized orthopedic patients) whose principal finding was a 50-60% fracture reduction (RR 0.3-0.6) with >=6 years of postmenopausal estrogen use.

## Dependent Claims
- [[CLM-0772 - insulin anabolic for bone explaining lower fracture risk i]] (`explicitly_cited`, fidelity: `misrepresents`, in [[osteoporosis]]) — Concatenated bibliography entry (osteoporosis #16: Schlemmer 1994 + Weiss 1980). Schlemmer et al. (1994) is unrelated to weight or insulin; meanwhile, Peat misstates the study design of his explicitly cited Weiss et al. (1980, NEJM, PMID 7421945)—describing controls as 'hospitalized orthopedic patients' when Weiss et al. used a random regional sample of 567 women—and omits Weiss et al.'s main conclusion that long-term postmenopausal estrogen lowered hip/forearm fracture risk by 50-60%, while using it to frame fracture protection around body weight and insulin.

## Raw Citations in Peat's Articles
- [[osteoporosis]] (ref #16): A. Schlemmer, et al., "Posture, age, menopause, and osteopenia do not influence the circadian variation in the urinary excretion of pyridinium crosslinks," J. Bone Miner. Res. 9(12), 1883-1888, 1994. N. S. Weiss, et al., "Decreased risk of fractures of the hip and lower forearm with postmenopausal use of estrogen,:" N. Engl. J. Med. 303, 1195-1198, 1980.

## Retrieval Search Log
- `pubmed_search.py`: `Schlemmer[au] AND "Posture, age, menopause, and osteopenia" AND 1994[dp]` → Resolved Schlemmer et al. 1994 (PMID 7872053) with full abstract.
- `pubmed_search.py`: `Weiss[au] AND "Decreased risk of fractures of the hip" AND 1980[dp]` → Resolved concatenated Weiss et al. 1980 NEJM (PMID 7421945) showing random community controls and 50-60% lower fracture risk with postmenopausal estrogen.
