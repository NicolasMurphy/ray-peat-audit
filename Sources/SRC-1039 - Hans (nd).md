---
type: source
source_id: SRC-1039
first_author: Hans
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/15426759/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 8
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1039: Hans Selye

## Bibliographic Metadata
- **Authors:** Hans
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/15426759/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `8` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unspecified bare author reference ('Hans Selye') cited across four disparate Peat articles without any title, year, journal, or book page. Hans Selye (1907-1982) published over 1,700 papers and 39 monographs establishing the General Adaptation Syndrome (e.g., Nature 1936; Br Med J 1950, PMID 15426759/PMC2038162; Science 1955, PMID 13255902), steroid anesthesia/progesterone sedation (1941-1942), experimental stress-induced GI/adrenal/thymic hemorrhagic lesions, and calciphylaxis/iron-challenger cutaneous sclerosis models (Calciphylaxis, 1962). Because Peat cites no specific work or passage for any of the four linked claims, exact bibliographic text verification is impossible.

## Dependent Claims
- [[CLM-0047 - receptor theory invalid due to membrane theory]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Bare author name ('Hans Selye') without specific title, year, or page reference; cannot verify what specific Selye passage Peat invokes against conventional receptor-ligand theory.
- [[CLM-0360 - estrogen collagen formation]] (`explicitly_cited`, fidelity: `unretrievable`, in [[diabetes]]) — Bare author name ('Selye') invoked generically in diabetes para 4 regarding connective-tissue changes in stress and aging without citing a specific study showing estrogen stiffens tendons or collagen.
- [[CLM-0569 - perceived agency functional system anabolic neural stress]] (`explicitly_cited`, fidelity: `pending`, in [[aging-estrogen-progesterone]])
- [[CLM-0592 - stored iron generates radiation like free radicals convert]] (`explicitly_cited`, fidelity: `unretrievable`, in [[iron-dangers]]) — Bare author name ('Hans Selye') without a specific publication citation; while Selye's 1962 calciphylaxis monograph used iron preparations as challengers in experimental cutaneous calcification/sclerosis models, no specific Selye text comparing stored iron to ionizing radiation or showing vitamin E prevention of experimental scleroderma could be retrieved for fidelity scoring.
- [[CLM-0649 - stress estrogen and cortisol cause capillary fragility clo]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Bare author name ('Hans Selye') without a specific paper or monograph citation; although Selye classically described stress-induced GI ulceration, thymic involution, and adrenal hemorrhage in the General Adaptation Syndrome and progesterone's stress-buffering effects, no specific cited work is identified to score fidelity against Peat's comprehensive clotting/bleeding thesis.
- [[CLM-0737 - estrogen mimics shock cellular water calcium uptake venous]] (`explicitly_cited`, fidelity: `pending`, in [[aging-estrogen-progesterone]])
- [[CLM-0763 - estrogen mimics shock phase of stress reaction and shock r]] (`explicitly_cited`, fidelity: `pending`, in [[menopause]])
- [[CLM-0779 - progesterone not estrogen protects heart coronary function]] (`explicitly_cited`, fidelity: `pending`, in [[coronaryprogesterone]])
- [[CLM-0779 - progesterone not estrogen protects heart coronary function]] (`explicitly_cited`, fidelity: `pending`, in [[heart-hormones]])

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Selye[Author] AND (scleroderma OR calciphylaxis OR collagen OR "general adaptation")` → Confirmed bibliographic records for Selye's canonical stress articles (BMJ 1950 PMID 15426759, Science 1955 PMID 13255902, JCEM 1946 PMID 21025115); no specific publication was cited by Peat.
- `search_web`: `"Hans Selye" "receptors" OR "scleroderma" "calciphylaxis" "iron" OR "capillary" "hemorrhage" "progesterone" "stress"` → Confirmed Selye's overarching work on General Adaptation Syndrome, calciphylaxis (1962) with iron challengers, and progesterone anesthetic/stress-buffering properties; unable to map Peat's bare author mentions to single verifiable texts.
