---
type: source
source_id: SRC-4104
first_author: Unknown
year: 1965
journal_or_venue: null
source_type: journal_article
doi: 10.1038/205328a0
pmid: 14243409
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14243409/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-4104: Unknown (1965). S. W. Fox, Nature 205, 328, 1965; Naturwissenschaften 60, 359, 1973.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1965` | **Venue:** Unknown
- **Identifiers:** PMID `14243409` | DOI `10.1038/205328a0` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14243409/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Combined reference to two pre-abstract papers by Sidney W. Fox: (1) Fox SW (1965, Nature 205:328-340; PMID 14243409, DOI 10.1038/205328a0, 'A theory of macromolecular and cellular origins') and (2) Fox SW (1973, Naturwissenschaften 60(8):359-368; PMID 4745548, DOI 10.1007/BF00602509, 'Origin of the cell: experiments and premises'). Both records are confirmed on PubMed with DOIs, but neither carries an indexed abstract nor open-access full text. Secondary scholarly summaries confirm Fox reported thermal polycondensation of dry amino acids into non-random catalytic 'proteinoids' that self-assembled in water into double-boundary microspheres.

## Dependent Claims
- [[CLM-1042 - dry environment origin of life without lipid membranes]] (`explicitly_cited`, fidelity: `unretrievable`, in [[membranes]]) — Both Fox (1965, PMID 14243409) and Fox (1973, PMID 4745548) are metadata-only pre-abstract records without open primary full text. Secondary scholarly summaries corroborate Peat's description of Fox's dry thermal amino-acid polymerization into catalytic proteinoids with double-layered microsphere boundaries, but Fox's work did not establish Peat's further claims about ATP synthesis disappearing in water-controlling environments or that modern organisms have never needed lipid membranes or essential fatty acids.

## Raw Citations in Peat's Articles
- [[membranes]] (ref #4): S. W. Fox, Nature 205, 328, 1965; Naturwissenschaften 60, 359, 1973.

## Retrieval Search Log
- `pubmed_search.py`: `("A Theory of Macromolecular and Cellular Origins"[ti]) OR ("Origin of the Cell: Experiments and Premises"[ti])` → Confirmed PubMed records and DOIs for both Fox (1965, PMID 14243409, DOI 10.1038/205328a0) and Fox (1973, PMID 4745548, DOI 10.1007/BF00602509); both have null abstracts.
- `search_web`: `"A Theory of Macromolecular and Cellular Origins" "Fox" 1965 Nature abstract OR summary AND "Origin of the cell: experiments and premises" 1973` → Confirmed secondary summaries of Fox's thermal proteinoid and microsphere experiments; no open primary full text retrieved.
