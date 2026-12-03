---
type: source
source_id: SRC-3329
first_author: Itabashi
year: 1988
journal_or_venue: null
source_type: journal_article
doi: 10.2169/naika.77.695
pmid: 2905728
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2905728/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3329: Itabashi, et al., 1988

## Bibliographic Metadata
- **Authors:** Itabashi
- **Year:** `1988` | **Venue:** Unknown
- **Identifiers:** PMID `2905728` | DOI `10.2169/naika.77.695` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2905728/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Itabashi H, Naito T, Sato A, Takemura Y (1988, Nihon Naika Gakkai Zasshi 77(5):695-699; PMID 2905728, DOI 10.2169/naika.77.695), '[A case of hypothyroidism with marked hypertrophy of external ocular muscles and highly elevated thyroid-stimulating antibody (TSAb)].' Japanese abstract retrieved via OpenAlex (J-STAGE bronze OA): describes a 65-year-old man with primary hypothyroidism due to chronic Hashimoto's thyroiditis (strongly positive anti-thyroglobulin and anti-microsomal antibodies) who exhibited marked extraocular muscle hypertrophy and optic nerve compression (infiltrative ophthalmopathy) alongside strongly positive TBII and TSAb (and negative TSBA). Authors explicitly concluded that severe thyroid destruction by chronic thyroiditis prevented the thyroid from responding to TSAb, leaving the patient hypothyroid while manifesting autoimmune Basedow/Graves' infiltrative ophthalmopathy.

## Dependent Claims
- [[CLM-0666 - hypothyroidism delays cellular repolarization causes swell]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[water]]) — OWN-SOURCE CONTRADICTION (mechanism): In water p. 21, Peat cites Itabashi et al. (1988) as evidence that 'Enlargement of any muscle can result from the excessive hydration produced by thyroid deficiency, but when it happens to the muscles behind the eyes (Itabashi, et al., 1988), it often leads to a diagnosis of hyperthyroidism, rather than hypothyroidism.' In fact, Itabashi et al. explicitly concluded the extraocular muscle hypertrophy and optic nerve compression represented autoimmune Graves' (Basedow) infiltrative ophthalmopathy driven by highly elevated thyroid-stimulating antibodies (TSAb/TBII) in a patient whose thyroid gland had been destroyed by preceding chronic Hashimoto's thyroiditis—directly contradicting Peat's claim that thyroid-deficiency cellular over-hydration caused the muscle enlargement.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `Itabashi[au] AND 1988[dp] AND (thyroid OR hypothyroid* OR eye OR orbit* OR muscle OR ophthalmopath*)` → Resolved exact paper PMID 2905728, DOI 10.2169/naika.77.695 (no English abstract in PubMed).
- `OpenAlex`: `https://api.openalex.org/works/https://doi.org/10.2169/naika.77.695` → Retrieved full Japanese abstract and confirmed J-STAGE OA PDF URL (https://www.jstage.jst.go.jp/article/naika1913/77/5/77_5_695/_pdf).
