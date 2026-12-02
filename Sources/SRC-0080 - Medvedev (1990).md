---
type: source
source_id: SRC-0080
first_author: Medvedev
year: 1990
journal_or_venue: Voprosy meditsinskoi khimii
source_type: journal_article
doi: null
pmid: 2174585
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2174585/"
language: Russian
region_note: Soviet/Eastern European journal
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0080: Medvedev (1990). [Regulation by biogenic amines of energy functions of mitochondria]. Voprosy meditsinskoi khimii.

## Bibliographic Metadata
- **Authors:** Medvedev AE
- **Year:** `1990` | **Venue:** Voprosy meditsinskoi khimii
- **Identifiers:** PMID `2174585` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2174585/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** Russian / Soviet/Eastern European journal
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Verified English PubMed abstract (PMID 2174585) of a 1990 Russian-language article in Voprosy Meditsinskoi Khimii (36(5):18-21) by Medvedev AE; full Russian text is not open-access digitized (OpenAlex is_oa=false). In isolated rat liver mitochondrial membranes incubated in the presence of MAO inhibitors (clorgyline + deprenyl), multiple biogenic amines (phenylethylamine, tyramine, dopamine, tryptamine, serotonin, and spermine) decreased activities of rotenone-insensitive NADH-cytochrome c reductase, succinate-cytochrome c reductase, and succinate dehydrogenase. Spermine acted at lower concentrations than monoamines, aromatic hydroxyl groups increased potency, and Triton X-100 membrane lysis completely prevented inhibition of succinate dehydrogenase by all compounds. Medvedev concluded that biogenic amine alterations under pathological conditions—and especially during pharmacological MAO inhibition—might influence mitochondrial energy functions nonspecifically via changes in membrane surface charge; intact respiration and ATP synthesis were not measured.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`explicitly_cited`, fidelity: `extrapolates`, in [[serotonin-disease-aging-inflammation]]) — Closest of Peat's verified sources to direct serotonin-membrane inhibition (occurring in MAO-blocked isolated rat liver mitochondrial membranes), but Peat extrapolates significantly: the effect was nonspecific across biogenic amines/polyamines (with spermine more potent than serotonin), abolished by Triton X-100 (pointing to nonspecific membrane surface-charge perturbation rather than direct catalytic enzyme inhibition), framed by the author as relevant to pathological accumulation or MAOI drug blockade, and did not test intact cellular respiration or ATP production.
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `pending`, in [[thyroid-insanities]])

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #53): Vopr Med Khim. 1990 Sep-Oct;36(5):18-21. [Regulation by biogenic amines of energy functions of mitochondria]. [Article in Russian] Medvedev AE.
- [[thyroid-insanities]] (ref #3): Vopr Med Khim 1990 Sep-Oct;36(5):18-21 [Regulation by biogenic amines of energy functions of mitochondria]. Medvedev A.E. Biogenic amines (phenylethylamine, tyramine, dopamine, tryptamine, serotonin and spermine) decreased activities of the rotenone-insensitive NADH-cytochrome c reductase, the succinate cytochrome c reductase and the succinate dehydrogenase.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 2174585` → Verified PMID 2174585 and retrieved complete official English PubMed abstract.
- `OpenAlex API`: `https://api.openalex.org/works/pmid:2174585` → Confirmed abstract indexed; is_oa=false, no open-access full-text PDF.
- `search_web`: `site:pbmc.ibmc.msk.ru "Медведев" OR "Зубовская" серотонин митохондрий` → Confirmed bibliographic citation in Russian dissertation catalogs; 1990 print issue full text not publicly open access.
