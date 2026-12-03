---
type: source
source_id: SRC-1963
first_author: Unknown
year: 1956
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0015-0282(16)32400-1
pmid: 13344547
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/13344547/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1963: Unknown (1956). J. T. Velardo, et al., "Effect of various steroids on gestation and litter size in rats," Fertility and Sterility 7(4), 301-311, 1956. "...c.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1956` | **Venue:** Unknown
- **Identifiers:** PMID `13344547` | DOI `10.1016/s0015-0282(16)32400-1` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/13344547/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Bibliographic indexing confirmed in PubMed (PMID 13344547) and OpenAlex (DOI 10.1016/s0015-0282(16)32400-1): Velardo JT, Raney NM, Smith BG, Sturgis SH (1956, Fertil Steril 7(4):301-311), 'Effect of various steroids on gestation and litter size in rats.' No abstract or full text available in PubMed, OpenAlex, or EuropePMC.

## Dependent Claims
- [[CLM-0756 - estriol is potent estrogen promoting breast cancer anti pr]] (`explicitly_cited`, fidelity: `unretrievable`, in [[estriol-des-ddt]]) — Bibliographic metadata verified on PubMed (PMID 13344547), but independent abstract/full text could not be retrieved to audit Peat's quoted excerpt.
- [[CLM-0758 - phytoestrogens cause reproductive brain deformities and un]] (`explicitly_cited`, fidelity: `unretrievable`, in [[estriol-des-ddt]]) — Metadata only in PubMed (PMID 13344547) and OpenAlex with no peer-reviewed abstract or accessible full text to independently verify Peat's block quotations about estriol and multi-steroid receptor interactions.

## Raw Citations in Peat's Articles
- [[estriol-des-ddt]] (ref #11): J. T. Velardo, et al., "Effect of various steroids on gestation and litter size in rats," Fertility and Sterility 7(4), 301-311, 1956. "...certain metabolites of estrogenic and progestative substances that were previously considered to be 'weak' or inert may well play a role in the reproductive process." "We have been impressed with the probability that any endocrine receptor-organ response is not accomplished by the independent action of one hormone alone. It appears more likely that such response is the physiological expression of the sum total of the biologic hormones and their metabolites in concert on the receptor organs." "The effect of estriol on the birth rate of these rats was more dramatic." "...when estriol was used before mating, it reduced the litter size to 66 per cent of the controls." "However, when the same dose was employed from the day of mating and daily thereafter beyond the time of usual implantation, 6 days later, a reduction of live births to 33 per cent of the controls was produced. In this experiment the medication was withheld until after ovulation had presumably occurred. The presence of placental scars and an increased incidence of abortions and stillbirths argues against the possibility that the fertile ova have been 'locked' by the estrogen in the tubes." "...the incidence of placental scars, abortions, and stillbirths further bears witness to the possibility that the steroids employed interfered with the optimum differentiation of progestational endometrial changes, rather than affecting any suppression of ovulatory mechanisms."

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 13344547` → Confirmed PubMed metadata record (PMID 13344547, DOI 10.1016/s0015-0282(16)32400-1) with no abstract.
- `search_web`: `"Effect of various steroids on gestation and litter size in rats" Velardo 1956` → Confirmed bibliographic indexing; no independent abstract or open-access full text retrieved beyond Peat's quoted excerpt.
- `pubmed_search.py`: `Velardo[au] AND 1956[dp] AND "litter size"[ti]` → Confirmed PubMed metadata record (PMID 13344547, DOI 10.1016/s0015-0282(16)32400-1) with no abstract.
- `OpenAlex / EuropePMC / search_web`: `DOI 10.1016/s0015-0282(16)32400-1; Velardo 1956 Fertility and Sterility` → Confirmed bibliographic record; no digitized abstract or open full text retrievable (only quotes echoed from Peat's essay).
