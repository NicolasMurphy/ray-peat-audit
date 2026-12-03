---
type: claim
claim_id: CLM-0791
claim_tier: thesis
claim_type: pharmacological
biological_context: human_clinical
verification_status: verified
phenomenon_status: confirmed
mechanism_status: none_proposed
own_source_contradicts: "no"
own_source_contradiction_count: 0
evidence_scope: human_rct_or_regulator
confidence: high
timing_vs_field: citing_established
first_asserted_date: 2013–2015
date_precision: date_range
field_first_primary_year: 2002
field_consensus_year: 2011
citation_rollup: always_cited
article_count: 1
cited_source_count: 1
articles:
  - "[[heart-hormones]]"
tags:
  - ray-peat-audit
  - claim
  - pharmacological
---

# CLM-0791: Drugs that increase serotonin's effects can provoke cardiac arrhythmias (including QT prolongation, Torsade de Pointes, and coronary vasospasm).

## Summary
- **Proposed Mechanism:** _None proposed_
- **First Asserted:** `2013–2015` (date_range) — Earliest Wayback verified in heart-hormones (latest ref: 2013, copyright: 2006, Wayback: 2015-09-18).
- **Citation Status:** `always_cited` (1 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `confirmed` | **Mechanism Verdict:** `none_proposed` | **Timing vs. Field:** `citing_established`
- **Own Cited Source Contradicts Claim:** `no` (`0` contradicting source(s))

## Verdict Analysis
### Phenomenon
Clinical pharmacology, regulatory safety communications, and meta-analyses confirm that several drugs enhancing serotonergic activity can provoke cardiac arrhythmias, QTc prolongation, Torsade de Pointes, or coronary vasospasm. Among SSRIs, a meta-analysis of 16 prospective controlled studies (n=4,292) found a significant dose-dependent QTc increase (+6.10 ms vs. placebo, P<0.001) most pronounced with citalopram ([Beach et al., 2014, J Clin Psychiatry](https://pubmed.ncbi.nlm.nih.gov/24922496/)), a cross-sectional EHR study of 38,397 patients confirmed dose-dependent QTc prolongation for citalopram and escitalopram ([Castro et al., 2013, BMJ](https://pubmed.ncbi.nlm.nih.gov/23360890/)), and the FDA issued 2011–2012 Drug Safety Communications capping citalopram at 40 mg/day (20 mg/day in older/hepatic/CYP2C19-poor-metabolizer patients) due to QT prolongation and Torsade de Pointes risk ([U.S. FDA, 2012, Drug Safety Communication](https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-revised-recommendations-celexa-citalopram-hydrobromide-related); [Funk & Bostwick, 2013, Ann Pharmacother](https://pubmed.ncbi.nlm.nih.gov/24259697/)). Similarly, 5-HT1B/1D agonists (triptans) can trigger coronary artery vasoconstriction/vasospasm, myocardial ischemia, and occasional ventricular arrhythmias ([Stillman et al., 2013, Headache](https://pubmed.ncbi.nlm.nih.gov/23216298/)), although observational population studies indicate absolute ischemic risk in screened migraineurs without CVD is low ([Roberto et al., 2015, Cephalalgia](https://pubmed.ncbi.nlm.nih.gov/25246519/)). Among gastrointestinal serotonergic agents, the nonselective 5-HT4 agonists cisapride and tegaserod were withdrawn or restricted due to QT prolongation/Torsade de Pointes and ischemic cardiovascular events, respectively ([Tack et al., 2012, Aliment Pharmacol Ther](https://pubmed.ncbi.nlm.nih.gov/22356640/)). Crucially, however, QTc prolongation is drug-specific rather than a uniform effect of elevated serotonin: paroxetine, sertraline, fluvoxamine, and selective 5-HT4 agonists (prucalopride) show minimal or absent clinical QTc prolongation at standard doses ([Funk & Bostwick, 2013, Ann Pharmacother](https://pubmed.ncbi.nlm.nih.gov/24259697/); [Tack et al., 2012, Aliment Pharmacol Ther](https://pubmed.ncbi.nlm.nih.gov/22356640/)).

### Proposed Mechanism
Peat did not specify a molecular mechanism in this claim (`proposed_mechanism: null`). Established cardiac pharmacology shows that two distinct mechanisms underlie these events: coronary vasospasm from triptans and tegaserod is directly mediated by vascular 5-HT1B/5-HT1 receptor agonism ([Stillman et al., 2013, Headache](https://pubmed.ncbi.nlm.nih.gov/23216298/); [Tack et al., 2012, Aliment Pharmacol Ther](https://pubmed.ncbi.nlm.nih.gov/22356640/)), whereas QTc prolongation and Torsade de Pointes with citalopram and cisapride result predominantly from direct **off-target blockade of cardiac hERG ($I_{Kr}$) potassium channels** rather than serotonin-receptor activation per se ([Witchel et al., 2002, FEBS Lett](https://pubmed.ncbi.nlm.nih.gov/11852052/); [Tack et al., 2012, Aliment Pharmacol Ther](https://pubmed.ncbi.nlm.nih.gov/22356640/)).

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `2002` | **Mainstream / Regulatory Consensus:** `2011`

Peat's 2013–2015 essay (Wayback 2015-09-18) explicitly summarizes established regulatory and clinical warnings already issued in 2011–2013—including the FDA's 2011–2012 citalopram QT Drug Safety Communications ([U.S. FDA, 2012, Drug Safety Communication](https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-revised-recommendations-celexa-citalopram-hydrobromide-related)), systematic safety reviews of 5-HT4 agonists ([Tack et al., 2012, Aliment Pharmacol Ther](https://pubmed.ncbi.nlm.nih.gov/22356640/)), and Stillman et al.'s 2013 review directly cited by Peat ([Stillman et al., 2013, Headache](https://pubmed.ncbi.nlm.nih.gov/23216298/)).

### Verification Evidence (Primary Literature & Regulators)
- [Witchel et al., 2002, FEBS Lett](https://pubmed.ncbi.nlm.nih.gov/11852052/) (PMID:11852052, DOI:10.1016/s0014-5793(01)03320-8) — `primary_literature` / `supports_mechanism`: Patch-clamp proof that citalopram directly blocks cardiac hERG K+ channels (IC50 3.97 uM), explaining dose-dependent QT prolongation independently of serotonin reuptake.
- [Tack et al., 2012, Aliment Pharmacol Ther](https://pubmed.ncbi.nlm.nih.gov/22356640/) (PMID:22356640, DOI:10.1111/j.1365-2036.2012.05011.x) — `systematic_review_or_meta` / `supports_phenomenon`: Systematic review showing cisapride QT prolongation (via hERG) and tegaserod ischemia (via 5-HT1 affinity), while highly selective 5-HT4 agonists lack these cardiac liabilities.
- [U.S. FDA, 2012, Drug Safety Communication](https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-revised-recommendations-celexa-citalopram-hydrobromide-related) — `regulator_document` / `establishes_timeline`: Revised March 2012 FDA Drug Safety Communication (updating August 2011 warning) capping citalopram doses at 40 mg/d (20 mg/d in high-risk groups) due to QT prolongation and Torsade de Pointes.
- [Stillman et al., 2013, Headache](https://pubmed.ncbi.nlm.nih.gov/23216298/) (PMID:23216298, DOI:10.1111/j.1526-4610.2012.02299.x) — `primary_literature` / `supports_phenomenon`: Peat's cited clinical review warning of QTc prolongation, Torsade de Pointes, and coronary vasospasm/ischemia with triptans, SSRIs, SNRIs, and other headache drugs.
- [Castro et al., 2013, BMJ](https://pubmed.ncbi.nlm.nih.gov/23360890/) (PMID:23360890, DOI:10.1136/bmj.f288) — `primary_literature` / `supports_phenomenon`: EHR analysis of 38,397 patients confirming dose-response QTc prolongation with citalopram and escitalopram (and amitriptyline), but not other SSRIs tested.
- [Funk & Bostwick, 2013, Ann Pharmacother](https://pubmed.ncbi.nlm.nih.gov/24259697/) (PMID:24259697, DOI:10.1177/1060028013501994) — `primary_literature` / `qualifies_phenomenon`: Comparative review showing clinically meaningful QTc risk with citalopram and possibly escitalopram, versus low/absent risk with paroxetine, sertraline, fluoxetine, and fluvoxamine at standard doses.
- [Beach et al., 2014, J Clin Psychiatry](https://pubmed.ncbi.nlm.nih.gov/24922496/) (PMID:24922496, DOI:10.4088/JCP.13r08672) — `systematic_review_or_meta` / `supports_phenomenon`: Meta-analysis of 16 prospective studies (n=4,292) confirming modest dose-dependent SSRI QTc prolongation (+6.10 ms vs placebo, largest for citalopram).
- [Roberto et al., 2015, Cephalalgia](https://pubmed.ncbi.nlm.nih.gov/25246519/) (PMID:25246519, DOI:10.1177/0333102414550416) — `systematic_review_or_meta` / `qualifies_phenomenon`: Systematic review of observational studies finding no strong population-level CV risk elevation from intense triptan use (OR 0.86) vs elevated ischemic risk for ergotamines (OR 2.28).

## Peat's Cited Sources
- [[SRC-2177 - Stillman (2013)]] (`explicitly_cited`, retrieval: `abstract_only`, fidelity: `supports`, in [[heart-hormones]]) — Directly supports Peat's statement that recent clinical warnings have highlighted cardiac arrhythmias, QTc prolongation, Torsade de Pointes, and coronary vasospasm associated with serotonergic drugs (triptans, SSRIs, SNRIs) at conventional doses.

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[heart-hormones]] (¶29, `explicitly_cited`)
> There have been several recent warnings about the production of arrhythmia by drugs that increase serotonin's effects (e.g., Stillman, et al., 2013).
- *Attribution note:* Explicitly cites Stillman et al. 2013 (ref 40, QTc prolongation, Torsade de Pointes, coronary vasospasm, and arrhythmias from headache/serotonergic drugs).

## Verification Search Log
- `pubmed_search.py`: `(Castro VM[au] AND citalopram AND QT AND BMJ[ta] AND 2013[dp]) OR (Beach SR[au] AND SSRIs AND QTc AND meta-analysis) OR (Roberto G[au] AND triptans AND cardiovascular AND 2015[dp]) OR (cisapride AND "QT prolongation" AND hERG AND Review[pt])` → Retrieved Beach 2014 (PMID 24922496), Castro 2013 BMJ (PMID 23360890), Roberto 2015 (PMID 25246519), and Tack 2012 (PMID 22356640).
- `pubmed_search.py`: `(Funk KA[au] AND citalopram AND "QT" AND FDA) OR (Witchel HJ[au] AND citalopram AND HERG AND 2002[dp])` → Retrieved Funk & Bostwick 2013 (PMID 24259697) and Witchel 2002 FEBS Lett (PMID 11852052).
- `search_web`: `site:fda.gov "citalopram" "QT" "Drug Safety Communication" 2011 OR 2012` → Verified August 2011 and revised March 2012 FDA Drug Safety Communications capping citalopram doses due to QT prolongation and Torsade de Pointes.
