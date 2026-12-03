---
type: source
source_id: SRC-0663
first_author: Gizard
year: 2006
journal_or_venue: Mol Cell Biol
source_type: journal_article
doi: 10.1128/MCB.00326-06
pmid: 17015480
pmcid: PMC1636875
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/17015480/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 3
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0663: Gizard (2006). TReP-132 Is a Novel Progesterone Receptor Coactivator Required for the Inhibition of Breast Cancer Cell Growth and Enhancement of Differentiation by Progesterone. Mol Cell Biol.

## Bibliographic Metadata
- **Authors:** Gizard F, Robillard R, Gross B, Barbier O, Revillion F, Peyrat JP, Torpier G, Hum DW, Staels B
- **Year:** `2006` | **Venue:** Mol Cell Biol
- **Identifiers:** PMID `17015480` | DOI `10.1128/MCB.00326-06` | PMCID `PMC1636875`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/17015480/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `3` article(s)

## Verified Source Findings
Gizard F, Robillard R, Gross B, Barbier O, Révillion F et al. (2006, Mol Cell Biol 26(20):7632-7644; PMID 17015480; PMCID PMC1636875). Shows TReP-132 coactivates progesterone-bound PR in T47D breast carcinoma cells to transactivate p21 and p27 promoters and inhibit pRB phosphorylation and G1/S progression. Explicitly notes in its opening sentences that progesterone is essential for mammary epithelial PROLIFERATION during pregnancy and induces a biphasic response in T47D cells (initial proliferative burst followed by growth arrest).

## Dependent Claims
- [[CLM-0514 - progesterone protects against cancer not carcinogenic]] (`bibliography_inferred`, fidelity: `pending`, in [[estrogen-progesterone-cancer]])
- [[CLM-0515 - progesterone antiproliferative antimitogenic breast densit]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[estrogen-progesterone-cancer]]) — Directly supports Peat's specific molecular citation in ru486 p51 that progesterone keeps pRB unphosphorylated and promotes differentiation via PR/TReP-132/p21/p27 in cultured T47D breast cancer cells, but Gizard et al. explicitly describe a biphasic proliferative burst prior to arrest and note progesterone's essential proliferative role during pregnancy, without addressing breast density or clinical cancer risk.
- [[CLM-0515 - progesterone antiproliferative antimitogenic breast densit]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[cancer-progesterone]]) — Directly supports Peat's specific molecular citation in ru486 p51 that progesterone keeps pRB unphosphorylated and promotes differentiation via PR/TReP-132/p21/p27 in cultured T47D breast cancer cells, but Gizard et al. explicitly describe a biphasic proliferative burst prior to arrest and note progesterone's essential proliferative role during pregnancy, without addressing breast density or clinical cancer risk.
- [[CLM-0515 - progesterone antiproliferative antimitogenic breast densit]] (`explicitly_cited`, fidelity: `extrapolates`, in [[ru486]]) — Directly supports Peat's specific molecular citation in ru486 p51 that progesterone keeps pRB unphosphorylated and promotes differentiation via PR/TReP-132/p21/p27 in cultured T47D breast cancer cells, but Gizard et al. explicitly describe a biphasic proliferative burst prior to arrest and note progesterone's essential proliferative role during pregnancy, without addressing breast density or clinical cancer risk.
- [[CLM-0919 - brca1 p53 knockout mouse models estrogen excess and proges]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[ru486]]) — Bibliography-inferred source supporting PR/p21/pRB growth-arrest pathways in T47D cells, but its opening premise explicitly affirms that progesterone drives physiological mammary epithelial proliferation during pregnancy and triggers an initial proliferative burst in T47D cells—contradicting Peat's solely antiproliferative framing of progesterone in mammary tissue.

## Raw Citations in Peat's Articles
- [[cancer-progesterone]] (ref #26): Mol Cell Biol. 2006 Oct;26(20):7632-44. TReP-132 Is a Novel Progesterone Receptor Coactivator Required for the Inhibition of Breast Cancer Cell Growth and Enhancement of Differentiation by Progesterone. Gizard F, Robillard R, Gross B, Barbier O, Revillion F, Peyrat JP, Torpier G, Hum DW, Staels B.
- [[estrogen-progesterone-cancer]] (ref #31): Mol Cell Biol. 2006 Oct;26(20):7632-44. TReP-132 Is a Novel Progesterone Receptor Coactivator Required for the Inhibition of Breast Cancer Cell Growth and Enhancement of Differentiation by Progesterone. Gizard F, Robillard R, Gross B, Barbier O, Revillion F, Peyrat JP, Torpier G, Hum DW, Staels B.
- [[ru486]] (ref #18): Mol Cell Biol. 2006 Oct;26(20):7632-44. TReP-132 is a novel progesterone receptor coactivator required for the inhibition of breast cancer cell growth and enhancement of differentiation by progesterone. Gizard F, Robillard R, Gross B, Barbier O, Revillion F, Peyrat JP, Torpier G, Hum DW, Staels B.

## Retrieval Search Log
- `pubmed_search.py`: `Gizard[au] AND TReP-132 AND 2006[dp]` → Resolved PMID 17015480, DOI, PMCID PMC1636875, and full abstract.
- `pubmed_search.py`: `--pmids 17015480` → Retrieved verified PubMed record and abstract for Gizard et al. (2006, Mol Cell Biol, PMID 17015480).
