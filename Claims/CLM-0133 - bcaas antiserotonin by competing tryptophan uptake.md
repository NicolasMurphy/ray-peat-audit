---
type: claim
claim_id: CLM-0133
claim_tier: thesis
claim_type: dietary
biological_context: mammalian_general
verification_status: verified
phenomenon_status: confirmed
mechanism_status: confirmed
own_source_contradicts: "no"
own_source_contradiction_count: 0
evidence_scope: human_rct_or_regulator
confidence: high
timing_vs_field: citing_established
first_asserted_date: 2000–2012
date_precision: date_range
field_first_primary_year: 1972
field_consensus_year: 1979
citation_rollup: inferred_only
article_count: 1
cited_source_count: 1
articles:
  - "[[serotonin-depression-aggression]]"
tags:
  - ray-peat-audit
  - claim
  - dietary
---

# CLM-0133: Branched-chain amino acids (BCAAs) exhibit anti-serotonin activity by competing with tryptophan for entry into cells.

## Summary
- **Proposed Mechanism:** Large neutral amino acids compete with tryptophan for cellular transport, decreasing tryptophan availability for serotonin synthesis.
- **First Asserted:** `2000–2012` (date_range) — Cites Boston Globe May 2000 & FDA Sarafem approval Jul 2000 (hard floor, likely ~2000 newsletter); posted ©2012, Wayback first capture 2012-06-13 (hard web ceiling).
- **Citation Status:** `inferred_only` (1 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `confirmed` | **Mechanism Verdict:** `confirmed` | **Timing vs. Field:** `citing_established`
- **Own Cited Source Contradicts Claim:** `no` (`0` contradicting source(s))

## Verdict Analysis
### Phenomenon
Both the phenomenon and its underlying competitive-transport physiology are firmly confirmed across rodent neurochemistry, human metabolic studies, and randomized clinical trials. In mammalian brain, raising circulating branched-chain amino acids (BCAAs: leucine, isoleucine, valine) reliably lowers brain tryptophan uptake and central serotonin synthesis and turnover ([Fernstrom & Wurtman, 1972, Science](https://pubmed.ncbi.nlm.nih.gov/5077329/); [Fernstrom, 2013, Amino Acids](https://pubmed.ncbi.nlm.nih.gov/22677921/)). Peat's inferred bibliography source directly demonstrates this effect in vivo: continuous intravenous BCAA infusion in rats with acute liver failure raised the plasma BCAA/aromatic amino acid ratio two- to fourfold, lowered plasma and brain tryptophan, and nearly normalized elevated brain 5-HT and 5-HIAA across five brain regions ([Herneth et al., 1998, J Neural Transm](https://pubmed.ncbi.nlm.nih.gov/9869330/)). Controlled oral BCAA administration similarly reduces brain tryptophan concentration and serotonin synthesis in sedentary and exercising rats ([Choi et al., 2013, Amino Acids](https://pubmed.ncbi.nlm.nih.gov/23904096/)), and human dietary protein/amino acid manipulations predictably alter plasma Trp/LNAA ratios ([Fernstrom et al., 1979, Am J Clin Nutr](https://pubmed.ncbi.nlm.nih.gov/573061/)). One important physiological caveat is that BCAAs are not selective for serotonin: they simultaneously compete with tyrosine and phenylalanine for blood-brain barrier transport and therefore also lower central catecholamine (dopamine/norepinephrine) synthesis—an effect actually leveraged clinically in a randomized trial of a 60 g/day BCAA drink to reduce manic symptoms ([Scarna et al., 2003, Br J Psychiatry](https://pubmed.ncbi.nlm.nih.gov/12611783/); [Choi et al., 2013, Amino Acids](https://pubmed.ncbi.nlm.nih.gov/23904096/)).

### Proposed Mechanism
Peat's proposed mechanism—competitive inhibition between large neutral amino acids (LNAAs, including BCAAs) and tryptophan for cellular transport, thereby limiting substrate availability for serotonin synthesis—is confirmed textbook neurochemistry (mechanism_status='confirmed'). Tryptophan hydroxylase is unsaturated at physiological brain tryptophan concentrations, so brain 5-HT synthesis rate is governed directly by tryptophan influx across the shared blood-brain barrier LNAA transporter (LAT1/SLC7A5), which depends on the plasma ratio of tryptophan to the sum of competing LNAAs ([Fernstrom & Wurtman, 1972, Science](https://pubmed.ncbi.nlm.nih.gov/5077329/); [Fernstrom, 2013, Amino Acids](https://pubmed.ncbi.nlm.nih.gov/22677921/)). Similar BCAA–tryptophan uptake competition also occurs in peripheral tissues such as pancreatic beta cells ([Hernandez et al., 2024, J Clin Endocrinol Metab](https://pubmed.ncbi.nlm.nih.gov/38066593/)).

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `1972` | **Mainstream / Regulatory Consensus:** `1979`

Competitive inhibition of brain tryptophan uptake and serotonin synthesis by plasma LNAAs/BCAAs was discovered in 1972 ([Fernstrom & Wurtman, 1972, Science](https://pubmed.ncbi.nlm.nih.gov/5077329/)) and extended to human dietary physiology by 1979 ([Fernstrom et al., 1979, Am J Clin Nutr](https://pubmed.ncbi.nlm.nih.gov/573061/))—two to three decades prior to Peat's 2000–2012 essay.

### Verification Evidence (Primary Literature & Regulators)
- [Fernstrom & Wurtman, 1972, Science](https://pubmed.ncbi.nlm.nih.gov/5077329/) (PMID:5077329, DOI:10.1126/science.178.4059.414) — `primary_literature` / `supports_mechanism`: Landmark discovery demonstrating brain tryptophan and serotonin concentrations are governed by the plasma ratio of tryptophan to competing neutral amino acids (including leucine, isoleucine, and valine).
- [Fernstrom et al., 1979, Am J Clin Nutr](https://pubmed.ncbi.nlm.nih.gov/573061/) (PMID:573061, DOI:10.1093/ajcn/32.9.1912) — `primary_literature` / `establishes_timeline`: Human dietary feeding study confirming plasma Trp/LNAA ratio shifts with protein intake predictably modulate brain monoamine precursor availability.
- [Herneth et al., 1998, J Neural Transm](https://pubmed.ncbi.nlm.nih.gov/9869330/) (PMID:9869330, DOI:10.1007/s007020050106) — `primary_literature` / `supports_phenomenon`: Peat's inferred bibliography reference (SRC-0005): IV BCAA infusions lowered brain tryptophan and normalized elevated brain 5-HT and 5-HIAA in acute-liver-failure rats.
- [Scarna et al., 2003, Br J Psychiatry](https://pubmed.ncbi.nlm.nih.gov/12611783/) (PMID:12611783, DOI:10.1192/bjp.182.3.210) — `primary_literature` / `qualifies_phenomenon`: Human RCT (n=25): 60 g/day BCAA drink acutely lowered mania ratings via competitive LNAA reduction of brain tyrosine/catecholamines alongside tryptophan.
- [Fernstrom, 2013, Amino Acids](https://pubmed.ncbi.nlm.nih.gov/22677921/) (PMID:22677921, DOI:10.1007/s00726-012-1330-y) — `systematic_review_or_meta` / `supports_mechanism`: Authoritative review confirming dietary BCAAs competitively reduce BBB tryptophan uptake and brain serotonin synthesis while concurrently lowering tyrosine and catecholamine synthesis.
- [Choi et al., 2013, Amino Acids](https://pubmed.ncbi.nlm.nih.gov/23904096/) (PMID:23904096, DOI:10.1007/s00726-013-1566-1) — `primary_literature` / `qualifies_phenomenon`: Demonstrated oral BCAA supplements lower rat brain tryptophan and serotonin synthesis during exercise, but simultaneously lower brain tyrosine and catecholamine synthesis.
- [Hernandez et al., 2024, J Clin Endocrinol Metab](https://pubmed.ncbi.nlm.nih.gov/38066593/) (PMID:38066593, DOI:10.1210/clinem/dgad708) — `primary_literature` / `supports_mechanism`: Notes peripheral BCAA–tryptophan uptake competition into cells such as pancreatic beta cells.

## Peat's Cited Sources
- [[SRC-0005 - Herneth (1998)]] (`bibliography_inferred`, retrieval: `abstract_only`, fidelity: `supports`, in [[serotonin-depression-aggression]]) — Directly supports CLM-0133: intravenous BCAA infusions raised the plasma BCAA/aromatic amino acid ratio 2- to 4-fold, lowered plasma and brain tryptophan, and normalized elevated brain 5-HT and 5-HIAA across five brain regions in acute-liver-failure rats (note: animal intravenous liver-failure model rather than oral dietary BCAAs in healthy humans).

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[serotonin-depression-aggression]] (¶35, `bibliography_inferred`)
> Since the other large neutral amino acids compete with tryptophan for entry into cells, the branched chain amino acids have some anti-serotonin activity
- *Local mechanism phrasing:* Large neutral amino acids compete with tryptophan for cellular transport, decreasing tryptophan availability for serotonin synthesis.
- *Attribution note:* Ref 5 (Herneth et al., 1998) directly shows BCAA infusions raise the BCAA/aromatic amino acid ratio, lower plasma and brain tryptophan, and normalize elevated brain serotonin metabolism in rats with acute liver failure.

## Related Claims
- `related_to` → [[CLM-0002 - free fatty acids pufas increase brain tryptophan serotonin]] (Contrasts BCAAs competing with tryptophan for cellular entry against free fatty acids/PUFAs promoting brain tryptophan uptake and serotonin synthesis.)
- `related_to` → [[CLM-0261 - tryptophan serotonin overload over training fatigue]] (BCAA anti-serotonin competition with tryptophan explains their use by athletes to counter tryptophan/serotonin glycogen depletion and endurance loss.)

## Verification Search Log
- `pubmed_search.py`: `(Fernstrom JD[au] AND Wurtman RJ[au] AND 1972[dp] AND Science[ta]) OR (Scarna A[au] AND "branched-chain" AND mania) OR (Fernstrom JD[au] AND "branched-chain" AND tryptophan AND serotonin AND 2013[dp])` → Retrieved Fernstrom & Wurtman 1972 Science (PMID 5077329), Scarna 2003 Br J Psychiatry RCT (PMID 12611783), Fernstrom 2013 Amino Acids (PMID 22677921), and Choi 2013 Amino Acids (PMID 23904096).
- `pubmed_search.py`: `"branched-chain amino acids" AND tryptophan AND serotonin AND (human OR exercise OR mood OR mania)` → Retrieved Fernstrom et al. 1979 human protein/LNAA studies (PMIDs 573061, 573062) and Hernandez et al. 2024 (PMID 38066593).
