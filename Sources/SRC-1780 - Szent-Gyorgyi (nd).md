---
type: source
source_id: SRC-1780
first_author: Szent-Gyorgyi
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: null
pmcid: null
canonical_url: null
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: unretrievable
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1780: Szent-Gyorgyi (heart muscle estrogen/progesterone experiment)

## Bibliographic Metadata
- **Authors:** Szent-Gyorgyi
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `unretrievable` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Unreferenced inline attribution ('Szent-Gyorgyi... investigated the effects of estrogen and progesterone on the heart muscle. He showed that estrogen excess prevents the increase of stroke volume as the speed increases, but that progesterone increases the stroke volume as the heart accelerates'). PubMed and web searches locate Hajdu & Szent-Gyorgyi's classic 1952 frog-heart staircase papers in Am J Physiol (PMIDs 14903124 and 14903125), which tested deoxycorticosterone (DOC), serum, and digitalis glucosides (no abstracts online), and Csapo & Corner (1952, Endocrinology 51:378, PMID 13010191), which studied estrogen vs. progesterone on the staircase phenomenon in UTERINE rather than cardiac muscle. No verifiable Szent-Gyorgyi primary publication showing estrogen vs. progesterone oppositely regulating cardiac stroke volume during rate acceleration could be retrieved.

## Dependent Claims
- [[CLM-0735 - progesterone increases blood flow and stroke volume estrog]] (`explicitly_cited`, fidelity: `unretrievable`, in [[aging-estrogen-progesterone]]) — No specific paper is cited by Peat, and searches across PubMed and scholarly archives find no Szent-Gyorgyi primary study demonstrating opposite estrogen/progesterone effects on cardiac stroke volume during heart-rate acceleration (Peat appears to conflate Hajdu & Szent-Gyorgyi's 1952 frog-heart DOC/digitalis staircase papers, PMIDs 14903124/14903125, with Csapo & Corner's 1952 estrogen/progesterone uterine-muscle staircase paper, PMID 13010191, none of which has retrievable online full text/abstract).

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `(Hajdu[au] AND "Szent-Gyorgyi"[au] AND heart) OR ("Szent-Gyorgyi"[au] AND (progesterone OR estrogen) AND heart) OR (Csapo[au] AND Corner[au] AND staircase AND 1952[dp])` → Retrieved Hajdu & Szent-Gyorgyi 1952 frog-heart papers on DOC/serum (PMID 14903124) and digitalis (PMID 14903125) and Csapo & Corner 1952 on estrogen/progesterone uterine staircase (PMID 13010191), all lacking abstracts; no Szent-Gyorgyi cardiac estrogen/progesterone stroke-volume study found.
- `search_web`: `"Hajdu" "Szent-Gyorgyi" "1952" "Action of DOC and serum on the frog heart" progesterone estrogen staircase` → Confirmed Hajdu & Szent-Gyorgyi (1952) tested DOC/serum/digitalis on frog-heart staircase while Csapo & Corner (1952) tested estrogen vs. progesterone on uterine smooth muscle staircase; no retrievable Szent-Gyorgyi cardiac estrogen/progesterone experiment.
