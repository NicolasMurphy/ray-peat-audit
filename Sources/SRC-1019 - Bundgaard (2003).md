---
type: source
source_id: SRC-1019
first_author: Bundgaard
year: 2003
journal_or_venue: Am J Physiol Heart Circ Physiol
source_type: journal_article
doi: 10.1152/ajpheart.00639.2002
pmid: 12446281
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/12446281/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1019: Bundgaard (2003). Epub 2002 Nov 21. Endotoxemia stimulates skeletal muscle Na+-K+-ATPase and raises blood lactate under aerobic conditions in humans. Am J Physiol Heart Circ Physiol.

## Bibliographic Metadata
- **Authors:** Bundgaard H, Kjeldsen K, Suarez Krabbe K, van Hall G, Simonsen L, Qvist J, Hansen CM, Moller K, Fonsmark L, Lav Madsen P, Klarlund Pedersen B
- **Year:** `2003` | **Venue:** Am J Physiol Heart Circ Physiol
- **Identifiers:** PMID `12446281` | DOI `10.1152/ajpheart.00639.2002` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/12446281/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Bundgaard H, Kjeldsen K, Suarez Krabbe K, van Hall G, Simonsen L et al. (2003, Am J Physiol Heart Circ Physiol 284(3):H1028-H1034) gave healthy human volunteers an IV endotoxin bolus vs placebo. Endotoxin raised plasma epinephrine (0.7 vs 0.3 nmol/L), lowered plasma K+ (3.3 vs 3.8 mmol/L) with leg K+ uptake (+8.7 mmol/leg), and raised plasma lactate (2.5 vs 0.9 mmol/L) with leg lactate release in the absence of hypoperfusion or hypoxia. Authors concluded aerobic lactate production was driven by epinephrine stimulation of skeletal muscle Na+-K+-ATPase activity.

## Dependent Claims
- [[CLM-0455 - pufa increase cell barrier permeability swelling ca death]] (`bibliography_inferred`, fidelity: `pending`, in [[bleeding-clotting-cancer]])
- [[CLM-0587 - endotoxin fasted exercise biophysical water uptake aerobic]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[lactate]]) — Directly supports the phenomenon that IV endotoxin elicits an epinephrine surge and raises aerobic blood lactate in healthy humans without hypoxia, but contradicts CLM-0587's mitochondrial-poisoning mechanism: Bundgaard et al. specifically attributed the aerobic glycolysis/lactate surge to catecholamine-driven acceleration of skeletal muscle Na+-K+-ATPase ATP turnover rather than mitochondrial respiratory poisoning.

## Raw Citations in Peat's Articles
- [[bleeding-clotting-cancer]] (ref #6): Am J Physiol Heart Circ Physiol. 2003 Mar;284(3):H1028-34. Epub 2002 Nov 21. Endotoxemia stimulates skeletal muscle Na+-K+-ATPase and raises blood lactate under aerobic conditions in humans. Bundgaard H, Kjeldsen K, Suarez Krabbe K, van Hall G, Simonsen L, Qvist J, Hansen CM, Moller K, Fonsmark L, Lav Madsen P, Klarlund Pedersen B.
- [[lactate]] (ref #9): Am J Physiol Heart Circ Physiol. 2003 Mar;284(3):H1028-34. Epub 2002 Nov 21. Endotoxemia stimulates skeletal muscle Na+-K+-ATPase and raises blood lactate under aerobic conditions in humans. Bundgaard H, Kjeldsen K, Suarez Krabbe K, van Hall G, Simonsen L, Qvist J, Hansen CM, Moller K, Fonsmark L, Lav Madsen P, Klarlund Pedersen B.

## Retrieval Search Log
- `pubmed_search.py`: `Bundgaard[Author] AND "Endotoxemia stimulates skeletal muscle" AND 2003[dp]` → Resolved to PMID 12446281 (DOI 10.1152/ajpheart.00639.2002) with complete abstract.
