---
type: source
source_id: SRC-0635
first_author: Brosnan
year: 2008
journal_or_venue: American journal of hypertension
source_type: journal_article
doi: 10.1038/ajh.2008.41
pmid: 18437120
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/18437120/"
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

# SRC-0635: Brosnan (2008). Hepatic effects of a fructose diet in the stroke-prone spontaneously hypertensive rat. American journal of hypertension.

## Bibliographic Metadata
- **Authors:** Brosnan MJ, Carkner RD
- **Year:** `2008` | **Venue:** American journal of hypertension
- **Identifiers:** PMID `18437120` | DOI `10.1038/ajh.2008.41` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/18437120/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Brosnan MJ, Carkner RD (2008, Am J Hypertens 21(6):708-714; PMID 18437120). Feeding SHRSP and WKY rats 60% fructose for 2 weeks caused profound glucose intolerance and marked hypertriglyceridemia (with elevated serum oleate and reduced linoleate) without elevating blood pressure or hepatic JNK/NF-kB. Hepatic SOD isoforms were upregulated (called a possible 'early protective mechanism'), while authors concluded increased hepatic triglyceride secretion drives early metabolic syndrome pathogenesis.

## Dependent Claims
- [[CLM-0496 - fructose oxidizes redox ethanol antioxidant endotoxin]] (`explicitly_cited`, fidelity: `extrapolates`, in [[sugar-issues]]) — Verbatim quote ('may constitute an early protective mechanism' regarding hepatic SOD upregulation) is accurate, but Peat cherry-picks this compensatory antioxidant response while omitting that the 60% fructose diet caused profound glucose intolerance, marked hypertriglyceridemia, and early metabolic syndrome pathogenesis.
- [[CLM-0502 - fructose sucrose raise thermogenesis less fattening]] (`explicitly_cited`, fidelity: `misrepresents`, in [[sugar-issues]]) — DB head record Brosnan & Carkner (2008, PMID 18437120) found 60% fructose induced glucose intolerance and hypertriglyceridemia in rats (merged via concatenation). Peat's actual inline-cited study in ref_index 5—Brundin & Wahren (1993, PMID 8476028)—did observe increased arterial blood temperature and greater CO2 production (RER 0.97 vs 0.86) after 75 g fructose, but Peat misrepresents the thermogenic/O2-consumption outcome by presenting it as 'greater oxygen consumption' when total O2 rise was only 9.5% vs 8.8% and the 2-h thermic effect difference (5.0% vs 3.7%) was NOT statistically significant, while omitting that fructose raised arterial lactate and lowered arterial pH (with CO2 exhalation attributed to extrasplanchnic lactate oxidation).

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #5): Am J Hypertens. 2008 Jun;21(6):708-14. Hepatic effects of a fructose diet in the stroke-prone spontaneously hypertensive rat. Brosnan MJ, Carkner RD.Am J Physiol. 1993 Apr;264(4 Pt 1):E504-13. Whole body and splanchnic oxygen consumption and blood flow after oral ingestion of fructose or glucose. Brundin T, Wahren J. "Compared with glucose, fructose ingestion is accompanied by a more marked rise in CO2 production, possibly reflecting an increased extrasplanchnic oxidation of lactate and an accumulation of heat in the body."Arkansas Academy of Science Proceedings, Vol. 19, 1965, 59- . Effects of saturated and unsaturated long chain fatty acids fed with and without essential fatty acid on various components of lipid and carbohydrate metabolism.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 18437120` → Retrieved PubMed metadata, DOI, and abstract for DB head record Brosnan & Carkner (2008).
- `pubmed_search.py`: `Brundin[au] AND Wahren[au] AND 1993[dp] AND E504[pg]` → Resolved Peat's inline-cited paper in concatenated ref_index 5: Brundin & Wahren (1993, PMID 8476028) and retrieved full abstract.
- `pubmed_search.py`: `--pmids 18437120` → Retrieved verified PubMed record and abstract for Brosnan & Carkner (2008, Am J Hypertens, PMID 18437120).
