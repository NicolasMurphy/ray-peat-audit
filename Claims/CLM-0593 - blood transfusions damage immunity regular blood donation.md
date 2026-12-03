---
type: claim
claim_id: CLM-0593
claim_tier: thesis
claim_type: clinical_outcome
biological_context: human_clinical
verification_status: verified
phenomenon_status: partially_confirmed
mechanism_status: partially_right
own_source_contradicts: "no"
own_source_contradiction_count: 0
evidence_scope: human_rct_or_regulator
confidence: high
timing_vs_field: citing_established
first_asserted_date: 1994–2007
date_precision: date_range
field_first_primary_year: 1981
field_consensus_year: 2011
citation_rollup: inferred_only
article_count: 1
cited_source_count: 1
articles:
  - "[[iron-dangers]]"
tags:
  - ray-peat-audit
  - claim
  - clinical_outcome
---

# CLM-0593: Blood transfusions impair immune function (suspected to be driven in part by excess iron), whereas people who regularly donate blood are often healthier than non-donors and healthier than before they began donating.

## Summary
- **Proposed Mechanism:** Excess iron introduced via transfusions contributes to immunosuppression, whereas regular phlebotomy/blood donation reduces tissue iron load.
- **First Asserted:** `1994–2007` (date_range) — Earliest Wayback verified in iron-dangers (latest ref: 1994, copyright: 2006, Wayback: 2007-12-29).
- **Citation Status:** `inferred_only` (1 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `partially_confirmed` | **Mechanism Verdict:** `partially_right` | **Timing vs. Field:** `citing_established`
- **Own Cited Source Contradicts Claim:** `no` (`0` contradicting source(s))

## Verdict Analysis
### Phenomenon
The first half of the claim—that allogeneic blood transfusions impair host immunity and raise infection risk—is well confirmed, whereas the second half—that regular blood donation causally makes donors healthier than non-donors and healthier than before donating—is refuted by modern epidemiology and randomized trial evidence. Allogeneic blood transfusion induces measurable laboratory and clinical immunomodulation (transfusion-related immunomodulation, TRIM; [Vamvakas & Blajchman, 2007, Blood Rev](https://pubmed.ncbi.nlm.nih.gov/17804128/)), consistent with Peat's cited surgical study in Crohn's disease ([Tartter et al., 1988, Am J Surg](https://pubmed.ncbi.nlm.nih.gov/3341537/)). Crucially, a landmark systematic review and meta-analysis of 18 randomized clinical trials (n=7,593) confirmed that restrictive vs liberal RBC transfusion strategies significantly reduced serious healthcare-associated infections (11.8% vs 16.9%; RR 0.82, 95% CI 0.72–0.95), even when leukocyte-reduced blood was used (RR 0.80) ([Rohde et al., 2014, JAMA](https://pubmed.ncbi.nlm.nih.gov/24691607/)). In contrast, although observational cohorts show lower morbidity and mortality among active blood donors than the general public, large-scale Scandinavian 'vein-to-vein' registries (SCANDAT) and methodological analyses demonstrate that this apparent advantage is driven by **selection bias and confounding ('the healthy donor effect')**—healthy individuals are screened into and remain in the donor pool—rather than blood donation improving health compared with pre-donation baselines ([Atsma & de Vegt, 2011, Transfusion](https://pubmed.ncbi.nlm.nih.gov/21790637/); [Edgren & Hjalgrim, 2019, Transfus Med](https://pubmed.ncbi.nlm.nih.gov/29148106/)). Directly testing iron-depletion phlebotomy in a multicenter randomized trial (FeAST, n=1,277 patients with peripheral arterial disease), regular phlebotomy every 6 months did **not** significantly reduce all-cause mortality (HR 0.85, 95% CI 0.67–1.08, p=0.17) or death plus myocardial infarction/stroke (HR 0.88, p=0.20) ([Zacharski et al., 2007, JAMA](https://pubmed.ncbi.nlm.nih.gov/17299195/)).

### Proposed Mechanism
Peat's proposed iron mechanism is partially right for transfusion-associated infections but wrong for blood-donor health. Classical TRIM is mediated primarily by allogeneic mononuclear leukocytes, leukocyte-derived soluble mediators, and circulating soluble HLA peptides ([Vamvakas & Blajchman, 2007, Blood Rev](https://pubmed.ncbi.nlm.nih.gov/17804128/)); however, a landmark prospective human study proved that transfusing older stored leukoreduced RBCs (40–42 days) produces extravascular hemolysis and circulating **non-transferrin-bound iron (NTBI)** (mean 3.2 uM) that strongly promotes bacterial pathogen proliferation (*E. coli*, r=0.94, p=0.002; [Hod et al., 2011, Blood](https://pubmed.ncbi.nlm.nih.gov/22021369/)), corroborating why restrictive transfusion lowers infection risk even after leukoreduction ([Rohde et al., 2014, JAMA](https://pubmed.ncbi.nlm.nih.gov/24691607/)). Conversely, the hypothesis that phlebotomy-mediated iron depletion improves cardiovascular mortality/survival ([Sullivan, 1981, Lancet](https://pubmed.ncbi.nlm.nih.gov/6112609/)) was not confirmed in the randomized FeAST trial ([Zacharski et al., 2007, JAMA](https://pubmed.ncbi.nlm.nih.gov/17299195/)), and donor health advantages are attributable to selection bias ([Atsma & de Vegt, 2011, Transfusion](https://pubmed.ncbi.nlm.nih.gov/21790637/)).

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `1981` | **Mainstream / Regulatory Consensus:** `2011`

Transfusion-associated postoperative infection risk ([Tartter et al., 1988, Am J Surg](https://pubmed.ncbi.nlm.nih.gov/3341537/)) and the iron-depletion hypothesis ([Sullivan, 1981, Lancet](https://pubmed.ncbi.nlm.nih.gov/6112609/); [Salonen et al., 1992, Circulation](https://pubmed.ncbi.nlm.nih.gov/1516192/)) were already established or circulating before Peat's 1994–2007 essay; subsequent landmark trials confirmed transfusion infection risk and a secondary NTBI mechanism ([Hod et al., 2011, Blood](https://pubmed.ncbi.nlm.nih.gov/22021369/); [Rohde et al., 2014, JAMA](https://pubmed.ncbi.nlm.nih.gov/24691607/)) while refuting causal phlebotomy/donor-health superiority ([Zacharski et al., 2007, JAMA](https://pubmed.ncbi.nlm.nih.gov/17299195/); [Atsma & de Vegt, 2011, Transfusion](https://pubmed.ncbi.nlm.nih.gov/21790637/)).

### Verification Evidence (Primary Literature & Regulators)
- [Sullivan, 1981, Lancet](https://pubmed.ncbi.nlm.nih.gov/6112609/) (PMID:6112609, DOI:10.1016/s0140-6736(81)92463-6) — `primary_literature` / `establishes_timeline`: Original proposal of the iron-heart-disease hypothesis suggesting regular phlebotomy as a test of iron-store depletion (referenced secondarily inside Peat's SRC-1030).
- [Tartter et al., 1988, Am J Surg](https://pubmed.ncbi.nlm.nih.gov/3341537/) (PMID:3341537, DOI:10.1016/s0002-9610(88)80256-3) — `primary_literature` / `supports_phenomenon`: Peat's cited paper (SRC-1030): prospective study of 169 Crohn's disease patients finding >1 unit RBC transfusion increased postoperative sepsis (26% vs 8%, p=0.0014) after confounder adjustment.
- [Salonen et al., 1992, Circulation](https://pubmed.ncbi.nlm.nih.gov/1516192/) (PMID:1516192, DOI:10.1161/01.cir.86.3.803) — `primary_literature` / `context`: Kuopio IHD study (n=1,931 Finnish men) referenced secondarily in SRC-1030 linking serum ferritin >=200 ug/L to 2.2-fold higher AMI risk.
- [Vamvakas & Blajchman, 2007, Blood Rev](https://pubmed.ncbi.nlm.nih.gov/17804128/) (PMID:17804128, DOI:10.1016/j.blre.2007.07.003) — `systematic_review_or_meta` / `supports_phenomenon`: Reviews transfusion-related immunomodulation (TRIM), identifying allogeneic leukocytes, WBC-derived soluble mediators, and soluble HLA peptides as primary mediators.
- [Zacharski et al., 2007, JAMA](https://pubmed.ncbi.nlm.nih.gov/17299195/) (PMID:17299195, DOI:10.1001/jama.297.6.603) — `primary_literature` / `refutes_phenomenon`: FeAST randomized clinical trial (n=1,277 PAD patients): phlebotomy iron reduction did not significantly reduce all-cause mortality (HR 0.85, p=0.17) or death/MI/stroke (HR 0.88, p=0.20).
- [Hod et al., 2011, Blood](https://pubmed.ncbi.nlm.nih.gov/22021369/) (PMID:22021369, DOI:10.1182/blood-2011-08-371849) — `primary_literature` / `supports_mechanism`: Prospective human volunteer study proving autologous transfusion of older stored RBCs produces extravascular hemolysis and circulating non-transferrin-bound iron (3.2 uM) that accelerates E. coli proliferation (r=0.94).
- [Atsma & de Vegt, 2011, Transfusion](https://pubmed.ncbi.nlm.nih.gov/21790637/) (PMID:21790637, DOI:10.1111/j.1537-2995.2011.03270.x) — `primary_literature` / `refutes_phenomenon`: Methodological analysis demonstrating the apparent superior health of blood donors reflects selection bias and confounding ('the healthy donor effect').
- [Rohde et al., 2014, JAMA](https://pubmed.ncbi.nlm.nih.gov/24691607/) (PMID:24691607, DOI:10.1001/jama.2014.2726) — `systematic_review_or_meta` / `supports_phenomenon`: Meta-analysis of 18 RCTs (n=7,593) confirming restrictive vs liberal RBC transfusion significantly reduces serious healthcare-associated infections (RR 0.82, even with leukoreduction RR 0.80).
- [Edgren & Hjalgrim, 2019, Transfus Med](https://pubmed.ncbi.nlm.nih.gov/29148106/) (PMID:29148106, DOI:10.1111/tme.12487) — `systematic_review_or_meta` / `qualifies_phenomenon`: Review of Scandinavian SCANDAT donor-recipient registry emphasizing strong selection biases confounding observational claims of donor health benefits.

## Peat's Cited Sources
- [[SRC-1030 - Tartter (1988)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `extrapolates`, in [[iron-dangers]]) — Tartter et al. (1988, PMID 3341537) supports that perioperative blood transfusions are independently associated with postoperative septic complications and immune suppression in Crohn's disease (26% vs 8%, p=0.0014), but does not test or implicate excess iron as the mechanism and does not examine blood donor health. The accompanying People magazine note on Salonen (1992) and Sullivan (1981) concerns baseline ferritin and myocardial infarction risk rather than transfusion immunity or causal health gains in blood donors.

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[iron-dangers]] (¶5, `bibliography_inferred`)
> For about 50 years, it has been known that blood transfusions damage immunity, and excess iron has been suspected to be one of the causes for this. People who regularly donate blood, on the other hand, have often been found to be healthier than non-donors, and healthier than they were before they began donating.
- *Local mechanism phrasing:* Excess iron introduced via transfusions contributes to immunosuppression, whereas regular phlebotomy/blood donation reduces tissue iron load.
- *Attribution note:* Transfusion-induced immune impairment matches ref [25] ('Transfusions: Amer. J. of Surgery 155, p. 43, 1988.'); the claim regarding improved health in regular blood donors is vaguely attributed ('have often been found') with no bibliography match.

## Verification Search Log
- `pubmed_search.py`: `(Vamvakas[Author] AND Blajchman[Author] AND "transfusion-related immunomodulation") OR (Rohde[Author] AND transfusion AND infection AND 2014[dp])` → Retrieved Vamvakas & Blajchman (2007, PMID 17804128) and Rohde et al. (2014, JAMA meta-analysis, PMID 24691607).
- `pubmed_search.py`: `Hod[Author] AND transfusion AND "non-transferrin-bound iron" AND (2010[dp] OR 2011[dp])` → Retrieved Hod et al. (2011, Blood, PMID 22021369) linking older stored RBC transfusion to NTBI and enhanced bacterial proliferation.
- `pubmed_search.py`: `(Zacharski[Author] AND phlebotomy AND 2007[dp]) OR (Atsma[Author] AND "healthy donor effect") OR (Edgren[Author] AND "blood donors" AND mortality)` → Retrieved Zacharski et al. (2007, JAMA FeAST RCT, PMID 17299195), Atsma & de Vegt (2011, PMID 21790637), and Edgren & Hjalgrim (2019, PMID 29148106).
