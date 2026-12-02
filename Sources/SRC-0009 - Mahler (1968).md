---
type: source
source_id: SRC-0009
first_author: Mahler
year: 1968
journal_or_venue: "Proceedings of the Society for Experimental Biology and Medicine. Society for Experimental Biology and Medicine (New York, N.Y.)"
source_type: journal_article
doi: 10.3181/00379727-127-32874
pmid: 4297693
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4297693/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0009: Mahler (1968). The influence of serotonin on oxidative metabolism of brain mitochondria. Proceedings of the Society for Experimental Biology and Medicine. Society for Experimental Biology and Medicine (New York, N.Y.).

## Bibliographic Metadata
- **Authors:** Mahler DJ, Humoller FL
- **Year:** `1968` | **Venue:** Proceedings of the Society for Experimental Biology and Medicine. Society for Experimental Biology and Medicine (New York, N.Y.)
- **Identifiers:** PMID `4297693` | DOI `10.3181/00379727-127-32874` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4297693/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
PubMed record (PMID 4297693) contains bibliographic metadata and MeSH terms without an abstract, while OpenAlex (DOI 10.3181/00379727-127-32874) indexes the complete published abstract (paywalled full text, is_oa=false). Mahler & Humoller (1968) studied isolated rat brain mitochondria in vitro and found that addition of serotonin inhibited both phosphorus and oxygen uptake, with phosphorus uptake more sensitive, causing uncoupling of oxidative phosphorylation (reduced P/O ratio). Crucially, this inhibitory/uncoupling effect was abolished by monoamine oxidase (MAO) blockade and reproduced by 3-indole-acetaldehyde, indicating mediation by the MAO-generated carbonyl/aldehyde derivative rather than direct enzyme inhibition by intact serotonin.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `contradicts/mechanism`, in [[serotonin-depression-aggression]]) — Supports the in vitro observation that adding serotonin to isolated rat brain mitochondria inhibits oxygen and phosphorus uptake and uncouples oxidative phosphorylation (lower P/O), but refutes direct intact-serotonin enzyme inhibition: MAO blockade completely removed the effect and 3-indole-acetaldehyde mimicked it, showing mediation by MAO-derived aldehyde metabolites in isolated mitochondria.
- [[CLM-0061 - serotonin estrogen liver brain energy metabolism]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[serotonin-depression-aggression]]) — Examines MAO-dependent effects of serotonin on isolated rat brain mitochondria in vitro only; provides no evidence on liver bioenergetics, intact in vivo brain metabolism, or estrogen.
- [[CLM-0088 - serotonin neuronal excitotoxic death]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[serotonin-depression-aggression]]) — Hypothesizes from isolated brain mitochondrial uncoupling that serotonin could impede brain function by inhibiting energy-producing reactions, but did not test intact neurons, excitatory activation, glutamate/NMDA receptors, or excitotoxic cell death.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #9): Mahler DJ; Humoller FL. The influence of serotonin on oxidative metabolism of brain mitochondria. Proceedings of the Society for Experimental Biology and Medicine, 1968 Apr, 127(4):1074-9.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4297693` → Confirmed PMID 4297693 and DOI 10.3181/00379727-127-32874; PubMed abstract field is empty.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.3181/00379727-127-32874` → Retrieved complete published abstract via abstract_inverted_index; confirmed is_oa=false (no open PDF).
- `search_web`: `"The influence of serotonin on oxidative metabolism of brain mitochondria" Mahler Humoller 1968 1074` → Confirmed bibliographic indexing on PubMed/Internet Archive queries; no open-access full text found.
