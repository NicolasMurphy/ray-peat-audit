---
type: claim
claim_id: CLM-0591
claim_tier: thesis
claim_type: clinical_outcome
biological_context: human_clinical
verification_status: verified
phenomenon_status: partially_confirmed
mechanism_status: confirmed
own_source_contradicts: "no"
own_source_contradiction_count: 0
evidence_scope: human_rct_or_regulator
confidence: high
timing_vs_field: citing_established
first_asserted_date: 1994–2007
date_precision: date_range
field_first_primary_year: 1974
field_consensus_year: 2006
citation_rollup: mixed
article_count: 1
cited_source_count: 2
articles:
  - "[[iron-dangers]]"
tags:
  - ray-peat-audit
  - claim
  - clinical_outcome
---

# CLM-0591: Iron regulation evolved as a central function of the immune system because bacteria and parasites require iron for survival and proliferation; consequently, supplemental or excess dietary iron increases susceptibility to and mortality from infectious diseases (such as malaria), whereas lower iron status or anemia increases resistance to infection.

## Summary
- **Proposed Mechanism:** Because bacteria, parasites, and other cells strictly require iron to survive and multiply, host iron sequestration restricts pathogen growth while supplemental or excess dietary iron feeds infection.
- **First Asserted:** `1994–2007` (date_range) — Earliest Wayback verified in iron-dangers (latest ref: 1994, copyright: 2006, Wayback: 2007-12-29).
- **Citation Status:** `mixed` (2 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `partially_confirmed` | **Mechanism Verdict:** `confirmed` | **Timing vs. Field:** `citing_established`
- **Own Cited Source Contradicts Claim:** `no` (`0` contradicting source(s))

## Verdict Analysis
### Phenomenon
The core biological principle—that vertebrate iron regulation evolved as a central pillar of innate immunity ('nutritional immunity') and that excess or untargeted iron can exacerbate severe infections such as malaria and bacterial sepsis—is robustly confirmed, whereas Peat's blanket generalization that anemia generally increases resistance to infection is overbroad and clinically misleading. Seminal work established host iron withholding as an antimicrobial defense ([Weinberg, 1974, Science](https://pubmed.ncbi.nlm.nih.gov/4596821/); [Ganz & Nemeth, 2024, Blood Cells Mol Dis](https://pubmed.ncbi.nlm.nih.gov/37391347/)). In African malaria-endemic populations, iron repletion in Somali nomads increased infectious reactivations including malaria, tuberculosis, and brucellosis (36 vs. 7 episodes; [Murray et al., 1978, Br Med J](https://pubmed.ncbi.nlm.nih.gov/361162/)), and the landmark Pemba, Zanzibar RCT (n = 24,076 children) was halted early because routine iron plus folic acid increased severe illness/hospitalization or death by 12% (p = 0.02) in a high-malaria setting lacking universal malaria management—especially harming **iron-replete** children ([Sazawal et al., 2006, Lancet](https://pubmed.ncbi.nlm.nih.gov/16413877/)). Crucially, however, a comprehensive Cochrane meta-analysis of 35 RCTs (31,955 children) clarified the boundary conditions: iron supplementation did **not** increase clinical malaria (RR 0.93) or death overall, slightly **reduced** clinical malaria where malaria prevention/management services were available (RR 0.91), and increased malaria incidence only where such services were absent (RR 1.16, 95% CI 1.02–1.31) ([Neuberger et al., 2016, Cochrane Database Syst Rev](https://pubmed.ncbi.nlm.nih.gov/26921618/)). Moreover, in non-malarious settings oral iron shows no consistent infectious harm, while chronic iron-deficiency anemia itself causes reversible immune impairments and delays infant motor development ([Oppenheimer, 2001, J Nutr](https://pubmed.ncbi.nlm.nih.gov/11160594/); [Olney et al., 2006, J Nutr](https://pubmed.ncbi.nlm.nih.gov/16920865/)). Note that Peat's two cited sources—Letendre 1985 (SRC-1028) and an unidentifiable '1960s WHO' study (SRC-1033)—were metadata-only/unretrievable, so this verdict rests on modern primary and Cochrane evidence.

### Proposed Mechanism
Peat's causal mechanism is solidly confirmed by modern molecular immunology. Almost all bacterial pathogens and *Plasmodium* parasites require iron for replication, and vertebrates evolved an acute, cytokine-driven iron-withholding system—the **IL-6–hepcidin–ferroportin axis**—which rapidly degrades the cellular iron exporter ferroportin during infection to trap iron inside macrophages and enterocytes, inducing protective hypoferremia ([Nemeth et al., 2004, J Clin Invest](https://pubmed.ncbi.nlm.nih.gov/15124018/); [Nemeth & Ganz, 2021, Int J Mol Sci](https://pubmed.ncbi.nlm.nih.gov/34204327/); [Ganz & Nemeth, 2024, Blood Cells Mol Dis](https://pubmed.ncbi.nlm.nih.gov/37391347/)). Experimental sepsis models further prove that genetic or iatrogenic iron overload generating circulating non-transferrin-bound iron (NTBI) drives 60–100% lethal sepsis across clinical *E. coli* isolates, an effect completely prevented by hepcidin agonists that abolish NTBI ([Stefanova et al., 2018, Infect Immun](https://pubmed.ncbi.nlm.nih.gov/29735522/)).

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `1974` | **Mainstream / Regulatory Consensus:** `2006`

Nutritional immunity and the iron-repletion/malaria hazard were established in primary literature during the 1970s ([Weinberg, 1974, Science](https://pubmed.ncbi.nlm.nih.gov/4596821/); [Murray et al., 1978, Br Med J](https://pubmed.ncbi.nlm.nih.gov/361162/))—two decades before Peat's 1994–2007 essay—and hepcidin's role plus the Pemba RCT ([Nemeth et al., 2004, J Clin Invest](https://pubmed.ncbi.nlm.nih.gov/15124018/); [Sazawal et al., 2006, Lancet](https://pubmed.ncbi.nlm.nih.gov/16413877/)) were published prior to Peat's earliest verified Wayback snapshot (December 2007). Peat was therefore synthesizing established nutritional-immunity biology rather than anticipating it.

### Verification Evidence (Primary Literature & Regulators)
- [Weinberg, 1974, Science](https://pubmed.ncbi.nlm.nih.gov/4596821/) (PMID:4596821, DOI:10.1126/science.184.4140.952) — `primary_literature` / `establishes_timeline`: Foundational Science review establishing host iron sequestration ('nutritional immunity') and pathogen iron requirement as a central defense against infectious disease.
- [Murray et al., 1978, Br Med J](https://pubmed.ncbi.nlm.nih.gov/361162/) (PMID:361162, DOI:10.1136/bmj.2.6145.1113) — `primary_literature` / `supports_phenomenon`: Controlled trial in 137 iron-deficient Somali nomads showing 36 infectious reactivations (malaria, brucellosis, TB) with iron repletion vs. 7 with placebo.
- [Oppenheimer, 2001, J Nutr](https://pubmed.ncbi.nlm.nih.gov/11160594/) (PMID:11160594, DOI:10.1093/jn/131.2.616S) — `primary_literature` / `qualifies_phenomenon`: Quantitative review confirming oral iron increased clinical malaria in 5/9 malarious-area studies, but caused no deleterious effects in non-malarious areas and noting iron deficiency impairs immune function.
- [Nemeth et al., 2004, J Clin Invest](https://pubmed.ncbi.nlm.nih.gov/15124018/) (PMID:15124018, DOI:10.1172/JCI20945) — `primary_literature` / `supports_mechanism`: Proved the IL-6-hepcidin axis mediates the hypoferremia of inflammation in humans and mice.
- [Sazawal et al., 2006, Lancet](https://pubmed.ncbi.nlm.nih.gov/16413877/) (PMID:16413877, DOI:10.1016/S0140-6736(06)67962-2) — `primary_literature` / `supports_phenomenon`: Landmark Pemba, Zanzibar RCT (n = 24,076 children) halted early after routine iron + folic acid increased hospitalization/death by 12% (p = 0.02) in a high-malaria setting, especially among iron-replete children.
- [Olney et al., 2006, J Nutr](https://pubmed.ncbi.nlm.nih.gov/16920865/) (PMID:16920865, DOI:10.1093/jn/136.9.2427) — `primary_literature` / `qualifies_phenomenon`: Zanzibar RCT showing iron-deficient anemic infants receiving iron achieved unassisted walking ~30 days sooner (p = 0.002), demonstrating real functional harm of untreated iron-deficiency anemia.
- [Neuberger et al., 2016, Cochrane Database Syst Rev](https://pubmed.ncbi.nlm.nih.gov/26921618/) (PMID:26921618, DOI:10.1002/14651858.CD006589.pub4) — `systematic_review_or_meta` / `qualifies_phenomenon`: Cochrane meta-analysis of 35 RCTs (31,955 children) showing iron does not increase clinical malaria (RR 0.93) or death when malaria services exist, while raising malaria (RR 1.16) only where services are absent.
- [Stefanova et al., 2018, Infect Immun](https://pubmed.ncbi.nlm.nih.gov/29735522/) (PMID:29735522, DOI:10.1128/IAI.00253-18) — `primary_literature` / `supports_mechanism`: Demonstrated iron overload / non-transferrin-bound iron (NTBI) causes 60-100% lethal E. coli sepsis in mice vs. 0% in wild-type controls, completely rescued by hepcidin agonist PR73.
- [Nemeth & Ganz, 2021, Int J Mol Sci](https://pubmed.ncbi.nlm.nih.gov/34204327/) (PMID:34204327, DOI:10.3390/ijms22126493) — `primary_literature` / `supports_mechanism`: Authoritative review of hepcidin-ferroportin control of systemic iron homeostasis and antimicrobial hypoferremia.
- [Ganz & Nemeth, 2024, Blood Cells Mol Dis](https://pubmed.ncbi.nlm.nih.gov/37391347/) (PMID:37391347, DOI:10.1016/j.bcmd.2023.102777) — `primary_literature` / `supports_phenomenon`: Evolutionary review confirming hypoferremia of inflammation is a conserved vertebrate innate immune defense against microbial iron acquisition.

## Peat's Cited Sources
- [[SRC-1033 - World (nd)]] (`explicitly_cited`, retrieval: `unretrievable`, fidelity: `unretrievable`, in [[iron-dangers]]) — No specific 1960s WHO document is cited or retrievable after PubMed and web searches; Peat appears to conflate later independent African iron-repletion/malaria studies (e.g., Masawe et al. 1974; Murray et al. 1978) with a '1960s WHO' study.
- [[SRC-1028 - Letendre (1985)]] (`explicitly_cited`, retrieval: `metadata_only`, fidelity: `unretrievable`, in [[iron-dangers]]) — Bibliographic record and DOI (10.1016/0968-0004(85)90159-8) verified via OpenAlex and scholarly web indices, but the 1985 Trends in Biochemical Sciences review is not indexed on PubMed and neither its abstract nor full text is openly retrievable; primary-text citation fidelity is therefore scored unretrievable under strict Rule 1.

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[iron-dangers]] (¶4, `explicitly_cited`)
> In the 1960s the World Health Organization found that when iron supplements were given to anemic people in Africa, there was a great increase in the death rate from infectious diseases, especially malaria. Around the same time, research began to show that the regulation of iron is a central function of the immune system, and that this seems to have evolved because iron is a basic requirement for the survival and growth of cells of all types, including bacteria, parasites, and cancer.
- *Local mechanism phrasing:* Because bacteria, parasites, and other cells strictly require iron to survive and multiply, host iron sequestration restricts pathogen growth while supplemental or excess dietary iron feeds infection.
- *Attribution note:* Explicitly cites World Health Organization (1960s) African iron-supplementation findings inline (absent from bottom references), while the role of iron in infection pathogenesis matches ref [16] (Letendre 1985, Trends in Biochemical Sci.).

### Adduced Evidence & Single-Study Citations Collapsed Under This Thesis
#### [[iron-dangers]] (¶7, `bibliography_inferred`)
> Excess iron's role in infectious diseases is now well established
- *Attribution note:* Backed by ref [16] (Letendre 1985).

#### [[iron-dangers]] (¶13, `vague_attribution`)
> In a study of the "malnourished" children of migrant fruit pickers in California, these children who were "seriously anemic" were actually more resistant to infectious diseases than were the "well nourished" middle class children in the same region.
- *Attribution note:* Refers to an unnamed California migrant-children study with no inline author/year or bottom bibliography match.

## Verification Search Log
- `pubmed_search.py`: `(Weinberg[au] AND "nutritional immunity" AND iron) OR (Murray[au] AND 1978[dp] AND iron AND infection) OR (Sazawal[au] AND 2006[dp] AND iron AND malaria) OR (Neuberger[au] AND 2016[dp] AND iron AND malaria) OR (Ganz[au] AND Nemeth[au] AND hepcidin AND infection)` → Retrieved Murray et al. 1978 (PMID 361162), Nemeth et al. 2004 (PMID 15124018), Stefanova et al. 2018 (PMID 29735522), Nemeth & Ganz 2021 (PMID 34204327), and Ganz & Nemeth 2024 (PMID 37391347).
- `pubmed_search.py`: `(Sazawal[au] AND 2006[dp] AND Pemba AND iron) OR (Neuberger[au] AND 2016[dp] AND iron AND malaria) OR (Oppenheimer[au] AND 2001[dp] AND iron AND infection) OR (Weinberg[au] AND 1974[dp] AND Science[ta] AND iron)` → Retrieved Weinberg 1974 (PMID 4596821), Oppenheimer 2001 (PMID 11160594), Sazawal et al. 2006 (PMID 16413877), Olney et al. 2006 (PMID 16920865), and Neuberger et al. 2016 Cochrane review (PMID 26921618).
