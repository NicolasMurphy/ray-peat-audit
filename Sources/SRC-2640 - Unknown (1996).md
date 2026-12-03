---
type: source
source_id: SRC-2640
first_author: Unknown
year: 1996
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0006-8993(93)91753-f
pmid: 8481779
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8481779/"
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

# SRC-2640: Unknown (1996). T. O. Kokate, et al., "Neuroactive steroids protect against pilocarpine- and kainic acid-induced limbic seizures and status epilepticus in m.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1996` | **Venue:** Unknown
- **Identifiers:** PMID `8481779` | DOI `10.1016/0006-8993(93)91753-f` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8481779/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Concatenated bibliography block containing Kokate et al. (1996, Neuropharmacology 35(8):1049-56; PMID 9121607, neuroactive progesterone/DOC metabolites protecting against pilocarpine/kainic acid seizures—unrelated to adenosine) plus Phillis JW, O'Regan MH, Perkins LM (1993, Brain Res 605(2):293-7; PMID 8481779)—the entry linked to CLM-0852. Phillis et al. found that the A1 agonist CPA at 10^-8 M depressed basal rat cortical acetylcholine (ACh) efflux, at 10^-6 M INCREASED basal ACh efflux, and neither CPA nor A2 agonist CGS 21680 altered K+-evoked ACh efflux.

## Dependent Claims
- [[CLM-0530 - progesterone controls epilepsy safer than teratogenic anti]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0852 - estrogen antagonizes endogenous adenosine driving brain ex]] (`explicitly_cited`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — Phillis et al. (1993, Brain Res 605) supports low-dose (10^-8 M) A1-receptor depression of basal cortical ACh release, but showed the opposite (increased basal ACh) at 10^-6 M and zero suppression of K+-evoked ACh release (and Kokate 1996 concerns neuroactive steroids, not adenosine).

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #23): T. O. Kokate, et al., "Neuroactive steroids protect against pilocarpine- and kainic acid-induced limbic seizures and status epilepticus in mice," Neuropharmacology 35(8), 1049-1056, 1996. (With a second dose, "complete protection from the...limbic seizures and status epilepticus was obtained.") J. W. Phillis, et al., "Effect of adenosine receptor agonist on spontaneous and K+-evoked acetylcholine release from the in vivo rat cerebral cortex," Brain Res. 605(2), 293-297, 1993.

## Retrieval Search Log
- `pubmed_search.py`: `Phillis[au] AND "acetylcholine release"[ti] AND adenosine[ti] AND 1993[dp]` → Retrieved verified PubMed record and abstract for Phillis et al. (1993, Brain Res 605, PMID 8481779).
- `pubmed_search.py`: `Kokate[au] AND pilocarpine[ti] AND 1996[dp]` → Retrieved verified PubMed record and abstract for Kokate et al. (1996, Neuropharmacology, PMID 9121607).
