---
type: source
source_id: SRC-0008
first_author: Watanabe
year: 1969
journal_or_venue: Endocrinologia japonica
source_type: journal_article
doi: 10.1507/endocrj1954.16.133
pmid: 4309704
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/4309704/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0008: Watanabe (1969). Serotonin-induced swelling of rat liver mitochondria. Endocrinologia japonica.

## Bibliographic Metadata
- **Authors:** Watanabe Y, Shibata S, Kobayashi B
- **Year:** `1969` | **Venue:** Endocrinologia japonica
- **Identifiers:** PMID `4309704` | DOI `10.1507/endocrj1954.16.133` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/4309704/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
PubMed (PMID 4309704) contains metadata/MeSH without an abstract; OpenAlex (DOI 10.1507/endocrj1954.16.133) indexes the published abstract and identifies an open-access J-STAGE PDF (https://www.jstage.jst.go.jp/article/endocrj1954/16/1/16_1_133/_pdf), though direct PDF retrieval was blocked by network policy so verification is strictly abstract_only. Watanabe, Shibata & Kobayashi (1969) demonstrated that serotonin creatinine sulfate (down to 5 uM) and Sephadex-purified serotonin HCl induced swelling of isolated rat liver mitochondria in vitro, with sulfate/creatinine sulfate enhancing swelling. Swelling simulated NAD-linked substrate swelling, acted synergistically with NAD-linked substrates and additively with Ca2+, was counteracted by succinate, and was reversed by ATP without exogenous Mg2+. Crucially, swelling was prevented by respiratory inhibitors (rotenone, amytal, antimycin A, cyanide) and dinitrophenol, was NOT prevented by an MAO inhibitor (beta-isopropylphenylhydrazine), and serotonin actually prevented ascorbate-induced mitochondrial lysis; the authors concluded swelling depended on active electron flow through the NAD-linked respiratory chain rather than respiratory inhibition.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `contradicts/both`, in [[serotonin-depression-aggression]]) — Demonstrated reversible, ATP-contractible swelling of isolated rat liver mitochondria down to 5 uM serotonin that required active NAD-linked electron transport (prevented by rotenone, amytal, antimycin A, cyanide, and DNP) and prevented ascorbate-induced lysis; it did NOT demonstrate inhibition of mitochondrial respiration or cellular ATP depletion.
- [[CLM-0061 - serotonin estrogen liver brain energy metabolism]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[serotonin-depression-aggression]]) — Shows serotonin affects isolated rat liver mitochondrial volume/permeability in vitro in a respiration-dependent manner, but provides no evidence on intact liver bioenergetics in vivo, brain bioenergetics, or estrogen.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #8): Watanabe Y; Shibata S; Kobayashi B. Serotonin-induced swelling of rat liver mitochondria. Endocrinologia Japonica, 1969 Feb, 16(1):133-47.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 4309704` → Confirmed PMID 4309704 and DOI 10.1507/endocrj1954.16.133; PubMed abstract is null.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1507/endocrj1954.16.133` → Retrieved published abstract via abstract_inverted_index and identified J-STAGE OA PDF URL (16_1_133/_pdf).
- `search_web`: `site:jstage.jst.go.jp "Serotonin-induced swelling of rat liver mitochondria" Watanabe 1969` → Confirmed J-STAGE / Endocrinologia Japonica bibliographic record; direct curl fetch of J-STAGE PDF blocked by sandbox egress policy.
