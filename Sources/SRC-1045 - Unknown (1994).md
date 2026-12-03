---
type: source
source_id: SRC-1045
first_author: Unknown
year: 1994
journal_or_venue: null
source_type: journal_article
doi: 10.1007/BF02435012
pmid: null
pmcid: null
canonical_url: "https://doi.org/10.1007/BF02435012"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 1
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1045: Unknown (1994). Choi, J. H. and B. P. Yu, "Modulation of age-related alterations of iron, ferritin, and lipid peroxidation in rat serum," Age 17(3), 93-97,.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1994` | **Venue:** Unknown
- **Identifiers:** PMID `none` | DOI `10.1007/BF02435012` | PMCID `none`
- **URL:** https://doi.org/10.1007/BF02435012
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `2` article(s)

## Verified Source Findings
Choi JH & Yu BP (1994, Age 17(3):93-97, 'Modulation of age-related alterations of iron, ferritin, and lipid peroxidation in rat serum', DOI 10.1007/BF02435012). Verified bibliographic indexing and DOI live via OpenAlex; not indexed in PubMed or PMC, and Springer publisher page is paywalled without a publicly accessible abstract. (As contextual background only, the same authors' PubMed-indexed companion paper Choi, Kim & Yu 1998, PMID 10995054, examined 40% dietary restriction attenuating age-related iron/ferritin/ROS accumulation in rat brain synaptosomes rather than isolating dietary iron removal as the primary cause of CR lifespan extension.)

## Dependent Claims
- [[CLM-0594 - excess iron and aluminum involved in neurodegenerative bra]] (`bibliography_inferred`, fidelity: `pending`, in [[alzheimers2]])
- [[CLM-0595 - calorie restriction longevity explained by reduced dietary]] (`explicitly_cited`, fidelity: `unretrievable`, in [[iron-dangers]]) — Bibliographic existence and DOI (10.1007/BF02435012) were verified via OpenAlex (metadata_only), but neither the abstract nor full text of the paywalled 1994 Age paper was retrieved to audit Peat's assertion that it identified dietary iron rather than calories as the major life-shortening factor.

## Raw Citations in Peat's Articles
- [[alzheimers2]] (ref #51): J. H. Choi and B. P. Yu, "Modification of age-related alterations of iron, ferritin, and lipid peroxidation in rat serum," Age 17(3), 93-97, 1994.
- [[iron-dangers]] (ref #7): Choi, J. H. and B. P. Yu, "Modulation of age-related alterations of iron, ferritin, and lipid peroxidation in rat serum," Age 17(3), 93-97, 1994.

## Retrieval Search Log
- `pubmed_search.py`: `Choi[Author] AND Yu[Author] AND ferritin AND 1994[dp]` → Age (1994) Vol. 17 not indexed in PubMed.
- `OpenAlex API`: `https://api.openalex.org/works/https://doi.org/10.1007/BF02435012` → Verified exact bibliographic record (Jin-Ho Choi & Byung Pal Yu, Age 1994;17(3):93-97, DOI 10.1007/BF02435012); no abstract available (is_oa=false).
- `search_web`: `"Modulation of age-related alterations of iron, ferritin, and lipid peroxidation in rat serum" "10.1007" OR "doi" OR "abstract" -raypeat` → Confirmed journal publication; verbatim 1994 abstract/full text behind Springer paywall and not retrieved.
