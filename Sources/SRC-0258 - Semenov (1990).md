---
type: source
source_id: SRC-0258
first_author: Semenov
year: 1990
journal_or_venue: Ukrainskii biokhimicheskii zhurnal (1978)
source_type: journal_article
doi: null
pmid: 2087796
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/2087796/"
language: rus
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0258: Semenov (1990). [Effect of inflammatory mediators on respiration in rat liver mitochondria]. Ukrainskii biokhimicheskii zhurnal (1978).

## Bibliographic Metadata
- **Authors:** Semenov VL
- **Year:** `1990` | **Venue:** Ukrainskii biokhimicheskii zhurnal (1978)
- **Identifiers:** PMID `2087796` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/2087796/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** rus / Standard
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Semenov VL (1990, Ukr Biokhim Zh 62(6):93-97) injected inflammatory mediators intraperitoneally into rats 15 minutes prior to decapitation (histamine 0.5 mg, serotonin 0.5 mg, bradykinin 0.2 mg, andekalin 0.5 U per 100 g body weight) and measured liver mitochondrial respiration. Histamine modified coupled oxidation-phosphorylation similarly to oligomycin, and serotonin inhibited oxidation of NAD-dependent substrates while sensitizing succinate oxidation to uncouplers; however, the inflammatory kinin mediators bradykinin and andekalin stimulated mitochondrial respiration. Neither thyroid function, prolactin, nor bone metabolism was measured.

## Dependent Claims
- [[CLM-0001 - serotonin inhibits mitochondrial respiration atp]] (`bibliography_inferred`, fidelity: `pending`, in [[thyroid-insanities]])
- [[CLM-0011 - serotonin proinflammatory mediator promotes inflammation]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[thyroid-insanities]]) — Supports that pharmacological i.p. serotonin and histamine doses impair coupled/NAD-dependent liver mitochondrial respiration in rats, partially aligning with Peat's respiratory-metabolism framing, but provides no evidence on endogenous mast-cell/platelet release, TNF production, edema, asthma, urticaria, immunosuppression, alcohol GI injury, or shock.
- [[CLM-0624 - pufas mufas free fatty acids inflammatory mediators promot]] (`explicitly_cited`, fidelity: `extrapolates`, in [[osteoporosis-aging]]) — Shows acute IP histamine and serotonin inhibited rat liver mitochondrial oxidative phosphorylation/NAD-linked oxidation, but omits that the other two tested inflammatory mediators (bradykinin and andekalin) actually stimulated mitochondrial respiration, and the study tested neither thyroid function, prolactin, dietary fatty acids, nor bone loss.

## Raw Citations in Peat's Articles
- [[osteoporosis-aging]] (ref #66): Ukr Biokhim Zh. 1990 Nov-Dec;62(6):93-7. [Effect of inflammatory mediators on respiration in rat liver mitochondria]. Semenov VL.
- [[thyroid-insanities]] (ref #2): WMJ 1990 Nov-Dec;62(6):93-7. [Effect of inflammatory mediators on respiration in rat liver mitochondria]. Semenov VL.

## Retrieval Search Log
- `pubmed_search.py`: `PMID 2087796 (PubMed efetch)` → Verified English PubMed abstract of Russian/Ukrainian journal article.
- `pubmed_search.py`: `--pmids 2087796` → Retrieved complete English PubMed abstract for Semenov (1990).
