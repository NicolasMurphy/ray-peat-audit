---
type: claim
claim_id: CLM-0476
claim_tier: thesis
claim_type: mechanistic
biological_context: mammalian_general
verification_status: verified
phenomenon_status: partially_confirmed
mechanism_status: partially_right
own_source_contradicts: "no"
own_source_contradiction_count: 0
evidence_scope: animal_in_vivo
confidence: high
timing_vs_field: citing_established
first_asserted_date: 2012–2013
date_precision: date_range
field_first_primary_year: 2002
field_consensus_year: 2010
citation_rollup: inferred_only
article_count: 1
cited_source_count: 4
articles:
  - "[[cancer-disorder-energy]]"
tags:
  - ray-peat-audit
  - claim
  - mechanistic
---

# CLM-0476: Tissue injury, hypoxia, glucose deprivation, lactic acid, and PUFA-derived prostaglandins all activate hypoxia-inducible factor (HIF), which inhibits mitochondrial respiration and reciprocally increases both lactic acid and prostaglandins—establishing a self-reinforcing glycolytic cancer metabolism that confers resistance to cancer therapies.

## Summary
- **Proposed Mechanism:** Injury, glucose deprivation, COX-2/prostaglandins, and lactate induce HIF; HIF suppresses mitochondrial respiration, reinforces conversion of glucose to lactate, and upregulates prostaglandins in a positive feedback loop intensified by destructive cancer treatments.
- **First Asserted:** `2012–2013` (date_range) — Earliest Wayback verified in cancer-disorder-energy (latest ref: 2012, copyright: 2006, Wayback: 2013-07-02).
- **Citation Status:** `inferred_only` (4 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `partially_confirmed` | **Mechanism Verdict:** `partially_right` | **Timing vs. Field:** `citing_established`
- **Own Cited Source Contradicts Claim:** `no` (`0` contradicting source(s))

## Verdict Analysis
### Phenomenon
Five of the six major elements in Peat's synthesis closely match established molecular oncology, while one explicit trigger—glucose deprivation—is mischaracterized for HIF-1alpha. Specifically, primary literature strongly confirms that: (1) HIF-1 is activated by tissue injury and is essential for normal wound healing ([Hong et al., 2014, Adv Wound Care](https://pubmed.ncbi.nlm.nih.gov/24804159/)); (2) HIF-1 actively suppresses mitochondrial TCA/oxidative respiration—by directly transactivating pyruvate dehydrogenase kinase 1 (PDK1), which inactivates pyruvate dehydrogenase—while inducing LDHA to shift glucose metabolism toward lactate ([Kim et al., 2006, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/16517405/); [Le et al., 2010, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/20133848/)); (3) COX-2–derived PGE2 stabilizes HIF-1alpha ([Liu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/12401798/); [Stasinopoulos et al., 2009, Cancer Biol Ther](https://pubmed.ncbi.nlm.nih.gov/19390242/)) AND HIF-1 directly binds the COX-2 promoter to upregulate PGE2 in a genuine positive feedback loop ([Kaidi et al., 2006, Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16818642/)); (4) lactate and pyruvate inhibit prolyl hydroxylase 2 (PHD2) to stabilize HIF-1alpha normoxically ([Lu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/11943784/); [Sonveaux et al., 2012, PLoS One](https://pubmed.ncbi.nlm.nih.gov/22428047/)), though specifically in oxidative tumor and endothelial cells rather than already-Warburg-phenotype cells ([De Saedeleer et al., 2012, PLoS One](https://pubmed.ncbi.nlm.nih.gov/23082126/)); and (5) HIF-1 mediates cancer therapy resistance while ionizing radiation paradoxically activates HIF-1 via reoxygenation ROS and stress-granule depolymerization ([Moeller & Dewhirst, 2004, Cell Cycle](https://pubmed.ncbi.nlm.nih.gov/15326390/); [Semenza, 2010, Oncogene](https://pubmed.ncbi.nlm.nih.gov/19946328/)). The key error preventing a full `confirmed` rating is **glucose deprivation**: in cancer cells, glucose deprivation actually *suppresses* hypoxic HIF-1alpha accumulation by inhibiting translation ([Kwon & Lee, 2005, Clin Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16000563/)), and in Peat's own cited glucoprivation paper ([Heidbreder et al., 2007, Biochem Biophys Res Commun](https://pubmed.ncbi.nlm.nih.gov/17125738/)), hypoglycemia and 2-deoxy-D-glucose left HIF-1alpha unchanged while inducing **HIF-3alpha**—whose isoforms predominantly act as dominant-negative *inhibitors* of HIF-1 ([Maynard et al., 2005, FASEB J](https://pubmed.ncbi.nlm.nih.gov/16126907/); [Heikkilä et al., 2011, Cell Mol Life Sci](https://pubmed.ncbi.nlm.nih.gov/21479871/)).

### Proposed Mechanism
Peat's positive-feedback architecture for HIF-1, mitochondrial suppression (via PDK1/PDH inhibition and LDHA induction, [Kim et al., 2006, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/16517405/); [Le et al., 2010, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/20133848/)), bidirectional COX-2/PGE2–HIF-1 amplification ([Liu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/12401798/); [Kaidi et al., 2006, Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16818642/)), MCT1-dependent lactate inhibition of PHD2 ([Lu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/11943784/); [De Saedeleer et al., 2012, PLoS One](https://pubmed.ncbi.nlm.nih.gov/23082126/)), and radiation-induced HIF-1 therapy resistance ([Moeller & Dewhirst, 2004, Cell Cycle](https://pubmed.ncbi.nlm.nih.gov/15326390/)) is largely accurate. However, three mechanistic caveats qualify the pathway: (1) glucose deprivation blocks rather than activates HIF-1alpha translation in tumors ([Kwon & Lee, 2005, Clin Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16000563/)), whereas glucoprivation-induced HIF-3alpha in normal rat tissues ([Heidbreder et al., 2007, Biochem Biophys Res Commun](https://pubmed.ncbi.nlm.nih.gov/17125738/)) generally acts as a negative regulator of HIF-1 rather than driving Warburg metabolism ([Maynard et al., 2005, FASEB J](https://pubmed.ncbi.nlm.nih.gov/16126907/); [Heikkilä et al., 2011, Cell Mol Life Sci](https://pubmed.ncbi.nlm.nih.gov/21479871/)); (2) lactate activates HIF-1 in oxidative rather than already-Warburg tumor cells ([De Saedeleer et al., 2012, PLoS One](https://pubmed.ncbi.nlm.nih.gov/23082126/)); and (3) hypoxia-driven HIF-1alpha activation proceeds independently of COX-2/prostaglandins ([Stasinopoulos et al., 2009, Cancer Biol Ther](https://pubmed.ncbi.nlm.nih.gov/19390242/)).

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `2002` | **Mainstream / Regulatory Consensus:** `2010`

Every confirmed node in Peat's 2012–2013 essay—lactate/pyruvate HIF-1 activation ([Lu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/11943784/)), PGE2–HIF-1 stabilization ([Liu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/12401798/)), radiation-induced HIF-1 resistance ([Moeller & Dewhirst, 2004, Cell Cycle](https://pubmed.ncbi.nlm.nih.gov/15326390/)), HIF-1/PDK1 suppression of mitochondrial respiration ([Kim et al., 2006, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/16517405/)), HIF-1/COX-2 positive feedback ([Kaidi et al., 2006, Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16818642/)), COX-2-dependent inflammatory HIF-1 ([Stasinopoulos et al., 2009, Cancer Biol Ther](https://pubmed.ncbi.nlm.nih.gov/19390242/)), and mainstream HIF-1 oncology reviews ([Semenza, 2010, Oncogene](https://pubmed.ncbi.nlm.nih.gov/19946328/))—was already established 2–10 years before Peat wrote.

### Verification Evidence (Primary Literature & Regulators)
- [Lu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/11943784/) (PMID:11943784, DOI:10.1074/jbc.M202487200) — `primary_literature` / `supports_phenomenon`: Demonstrated lactate and pyruvate stabilize HIF-1alpha under normoxia in human glioma and cancer cells, activating HIF-1 target genes.
- [Liu et al., 2002, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/12401798/) (PMID:12401798, DOI:10.1074/jbc.M201095200) — `primary_literature` / `supports_phenomenon`: Demonstrated PGE2 induces HIF-1alpha protein stabilization and nuclear translocation via MAPK in prostate cancer cells, blocked by COX-2 inhibitors.
- [Moeller & Dewhirst, 2004, Cell Cycle](https://pubmed.ncbi.nlm.nih.gov/15326390/) (PMID:15326390) — `primary_literature` / `supports_phenomenon`: Showed ionizing radiation activates HIF-1 via reoxygenation ROS and stress-granule depolymerization, protecting tumor vasculature and conferring radioresistance.
- [Maynard et al., 2005, FASEB J](https://pubmed.ncbi.nlm.nih.gov/16126907/) (PMID:16126907, DOI:10.1096/fj.05-3788com) — `primary_literature` / `qualifies_phenomenon`: Demonstrated human HIF-3alpha4 acts as a dominant-negative inhibitor of HIF-1 target-gene transcription.
- [Kwon & Lee, 2005, Clin Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16000563/) (PMID:16000563, DOI:10.1158/1078-0432.CCR-04-2530) — `primary_literature` / `refutes_phenomenon`: Proved glucose (or glutamine) deprivation SUPPRESSES hypoxic HIF-1alpha accumulation in pancreatic and prostate cancer cells by inhibiting translation.
- [Kim et al., 2006, Cell Metab](https://pubmed.ncbi.nlm.nih.gov/16517405/) (PMID:16517405, DOI:10.1016/j.cmet.2006.02.002) — `primary_literature` / `supports_mechanism`: Landmark paper proving HIF-1 directly transactivates PDK1, which inactivates pyruvate dehydrogenase to suppress TCA/mitochondrial respiration and shunt pyruvate to lactate.
- [Kaidi et al., 2006, Cancer Res](https://pubmed.ncbi.nlm.nih.gov/16818642/) (PMID:16818642, DOI:10.1158/0008-5472.CAN-06-0425) — `primary_literature` / `supports_mechanism`: Proved HIF-1alpha directly binds the COX-2 promoter to induce PGE2, which in turn enhances HIF-1 transcriptional activity in a positive feedback loop.
- [Heidbreder et al., 2007, Biochem Biophys Res Commun](https://pubmed.ncbi.nlm.nih.gov/17125738/) (PMID:17125738, DOI:10.1016/j.bbrc.2006.11.027) — `primary_literature` / `qualifies_phenomenon`: Peat's own cited source: insulin hypoglycemia and 2-DG induced HIF-3alpha in rats while leaving HIF-1alpha unaffected.
- [Stasinopoulos et al., 2009, Cancer Biol Ther](https://pubmed.ncbi.nlm.nih.gov/19390242/) (PMID:19390242, DOI:10.4161/cbt.8.1.7079) — `primary_literature` / `supports_mechanism`: Demonstrated inflammatory (IL-1beta) HIF-1alpha induction depends on COX-2, whereas hypoxic HIF-1alpha activation is COX-2-independent.
- [Le et al., 2010, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/20133848/) (PMID:20133848, DOI:10.1073/pnas.0914433107) — `primary_literature` / `supports_mechanism`: Confirmed LDHA is a HIF-1 target essential for tumor lactate metabolism and xenograft progression.
- [Semenza, 2010, Oncogene](https://pubmed.ncbi.nlm.nih.gov/19946328/) (PMID:19946328, DOI:10.1038/onc.2009.441) — `primary_literature` / `establishes_timeline`: Authoritative consensus review linking HIF-1 activation to tumor metabolic reprogramming, progression, therapy resistance, and patient mortality.
- [Heikkilä et al., 2011, Cell Mol Life Sci](https://pubmed.ncbi.nlm.nih.gov/21479871/) (PMID:21479871, DOI:10.1007/s00018-011-0679-5) — `primary_literature` / `qualifies_phenomenon`: Showed human HIF-3alpha splice variants inhibit HIF-1 nuclear translocation and HRE reporter activation while regulating only selected target genes.
- [Sonveaux et al., 2012, PLoS One](https://pubmed.ncbi.nlm.nih.gov/22428047/) (PMID:22428047, DOI:10.1371/journal.pone.0033418) — `primary_literature` / `supports_mechanism`: Confirmed MCT1-mediated lactate uptake induces normoxic HIF-1 activation and tumor angiogenesis in endothelial cells.
- [De Saedeleer et al., 2012, PLoS One](https://pubmed.ncbi.nlm.nih.gov/23082126/) (PMID:23082126, DOI:10.1371/journal.pone.0046571) — `primary_literature` / `qualifies_phenomenon`: Demonstrated lactate inhibits PHD2 and activates HIF-1 in oxidative tumor cells via MCT1, but NOT in Warburg-phenotype tumor cells.
- [Hong et al., 2014, Adv Wound Care](https://pubmed.ncbi.nlm.nih.gov/24804159/) (PMID:24804159, DOI:10.1089/wound.2013.0520) — `primary_literature` / `supports_phenomenon`: Review confirming HIF-1 activation in local wound injury is essential for cell migration, angiogenesis, and normal wound healing.

## Peat's Cited Sources
- [[SRC-0557 - Lu (2002)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `supports`, in [[cancer-disorder-energy]]) — Directly supports Peat's bibliography-inferred statement that lactic acid / aerobic glycolysis products activate HIF-1 independently of hypoxia in cancer cells.
- [[SRC-0582 - Liu (2002)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `supports`, in [[cancer-disorder-energy]]) — Directly supports Peat's bibliography-inferred statement that COX-2-derived prostaglandin E2 induces HIF-1alpha stabilization and activation in cancer cells.
- [[SRC-0581 - Heidbreder (2007)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `extrapolates`, in [[cancer-disorder-energy]]) — Supports the literal narrow statement that glucoprivation/2-DG can induce a HIF family member (HIF-3alpha) and GLUT-1 in rats, but Peat extrapolates this into generic HIF-1 glycolytic cancer signaling while omitting that HIF-1alpha was unaffected in Heidbreder et al. and that HIF-3alpha splice variants often function as negative regulators of HIF-1.
- [[SRC-0583 - Stasinopoulos (2009)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `supports`, in [[cancer-disorder-energy]]) — Directly supports Peat's statement that inflammatory COX-2/prostaglandin signaling drives HIF-1alpha accumulation in cancer cells, while also clarifying that hypoxic HIF-1alpha activation proceeds independently of COX-2.

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[cancer-disorder-energy]] (¶0, `bibliography_inferred`)
> Anything that injures a tissue enough to require cells to be replaced causes the activation of a regulatory protein, hypoxia-inducible factor, HIF, which inhibits mitochondrial respiration, causing a shift toward glycolytic metabolism, increasing substances needed for growth. HIF is essential to the healing of any wound. Even glucose deprivation can cause the induction of HIF. Prostaglandins, made from polyunsaturated fatty acids released by stimulation, can cause HIF to increase, but HIF also causes prostaglandins to increase. Lactic acid increases the expression of HIF, while HIF causes cells to shift metabolically to depend on converting glucose to lactic acid, that is, to adopt the "cancer metabolism." HIF is recognized as a fundamental problem in "cancer therapy," since HIF allows the cancer to resist the treatment, but the treatment increases HIF.
- *Local mechanism phrasing:* Injury, glucose deprivation, COX-2/prostaglandins, and lactate induce HIF; HIF suppresses mitochondrial respiration, reinforces conversion of glucose to lactate, and upregulates prostaglandins in a positive feedback loop intensified by destructive cancer treatments.
- *Attribution note:* No inline citations in this paragraph, but directly backed by bottom bibliography refs 16 (Heidbreder et al. 2007: non-hypoxic HIF induction by 2-deoxyglucose/insulin), 28 (Liu et al. 2002: PGE2 induces HIF-1alpha), 30 (Lu et al. 2002: HIF-1 activation by aerobic glycolysis), and 55 (Stasinopoulos et al. 2009: inflammation-mediated HIF-1alpha depends on COX-2).

## Verification Search Log
- `pubmed_search.py`: `(Kim JW[au] AND "HIF-1-mediated expression of pyruvate dehydrogenase kinase" AND 2006[dp]) OR (Moeller BJ[au] AND radiation AND "HIF-1" AND 2004[dp]) OR (Semenza GL[au] AND "HIF-1" AND (2010[dp] OR 2012[dp]) AND metabolism)` → Retrieved Kim et al. 2006 Cell Metab (PMID 16517405), Le et al. 2010 PNAS (PMID 20133848), Semenza 2010 Oncogene (PMID 19946328), and Moeller & Dewhirst 2004 (PMID 15326390).
- `pubmed_search.py`: `(Kaidi A[au] AND "COX-2" AND "HIF-1" AND 2006[dp]) OR ("De Saedeleer CJ"[au] AND lactate AND HIF AND 2012[dp])` → Retrieved Kaidi et al. 2006 Cancer Res (PMID 16818642), Sonveaux et al. 2012 (PMID 22428047), and De Saedeleer et al. 2012 (PMID 23082126).
- `pubmed_search.py`: `(Kwon SJ[au] AND "glucose deprivation" AND "HIF-1alpha" AND 2005[dp]) OR ("HIF-3alpha" AND "negative regulator" AND "HIF-1") OR (Hong WX[au] AND "HIF-1" AND "wound healing" AND 2014[dp])` → Retrieved Kwon & Lee 2005 (PMID 16000563), Maynard et al. 2005 (PMID 16126907), Heikkilä et al. 2011 (PMID 21479871), and Hong et al. 2014 (PMID 24804159).
