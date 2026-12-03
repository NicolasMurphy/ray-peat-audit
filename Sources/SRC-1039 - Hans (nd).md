---
type: source
source_id: SRC-1039
first_author: Hans
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1210/jcem-6-2-117
pmid: 21025115
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/21025115/"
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
- **Identifiers:** PMID `21025115` | DOI `10.1210/jcem-6-2-117` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/21025115/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `8` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline mention of Hans Selye in menopause paragraph 9 (absent from bottom bibliography) asserting that 'since Selye's work, it has been known that estrogen creates the same conditions as occur in the shock phase of the stress reaction.' PubMed indexes Selye's foundational General Adaptation Syndrome reviews (e.g., J Clin Endocrinol Metab 1946, PMID 21025115; Science 1955, PMID 13255902; J Am Geriatr Soc 1970, PMID 5458749) without digitized abstracts, and no specific Selye paper on estrogen mimicking shock is cited or retrieved.

## Dependent Claims
- [[CLM-0047 - receptor theory invalid due to membrane theory]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Bare author name ('Hans Selye') without specific title, year, or page reference; cannot verify what specific Selye passage Peat invokes against conventional receptor-ligand theory.
- [[CLM-0360 - estrogen collagen formation]] (`explicitly_cited`, fidelity: `unretrievable`, in [[diabetes]]) — Bare author name ('Selye') invoked generically in diabetes para 4 regarding connective-tissue changes in stress and aging without citing a specific study showing estrogen stiffens tendons or collagen.
- [[CLM-0569 - perceived agency functional system anabolic neural stress]] (`explicitly_cited`, fidelity: `unretrievable`, in [[aging-estrogen-progesterone]]) — Author-only inline mention ('Hans Selye') without a specific publication; cannot audit citation fidelity against a specific source text.
- [[CLM-0592 - stored iron generates radiation like free radicals convert]] (`explicitly_cited`, fidelity: `unretrievable`, in [[iron-dangers]]) — Bare author name ('Hans Selye') without a specific publication citation; while Selye's 1962 calciphylaxis monograph used iron preparations as challengers in experimental cutaneous calcification/sclerosis models, no specific Selye text comparing stored iron to ionizing radiation or showing vitamin E prevention of experimental scleroderma could be retrieved for fidelity scoring.
- [[CLM-0649 - stress estrogen and cortisol cause capillary fragility clo]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Bare author name ('Hans Selye') without a specific paper or monograph citation; although Selye classically described stress-induced GI ulceration, thymic involution, and adrenal hemorrhage in the General Adaptation Syndrome and progesterone's stress-buffering effects, no specific cited work is identified to score fidelity against Peat's comprehensive clotting/bleeding thesis.
- [[CLM-0737 - estrogen mimics shock cellular water calcium uptake venous]] (`explicitly_cited`, fidelity: `unretrievable`, in [[aging-estrogen-progesterone]]) — Unspecified bare author reference ('Hans Selye') with no publication details; exact estrogen-shock experiment cannot be retrieved or verified.
- [[CLM-0763 - estrogen mimics shock phase of stress reaction and shock r]] (`explicitly_cited`, fidelity: `unretrievable`, in [[menopause]]) — Bare inline author mention of Hans Selye without a specific work cited; indexed Selye stress reviews in PubMed contain metadata only without abstracts.
- [[CLM-0779 - progesterone not estrogen protects heart coronary function]] (`explicitly_cited`, fidelity: `unretrievable`, in [[coronaryprogesterone]]) — Author-level reference to Hans Selye's 1940s work without specific citation; primary 1940s papers lack PubMed abstracts and were not directly retrieved (metadata_only).
- [[CLM-0779 - progesterone not estrogen protects heart coronary function]] (`explicitly_cited`, fidelity: `unretrievable`, in [[heart-hormones]]) — Author-level reference to Hans Selye's 1940s work without specific citation; primary 1940s papers lack PubMed abstracts and were not directly retrieved (metadata_only).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Selye[Author] AND (scleroderma OR calciphylaxis OR collagen OR "general adaptation")` → Confirmed bibliographic records for Selye's canonical stress articles (BMJ 1950 PMID 15426759, Science 1955 PMID 13255902, JCEM 1946 PMID 21025115); no specific publication was cited by Peat.
- `search_web`: `"Hans Selye" "receptors" OR "scleroderma" "calciphylaxis" "iron" OR "capillary" "hemorrhage" "progesterone" "stress"` → Confirmed Selye's overarching work on General Adaptation Syndrome, calciphylaxis (1962) with iron challengers, and progesterone anesthetic/stress-buffering properties; unable to map Peat's bare author mentions to single verifiable texts.
- `pubmed_search.py`: `Selye[Author] AND progesterone AND (adrenalectomy OR adrenalectomized OR sodium OR life)` → Confirmed extensive Selye corpus lacking abstracts; no specific estrogen-shock work is identified by Peat.
- `pubmed_search.py`: `Selye[au] AND (progesterone OR anesthetic OR steroid) AND (1941[dp] OR 1942[dp])` → Confirmed 1941-1942 Selye Science records (PMIDs 17774030, 17843907) without abstracts.
- `search_web`: `"Hans Selye" estrogen shock progesterone 1940s OR 1941 OR 1942` → Confirmed historical context of Selye's 1940s GAS/steroid research; primary 1940s papers not directly retrieved.
- `pubmed_search.py`: `Selye H[au] AND stress` → Confirmed Selye's stress physiology corpus on PubMed (e.g., PMID 15426759, 1950); no specific paper cited by Peat.
- `pubmed_search.py`: `Selye[au] AND (arthritis OR "diseases of adaptation" OR estrogen)` → Confirmed bibliographic records for Selye's 1936-1970 stress reviews (PMIDs 21025115, 13255902, 5458749); none have PubMed abstracts.
- `pubmed_search.py`: `Selye[au] AND (estradiol OR oestradiol OR estrogen OR folliculoid) AND (alarm OR shock OR stress OR arthritis)` → Returned only Selye & Szabo 1972 (PMID 5063564, no abstract); no primary Selye abstract linking estrogen to the shock phase retrieved.
