---
type: source
source_id: SRC-0605
first_author: Cortez
year: 2010
journal_or_venue: Minerva ginecologica
source_type: journal_article
doi: null
pmid: 21079578
pmcid: PMC3729592
canonical_url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3729592/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: full_text
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0605: Cortez (2010). Extranuclear signaling by estrogen: role in breast cancer progression and metastasis. Minerva ginecologica.

## Bibliographic Metadata
- **Authors:** Cortez V, Mann M, Brann DW, Vadlamudi RK
- **Year:** `2010` | **Venue:** Minerva ginecologica
- **Identifiers:** PMID `21079578` | DOI `none` | PMCID `PMC3729592`
- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC3729592/
- **Retrieval Status:** `full_text` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Cortez V, Mann M, Brann DW, Vadlamudi RK (2010, Minerva Ginecol 62(6):573-83; full text PMC3729592). Reviews extranuclear (cytoplasmic/membrane) rapid signaling by estrogen in breast cancer. Demonstrates that rapid nongenomic estrogen actions are mediated by cytoplasmic/membrane estrogen receptor alpha (ERalpha) recruiting adaptor proteins and cytosolic kinases (Src, MAPK, AKT, PI3K), not by receptor-independent transhydrogenase or steroid dehydrogenase electron transfer (zero mention of transhydrogenases).

## Dependent Claims
- [[CLM-0482 - estrogen rapidly activates transhydrogenases hypoxic shift]] (`bibliography_inferred`, fidelity: `contradicts/mechanism`, in [[cancer-disorder-energy]]) — Non-adversarial bibliography citation in cancer-disorder-energy. While confirming that estrogen triggers rapid extranuclear signaling prior to transcription, Cortez et al. (2010) explicitly establish that these rapid effects are mediated by cytoplasmic/membrane ERalpha activating cytosolic kinase cascades (Src/MAPK/AKT/PI3K), directly contradicting Peat's proposed receptor-independent pyridine-nucleotide transhydrogenase/steroid-dehydrogenase mechanism.

## Raw Citations in Peat's Articles
- [[cancer-disorder-energy]] (ref #6): Minerva Ginecol. 2010 Dec;62(6):573-83. Extranuclear signaling by estrogen: role in breast cancer progression and metastasis. Cortez V, Mann M, Brann DW, Vadlamudi RK.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 21079578` → Retrieved PubMed metadata, abstract, and PMCID PMC3729592.
- `NCBI PMC efetch`: `db=pmc&id=PMC3729592` → Retrieved full text XML (22,758 chars); verified ERalpha-mediated kinase signaling and zero mention of transhydrogenase.
