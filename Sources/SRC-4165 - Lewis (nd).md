---
type: source
source_id: SRC-4165
first_author: Lewis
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
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-4165: Lewis Terman, Genetic Studies of Genius

## Bibliographic Metadata
- **Authors:** Lewis
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `none` | PMCID `none`
- **URL:** _Unresolved_
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Terman LM et al., Genetic Studies of Genius (Stanford University Press, 5 vols., 1925-1959; esp. Vol IV Terman & Oden 1947, The Gifted Child Grows Up, and Vol V 1959, The Gifted Group at Mid-Life). Tracked ~1,528 high-IQ California children (primarily Stanford-Binet IQ >=140, mean ~151) across adulthood. Contrary to 'early ripe, early rot' / 'mad genius' stereotypes, Terman & Oden found the gifted cohort was healthier, better educated, and at least as well adjusted mentally as the general population. While Terman held documented eugenic and racial-hierarchy views in his broader career (e.g., 1916 The Measurement of Intelligence, American Eugenics Society, Human Betterment Foundation), Genetic Studies of Genius itself tracked a predominantly white, affluent California cohort rather than conducting interracial superiority comparisons.

## Dependent Claims
- [[CLM-1048 - high iq prodigies do not burn out but suffer isolation mal]] (`explicitly_cited`, fidelity: `contradicts/phenomenon`, in [[intelligence]]) — Although Peat accurately notes Terman refuted the stereotype that bright children are physically sickly or frail, Peat directly reverses Terman & Oden's core empirical findings by asserting that 'contrary to his expectation, there was an association between maladjustment and higher I.Q.; the incidence of neurotic fatigue, anxiety, and depression increased along with the I.Q.' and that 'the least bright of his group were more successful in many ways than the most bright.' In fact, Terman & Oden (1947, Vol IV Ch. XXI) found virtually identical mental-health, nervous-symptom, and adjustment ratings in the IQ >=170 subgroup (n=81) vs the rest of the cohort (and lower/comparable psychopathology vs population norms), while Group A vs Group C men had nearly identical childhood IQs (~150-155, not inversely related to success), and Martin & Kubzansky (2005, PMID 16150888) showed higher childhood IQ within Terman's cohort predicted significantly lower 64-year mortality up to IQ 163.
- [[CLM-1049 - iq testing eugenic racial superiority origins goddard term]] (`explicitly_cited`, fidelity: `extrapolates`, in [[intelligence]]) — Accurately captures that Terman's Genetic Studies of Genius aimed to disprove popular negative stereotypes about gifted children and reflects Terman's well-documented broader eugenic and white-racial-hierarchy ideology, while extrapolating Genetic Studies of Genius itself (which studied a predominantly white affluent California sample rather than comparing racial groups) as a direct vehicle for proving white racial superiority.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `search_web`: `"Terman" "Oden" "1947" "47 men" OR "34 women" OR "81 subjects" "170" "maladjustment"` → Verified Terman & Oden (1947, Vol IV Ch. XXI) findings on the 81 IQ >=170 subjects showing mental health, nervous symptoms, and adjustment ratings virtually identical to the overall gifted group.
- `search_web`: `"Terman" "1947" "Group A" "Group C" "mean IQ" "155" OR "150" OR "154" OR "151"` → Verified Vol IV Group A vs Group C analysis showing virtually identical childhood mean IQs (~150-155) separated by non-intellective drive/persistence rather than lower IQ predicting greater success.
- `pubmed_search.py`: `Terman[tiab] AND (gifted[tiab] OR IQ[tiab]) AND (maladjustment[tiab] OR neurotic*[tiab] OR depression[tiab] OR psychopathology[tiab] OR mortality[tiab])` → Retrieved peer-reviewed longitudinal follow-ups of the Terman cohort (Martin & Kubzansky 2005 PMID 16150888; Friedman et al. 1995 PMID 7879989; Holahan & Suzuki 2004 PMID 15357330; Simonton 2016 PMID 27187021).
- `search_web`: `"Terman" "Genetic Studies of Genius" racial superiority eugenics peer reviewed history` → Confirmed Genetic Studies of Genius sought to disprove negative stereotypes of gifted children within Terman's broader positive-eugenics framework and verified his separate racial-hierarchy writings and eugenic society memberships.
