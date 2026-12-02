---
type: claim
claim_id: CLM-0267
claim_tier: thesis
claim_type: physiological
biological_context: mammalian_general
verification_status: unverified
phenomenon_status: null
mechanism_status: null
own_source_contradicts: unverified
own_source_contradiction_count: 0
evidence_scope: null
confidence: null
timing_vs_field: null
first_asserted_date: 2001–2006
date_precision: date_range
field_first_primary_year: null
field_consensus_year: null
citation_rollup: inferred_only
article_count: 1
cited_source_count: 2
articles:
  - "[[tryptophan-serotonin-aging]]"
tags:
  - ray-peat-audit
  - claim
  - physiological
---

# CLM-0267: Malnutrition—specifically protein deficiency—produces an inflammatory state of extreme serotonin dominance that diverts tryptophan away from its non-serotonergic physiological functions.

## Summary
- **Proposed Mechanism:** Protein deficiency shifts tryptophan metabolism heavily toward serotonin synthesis, depleting non-serotonergic tryptophan pathways.
- **First Asserted:** `2001–2006` (date_range) — Latest cited ref Oct 2001 (hard floor); Wayback first capture 2006-07-16 & ©2006 (hard ceiling).
- **Citation Status:** `inferred_only` (2 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `unverified` | **Mechanism Verdict:** `unverified` | **Timing vs. Field:** `unverified`
- **Own Cited Source Contradicts Claim:** `unverified` (`0` contradicting source(s))

## Peat's Cited Sources
- [[SRC-0136 - Miller (1977)]] (`bibliography_inferred`, retrieval: `metadata_only`, fidelity: `unretrievable`, in [[tryptophan-serotonin-aging]]) — No abstract or full text could be retrieved for Miller et al. (1977, PMID 922513) across PubMed, OpenAlex, and ScienceDirect; citation fidelity is therefore unretrievable. | No abstract or full text could be retrieved for Miller et al. (1977, PMID 922513) across PubMed, OpenAlex, and ScienceDirect (and Peat's own reference list provides only the title with no excerpt); citation fidelity is therefore unretrievable.
- [[SRC-0137 - Miller (1977)]] (`bibliography_inferred`, retrieval: `pending`, fidelity: `pending`, in [[tryptophan-serotonin-aging]])

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[tryptophan-serotonin-aging]] (¶10, `bibliography_inferred`)
> Malnutrition, and specifically protein deficiency, produces an inflammatory state that involves extreme serotonin dominance.
- *Attribution note:* Miller et al. (1977, refs 41 and 42) directly document elevated brain serotonin in developmentally protein-malnourished rats (though their titles do not address an inflammatory state).

### Adduced Evidence & Single-Study Citations Collapsed Under This Thesis
#### [[tryptophan-serotonin-aging]] (¶10, `bibliography_inferred`, collapsed from `CLM-0268`)
> Other functions of tryptophan are reduced, as more of it is turned into serotonin.
- *Local mechanism phrasing:* Diversion of tryptophan into serotonin synthesis reduces availability for other tryptophan functions.
- *Attribution note:* Miller et al. (1977, ref 41) directly addresses altered tryptophan utilization in brain and peripheral tissues during developmental protein malnutrition (title only; no abstract excerpt provided).
- *Collapse note:* Re-grained from CLM-0268: Verified mechanistic sub-step (Miller 1977: diversion of tryptophan into serotonin reducing non-serotonergic functions) supporting CLM-0267.

## Related Claims
- ← `upstream_of` [[CLM-0019 - early life stress malnutrition tryptophan adult serotonin dominance]] (Persistent serotonin dominance diverts tryptophan away from its non-serotonergic functions.)

## Verification Search Log
- `pubmed`: `Miller M[Author] AND Resnick O[Author] AND tryptophan` → Confirmed PMID 922513 has no abstract; retrieved related Worcester Foundation papers (Resnick et al. 1979, Miller et al. 1978, Miller et al. 1980) clarifying the albumin/NEFA free-Trp mechanism in 8% casein rats.
- `pubmed`: `(Badawy[Author] AND "Int J Tryptophan Res" AND "Kynurenine Pathway") OR (Schwarcz[Author] AND kynurenine AND "Nat Rev Neurosci") OR (Cervenka[Author] AND "Kynurenines" AND Science) OR (Lapin[Author] AND Oxenkrug[Author] AND 1969)` → Retrieved Badawy (2017), Badawy & Dougherty (2016), Badawy et al. (2023), Schwarcz et al. (2012), Cervenka et al. (2017), and Lapin & Oxenkrug (1969) establishing ~95% kynurenine stoichiometry and glucocorticoid/cytokine shunting away from serotonin.
- `pubmed`: `carcinoid AND tryptophan AND pellagra AND "serotonin" AND review` → Retrieved Baldini et al. (2027) PRISMA-ScR scoping review clarifying carcinoid tumor syndrome as the specific clinical context for serotonergic niacin depletion.
