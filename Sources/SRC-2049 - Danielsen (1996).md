---
type: source
source_id: SRC-2049
first_author: Danielsen
year: 1996
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0895-4356(95)00547-1
pmid: 8676189
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8676189/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2049: Danielsen (1996). R. Danielsen, et, "Predominance of aortic calcification as an atherosclerotic manifestation in women: The Reykjavik study," J. of Clin. Epid.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1996` | **Venue:** Unknown
- **Identifiers:** PMID `8676189` | DOI `10.1016/0895-4356(95)00547-1` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8676189/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Concatenated osteoporosis ref 28. Header paper is Danielsen R, Sigvaldason H, Thorgeirsson G, Sigfússon N (1996, J Clin Epidemiol 49(3):383-387; PMID 8676189), showing aortic calcification on chest X-ray is more prevalent in women (8% vs 1.7%) and associated with age, hypertension, blood sugar, cholesterol, smoking, and CAD mortality (unrelated to epilepsy). The third concatenated paper—explicitly cited inline by Peat in osteoporosis p.28 for CLM-0547—is Jacono JJ & Robertson JM (1987, Epilepsia 28(5):571-577; PMID 3653063, DOI 10.1111/j.1528-1157.1987.tb03690.x), which confirmed a negative correlation between serum estrogen and ionized Ca2+ in 15 institutionalized women with primary generalized epilepsy, BUT found that FEWER seizures occurred at midcycle when estrogen was elevated and serum ionized Ca2+ was decreased, concluding this reflected a previously unreported protective (anticonvulsant) hypothalamo-hypophyseal negative feedback effect.

## Dependent Claims
- [[CLM-0536 - stress energy loss drives intracellular calcium overload a]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])
- [[CLM-0547 - intracellular calcium overload drives neurodegeneration op]] (`explicitly_cited`, fidelity: `contradicts/phenomenon`, in [[osteoporosis]]) — Non-adversarial explicit inline citation in osteoporosis p.28 ('Several studies (e.g., Jacono and Robertson, 1987) suggest that abnormal calcium regulation is involved in epilepsy') linked within CLM-0547's thesis that abnormal/excitotoxic calcium regulation drives epilepsy while estrogen lowers serum calcium and progesterone protects. In direct contradiction, Jacono & Robertson (1987, PMID 3653063, embedded in ref 28) found the opposite clinical direction: in 15 women with primary generalized epilepsy, FEWER seizures occurred at midcycle when serum estrogen was elevated and serum ionized Ca2+ was decreased, interpreting this as an anticonvulsant protective effect rather than hypocalcemic/estrogenic seizure provocation. (The header reference Danielsen 1996, PMID 8676189, studies aortic calcification and does not address epilepsy or neurodegeneration.)
- [[CLM-0606 - osteoporosis caused by estrogen exposure not deficiency]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])
- [[CLM-0621 - osteoporosis lifelong deficiency of respiratory energy and]] (`bibliography_inferred`, fidelity: `pending`, in [[osteoporosis]])

## Raw Citations in Peat's Articles
- [[osteoporosis]] (ref #28): R. Danielsen, et, "Predominance of aortic calcification as an atherosclerotic manifestation in women: The Reykjavik study," J. of Clin. Epidemiology 49(3), 383-387, 1996. (...a potential relation to pulse pressure; associated with blood sugar, use of antidiabetic drugs, serum cholesterol, smoking; much more frequent in women.) F. Etcharry, et al., Fahr's disease and mitochondrial myopathy," Revue Neurologique 151(12), 731-733, 1995. (Calcification of the basal ganglia, Fahr's disease, associated with mitochondrial myopathy.) J. J. Jacono and J. M. Robertson, "The effects of estrogen, progesterone, and ionized calcium on seizures during the menstrual cycle of epileptic women," Epilepsia 28(5), 571-577, 1987.

## Retrieval Search Log
- `pubmed_search.py`: `Danielsen[au] AND 1996[dp] AND "aortic calcification"` → Retrieved Danielsen et al. 1996 (PMID 8676189) full abstract.
- `pubmed_search.py`: `"The effects of estrogen, progesterone, and ionized calcium on seizures"` → Retrieved Jacono & Robertson 1987 (PMID 3653063) full abstract showing FEWER seizures when estrogen was high and ionized Ca2+ was low.
