---
type: claim
claim_id: CLM-0345
claim_tier: thesis
claim_type: mechanistic
biological_context: mammalian_general
verification_status: verified
phenomenon_status: partially_confirmed
mechanism_status: none_proposed
own_source_contradicts: contradicts_phenomenon
own_source_contradiction_count: 1
evidence_scope: animal_in_vivo
confidence: high
timing_vs_field: citing_established
first_asserted_date: 2001–2006
date_precision: date_range
field_first_primary_year: 1990
field_consensus_year: 2012
citation_rollup: inferred_only
article_count: 1
cited_source_count: 4
articles:
  - "[[tryptophan-serotonin-aging]]"
tags:
  - ray-peat-audit
  - claim
  - mechanistic
---

# CLM-0345: Serotonin liberates free fatty acids from tissues, especially polyunsaturated fatty acids (PUFAs).

## Summary
- **Proposed Mechanism:** _None proposed_
- **First Asserted:** `2001–2006` (date_range) — Latest cited ref Oct 2001 (hard floor); Wayback first capture 2006-07-16 & ©2006 (hard ceiling).
- **Citation Status:** `inferred_only` (4 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `partially_confirmed` | **Mechanism Verdict:** `none_proposed` | **Timing vs. Field:** `citing_established`
- **Own Cited Source Contradicts Claim:** `contradicts_phenomenon` (`1` contradicting source(s)) — [SRC-0133] Martínez-Conde et al. (1984, PMID 6484281) directly contradicts Peat's phenomenon claim that serotonin liberates free fatty acids (especially PUFAs) from adipose tissue: in rat adipocytes treated with 10^-6 M serotonin, extracellular FFA concentration DECREASED relative to controls and the FFA fraction was enriched in sn-1+3 fatty acids rather than sn-2 linoleic acid.

## Verdict Analysis
### Phenomenon
Modern mammalian physiology confirms two distinct, real actions of serotonin on fatty acid release, but Peat conflates them into a single overstated generalization and contradicts one of his own cited adipocyte studies. First, in neurons and astroglia, serotonin acting via 5-HT2A/2C receptors genuinely activates phospholipase A2 (PLA2) to selectively cleave sn-2 **polyunsaturated fatty acids**—specifically arachidonic acid and DHA—from membrane phospholipids both in vitro and in awake rat brain ([Felder et al., 1990, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/2315313/); [Garcia & Kim, 1997, Brain Res](https://pubmed.ncbi.nlm.nih.gov/9369299/); [Qu et al., 2003, Neuropsychopharmacology](https://pubmed.ncbi.nlm.nih.gov/12589377/)). Second, in adipose tissue, landmark mouse genetics subsequently proved that fasting-induced gut-derived peripheral serotonin signals via adipocyte **Htr2b** receptors to activate hormone-sensitive lipase (HSL) and promote systemic lipolysis (FFA release) ([Sumara et al., 2012, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/23085101/)), while peripheral serotonin also blunts brown-adipose thermogenesis ([Crane et al., 2015, Nat Med](https://pubmed.ncbi.nlm.nih.gov/25485911/)). However, three caveats keep the verdict at `partially_confirmed`: (1) selective AA/DHA release via 5-HT2A/PLA2 is a local membrane-phospholipid second-messenger process rather than preferential PUFA liberation from bulk adipose triglycerides; (2) direct in vivo human confirmation of serotonin-driven adipose FFA liberation remains sparse; and (3) among Peat's own bibliography sources, Rath & Kujalova (1975, SRC-0144) is unretrievable, Yoshimura et al. ([1969, Jpn J Physiol](https://pubmed.ncbi.nlm.nih.gov/4308179/)) saw no FFA release from brown or epididymal fat with serotonin alone unless theophylline was added, and Martínez-Conde et al. ([1984, Rev Esp Fisiol](https://pubmed.ncbi.nlm.nih.gov/6484281/)) directly contradicted Peat by observing a **decrease** in extracellular FFA concentration in serotonin-treated rat adipocytes alongside enrichment of sn-1+3 (not sn-2 linoleic) fatty acids in the FFA fraction.

### Proposed Mechanism
Peat did not state a specific molecular mechanism in this claim (`proposed_mechanism` is null). Established primary research shows two distinct receptor-coupled mechanisms: (1) Gq-coupled **5-HT2A/2C receptor** activation of cytosolic/Ca2+-dependent **PLA2** (and PLC) selectively hydrolyzing sn-2 arachidonic acid and DHA from neural/glial membrane phospholipids ([Felder et al., 1990, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/2315313/); [Garcia & Kim, 1997, Brain Res](https://pubmed.ncbi.nlm.nih.gov/9369299/); [Qu et al., 2003, Neuropsychopharmacology](https://pubmed.ncbi.nlm.nih.gov/12589377/)); and (2) peripheral gut-derived serotonin signaling through adipocyte **Htr2b** receptors to stimulate phosphorylation and activity of **hormone-sensitive lipase (HSL)** during fasting ([Sumara et al., 2012, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/23085101/)).

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `1990` | **Mainstream / Regulatory Consensus:** `2012`

Peat's 2001–2006 assertion directly synthesized his 1969–1997 bibliography—especially 5-HT2A-coupled astroglial AA/DHA mobilization ([Felder et al., 1990, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/2315313/); [Garcia & Kim, 1997, Brain Res](https://pubmed.ncbi.nlm.nih.gov/9369299/)) and early in vitro adipocyte studies ([Yoshimura et al., 1969, Jpn J Physiol](https://pubmed.ncbi.nlm.nih.gov/4308179/); [Martínez-Conde et al., 1984, Rev Esp Fisiol](https://pubmed.ncbi.nlm.nih.gov/6484281/)). Notably, while neural 5-HT2A/PLA2 PUFA release was already well established before Peat wrote, conclusive in vivo proof of gut-derived peripheral serotonin stimulating mammalian adipocyte lipolysis via Htr2b/HSL arrived later ([Sumara et al., 2012, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/23085101/)).

### Verification Evidence (Primary Literature & Regulators)
- [Yoshimura et al., 1969, Jpn J Physiol](https://pubmed.ncbi.nlm.nih.gov/4308179/) (PMID:4308179, DOI:10.2170/jjphysiol.19.176) — `primary_literature` / `qualifies_phenomenon`: Rat adipose explants: serotonin alone failed to release FFAs from brown or epididymal fat, requiring phosphodiesterase inhibition (theophylline) for robust FFA release.
- [Martínez-Conde et al., 1984, Rev Esp Fisiol](https://pubmed.ncbi.nlm.nih.gov/6484281/) (PMID:6484281) — `primary_literature` / `refutes_phenomenon`: Peat's own cited adipocyte study: serotonin DECREASED extracellular FFA concentrations vs controls and enriched FFAs in sn-1+3 rather than sn-2 linoleic acid.
- [Felder et al., 1990, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/2315313/) (PMID:2315313, DOI:10.1073/pnas.87.6.2187) — `primary_literature` / `supports_phenomenon`: Landmark demonstration that serotonin activates PLA2 via 5-HT2 receptors to release membrane arachidonic acid in hippocampal and cortical neurons.
- [Garcia & Kim, 1997, Brain Res](https://pubmed.ncbi.nlm.nih.gov/9369299/) (PMID:9369299, DOI:10.1016/s0006-8993(97)00583-0) — `primary_literature` / `supports_phenomenon`: Demonstrated 5-HT2A receptor stimulation mobilizes free arachidonate and DHA via PLC/PLA2 in rat C6 glioma cells.
- [Qu et al., 2003, Neuropsychopharmacology](https://pubmed.ncbi.nlm.nih.gov/12589377/) (PMID:12589377, DOI:10.1038/sj.npp.1300022) — `primary_literature` / `supports_phenomenon`: Awake-rat brain imaging proving 5-HT2A/2C agonist DOI increases brain PLA2-mediated arachidonic acid release ~60% in vivo, blocked by mianserin.
- [Sumara et al., 2012, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/23085101/) (PMID:23085101, DOI:10.1016/j.cmet.2012.09.014) — `primary_literature` / `supports_phenomenon`: Landmark genetic study proving fasting-induced gut-derived serotonin signals through adipocyte Htr2b receptors to activate HSL and drive systemic lipolysis in mice.
- [Crane et al., 2015, Nat Med](https://pubmed.ncbi.nlm.nih.gov/25485911/) (PMID:25485911, DOI:10.1038/nm.3766) — `primary_literature` / `context`: Demonstrated peripheral serotonin suppresses brown/beige adipose UCP1 thermogenesis and Tph1 inhibition protects against diet-induced obesity.

## Peat's Cited Sources
- [[SRC-0168 - Yoshimura (1969)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `extrapolates`, in [[tryptophan-serotonin-aging]]) — Supports serotonin-stimulated adipose FFA release only when cAMP breakdown is pharmacologically blocked by theophylline in vitro; serotonin alone had no lipolytic effect on brown or epididymal fat, and the paper did not measure PUFA versus saturated fatty acid selectivity.
- [[SRC-0144 - Rath (1975)]] (`bibliography_inferred`, retrieval: `metadata_only`, fidelity: `unretrievable`, in [[tryptophan-serotonin-aging]]) — Only MEDLINE metadata and MeSH terms (PMID 1156892) exist online; neither the printed English abstract nor the Czech full text of Rath & Kujalova (1975) could be retrieved after searching PubMed, OpenAlex, Medvik, and web archives, so neither lipolytic direction nor PUFA selectivity can be verified from this source.
- [[SRC-0133 - Mart (1984)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `contradicts/phenomenon`, in [[tryptophan-serotonin-aging]]) — Directly contradicts Peat's claim that serotonin liberates free fatty acids—especially PUFAs—from adipose tissue: Martínez-Conde et al. (1984) explicitly observed a DECREASE in extracellular FFA concentration in the presence of serotonin compared with controls (consistent with re-esterification cycling) and found the FFA fraction enriched in sn-1+3 fatty acids rather than sn-2 linoleic acid.
- [[SRC-0113 - Garcia (1997)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `extrapolates`, in [[tryptophan-serotonin-aging]]) — Directly supports 5-HT2A-coupled PLA2 mobilization of membrane-phospholipid arachidonate and DHA in rat C6 glioma cells in vitro; however, cells were prelabeled only with AA and DHA (not saturated fatty acids) and studied as astroglial-to-neuronal signaling rather than systemic adipose lipolysis.

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[tryptophan-serotonin-aging]] (¶35, `bibliography_inferred`)
> Serotonin liberates free fatty acids from the tissues, especially the polyunsaturated fats
- *Attribution note:* Directly supported by Garcia and Kim (1997, ref 17: 5-HT2A stimulation mobilizes arachidonate and DHA as free fatty acids in rat glioma cells), Martinez-Conde et al. (1984, ref 38: lipolytic effect of serotonin in rat adipocytes including linoleic acid), Rath and Kujalova (1975, ref 49: serotonin releases FFAs from human and rat adipose tissue), and Yoshimura et al. (1969, ref 73: lipolytic action of serotonin in brown adipose tissue).

## Related Claims
- `upstream_of` → [[CLM-0002 - free fatty acids pufas increase brain tryptophan serotonin]] (Free fatty acids liberated by serotonin displace tryptophan from albumin and increase brain serotonin synthesis.)
- `upstream_of` → [[CLM-0346 - pufas liberate serotonin from platelets and cells]] (Serotonin liberates PUFAs from tissues, and PUFAs in turn liberate serotonin from platelets in a positive feedback loop.)

## Verification Search Log
- `pubmed_search.py`: `(Sumara G[au] AND serotonin AND lipolysis AND 2012[dp]) OR (Crane JD[au] AND serotonin AND adipose AND 2015[dp]) OR (Felder CC[au] AND "5-HT2" AND "arachidonic acid" AND 1990[dp]) OR (Qu Y[au] AND "5-HT2A" AND "arachidonic acid" AND 2003[dp])` → Retrieved Sumara et al. 2012 Cell Metab (PMID 23085101), Crane et al. 2015 Nat Med (PMID 25485911), Felder et al. 1990 PNAS (PMID 2315313), and Qu et al. 2003 (PMID 12589377).
- `pubmed_search.py`: `--pmids 9369299,6484281,4308179` → Audited Peat's own cited sources Garcia & Kim 1997 (PMID 9369299), Martínez-Conde 1984 (PMID 6484281), and Yoshimura 1969 (PMID 4308179, abstract retrieved via OpenAlex).
