---
type: source
source_id: SRC-0079
first_author: Medvedev
year: 1991
journal_or_venue: Voprosy meditsinskoi khimii
source_type: journal_article
doi: null
pmid: 1759390
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/1759390/"
language: Russian/Eastern European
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

# SRC-0079: Medvedev (1991). [The role of monoamine oxidase in the regulation of mitochondrial energy functions]. Voprosy meditsinskoi khimii.

## Bibliographic Metadata
- **Authors:** Medvedev AE, Gorkin VZ
- **Year:** `1991` | **Venue:** Voprosy meditsinskoi khimii
- **Identifiers:** PMID `1759390` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/1759390/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** Russian/Eastern European / Soviet/Eastern European journal
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Verified English PubMed abstract (PMID 1759390) of a 1991 Russian-language article in Voprosy Meditsinskoi Khimii (37(5):2-6) by Medvedev AE and Gorkin VZ; full Russian print text is not open-access digitized (OpenAlex is_oa=false). Incubation of aldehyde dehydrogenase (ALDH)-free rat liver mitochondrial preparations with biogenic amines (serotonin, tyramine, 2-phenylethylamine, 5-methoxytryptamine) inhibited outer-membrane rotenone-insensitive NADH-cytochrome c reductase and inner-membrane succinate dehydrogenase and succinate-cytochrome c reductase. Critically, pretreatment with MAO inhibitors (clorgyline + deprenyl) completely inhibited MAO and prevented the inhibitory effects of ALL amines tested, and 5-methoxyindolyl-3-acetaldehyde reproduced the MAO-dependent effect independently of clorgyline/deprenyl. The authors concluded that MAO-A/MAO-B oxidative deamination products (probably reactive aldehydes), NOT intact serotonin itself, mediated mitochondrial enzyme inhibition in ALDH-free preparations.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[serotonin-disease-aging-inflammation]]) — Peat explicitly cites Medvedev (1990, 1991) inline for serotonin directly inhibiting mitochondrial respiratory enzymes to reduce energy production. While Medvedev & Gorkin (1991) did show serotonin inhibited SDH and cytochrome c reductases in ALDH-free isolated rat liver mitochondria, the effect was completely prevented by MAO inhibitors (clorgyline + deprenyl), shared with other monoamines, and attributed to MAO-generated reactive aldehyde metabolites rather than direct inhibition by serotonin itself; cellular respiration and ATP generation were not measured.
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `pending`, in [[thyroid-insanities]])

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #52): Vopr Med Khim. 1991 Sep-Oct;37(5):2-6. [The role of monoamine oxidase in the regulation of mitochondrial energy functions]. Medvedev AE, Gorkin VZ.
- [[thyroid-insanities]] (ref #4): Vopr Med Khim 1991 Sep-Oct;37(5):2-6. [The role of monoamine oxidase in the regulation of mitochondrial energy functions]. Medvedev AE, Gorkin VZ.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 1759390` → Verified PMID 1759390 and retrieved complete official English PubMed abstract.
- `OpenAlex API`: `https://api.openalex.org/works/pmid:1759390` → Confirmed abstract indexed; is_oa=false, no open-access full-text PDF.
- `search_web`: `site:elibrary.ru "Медведев" "Горкин" "моноаминоксидазы" митохондрий 1991 OR 1990` → Confirmed Russian bibliographic citation (Vopr Med Khim 1991 37(5):2-6); full Russian PDF not publicly open access.
