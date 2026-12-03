---
type: source
source_id: SRC-0972
first_author: Albert
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1152/ajplegacy.1951.168.1.159
pmid: 14903124
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14903124/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 6
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0972: Albert Szent-Gyorgyi

## Bibliographic Metadata
- **Authors:** Albert
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `14903124` | DOI `10.1152/ajplegacy.1951.168.1.159` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14903124/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `6` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Bare inline name mention of Albert Szent-Gyorgyi in ms paragraph 46 (absent from article bibliography), attributed to 'experiments with rabbit hearts' showing estrogen decreased and progesterone increased readiness to work by 'building structure.' PubMed indexes Hajdu & Szent-Gyorgyi (1952, Am J Physiol 168(1):159-170, PMID 14903124; 168(1):171-175, PMID 14903125) on isolated frog heart staircase responses to DOC, serum, and digitalis (without digitized abstracts); the rabbit uterine muscle estrogen/progesterone staircase experiments were conducted by Csapo & Corner (1952) and discussed in Szent-Gyorgyi's 1953 monograph, neither of which has retrievable primary full text here.

## Dependent Claims
- [[CLM-0047 - receptor theory invalid due to membrane theory]] (`explicitly_cited`, fidelity: `unretrievable`, in [[gelatin]]) — Author-only inline mention ('Albert Szent-Gyorgyi') with no specific work cited; fidelity cannot be verified against a specific source.
- [[CLM-0406 - cancer primary mitochondrial respiratory defect preceding]] (`explicitly_cited`, fidelity: `pending`, in [[lactate]])
- [[CLM-0469 - mutations neither sufficient nor necessary tissue cancer]] (`explicitly_cited`, fidelity: `pending`, in [[adaptive-substance]])
- [[CLM-0732 - estrogenicity universal phenolic and stress response beyon]] (`explicitly_cited`, fidelity: `unretrievable`, in [[Estrogen-Receptors-what-do-they-explain]]) — No specific publication was cited by Peat, and the relevant 1952 Hajdu & Szent-Györgyi Am J Physiol papers (PMIDs 14903124/14903125) have metadata only with no retrievable PubMed abstracts or open full text.
- [[CLM-0779 - progesterone not estrogen protects heart coronary function]] (`explicitly_cited`, fidelity: `unretrievable`, in [[coronaryprogesterone]]) — Author-level citation without specific paper or page; related 1952-1953 primary texts (Hajdu & Szent-Gyorgyi; Csapo & Corner) lack PubMed abstracts and open full text (metadata_only), though bibliographic titles suggest Peat may have conflated frog-heart staircase studies with Csapo & Corner's rabbit-uterus estrogen/progesterone staircase experiment.
- [[CLM-0779 - progesterone not estrogen protects heart coronary function]] (`explicitly_cited`, fidelity: `unretrievable`, in [[heart-hormones]]) — Author-level citation without specific paper or page; related 1952-1953 primary texts (Hajdu & Szent-Gyorgyi; Csapo & Corner) lack PubMed abstracts and open full text (metadata_only), though bibliographic titles suggest Peat may have conflated frog-heart staircase studies with Csapo & Corner's rabbit-uterus estrogen/progesterone staircase experiment.
- [[CLM-0845 - ms heat intolerance dissipated nerve structure free fatty]] (`explicitly_cited`, fidelity: `unretrievable`, in [[ms]]) — Bare inline author attribution without bibliographic citation; PubMed records for Hajdu & Szent-Gyorgyi (1952, PMIDs 14903124 and 14903125) have metadata only (no abstracts) and concern frog heart rather than rabbit heart estrogen/progesterone experiments.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Hajdu[Author] AND Szent-Gyorgyi[Author] AND (staircase OR steroid OR heart)` → Found PMIDs 14903124 and 14903125 (Am J Physiol 1952), both lacking PubMed abstracts.
- `search_web`: `"Hajdu" "Szent-Gyorgyi" 1952 "frog heart" OR "staircase" estrogen progesterone` → Confirmed Hajdu & Szent-Györgyi (1952) examined DOC/digitalis/serum on frog heart staircase while Csapó & Corner (1952) tested estrogen vs progesterone on uterine staircase; original full texts paywalled.
- `pubmed_search.py`: `Hajdu[au] AND 1952[dp] AND "Am J Physiol"[ta]` → Retrieved metadata-only MEDLINE records for Hajdu & Szent-Gyorgyi 1952 frog heart studies (PMIDs 14903124, 14903125; no abstracts).
- `pubmed_search.py`: `Csapo[au] AND Corner[au] AND staircase` → Retrieved metadata-only record for Csapo & Corner 1952 Endocrinology (PMID 13010191) on estrogen/progesterone antagonism of uterine staircase.
- `search_web`: `"Szent-Gyorgyi" OR "Szent-Györgyi" staircase progesterone estrogen heart OR uterus OR rabbit` → Confirmed Csapo & Corner (1952) rabbit uterus staircase study and Hajdu/Szent-Gyorgyi frog heart staircase studies; primary full texts not directly retrieved.
- `pubmed_search.py`: `Szent-Gyorgyi[au] AND (electronic OR charge transfer OR progesterone OR heart)` → Confirmed Szent-Gyorgyi bioelectronics publications on PubMed; no specific paper or book specified by Peat.
- `pubmed_search.py`: `(Hajdu[au] AND Szent-Gyorgyi[au] AND 1952[dp])` → Confirmed PubMed metadata for Hajdu & Szent-Gyorgyi 1952 frog heart papers (PMIDs 14903124, 14903125); both lack abstracts.
- `search_web`: `"Szent-Gyorgyi" "progesterone" "estrogen" "rabbit" "heart" "staircase" OR "building structure"` → Confirmed Hajdu & Szent-Gyorgyi studied frog heart staircase whereas Csapo & Corner studied rabbit uterine muscle with estrogen and progesterone; primary monograph text not retrieved.
