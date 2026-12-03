---
type: claim
claim_id: CLM-0501
claim_tier: thesis
claim_type: mechanistic
biological_context: cellular_in_vitro
verification_status: verified
phenomenon_status: partially_confirmed
mechanism_status: wrong_mechanism
own_source_contradicts: "no"
own_source_contradiction_count: 0
evidence_scope: in_vitro_only
confidence: high
timing_vs_field: divergent_no_consensus
first_asserted_date: 2010–2012
date_precision: date_range
field_first_primary_year: 2003
field_consensus_year: 2008
citation_rollup: always_cited
article_count: 1
cited_source_count: 2
articles:
  - "[[sugar-issues]]"
tags:
  - ray-peat-audit
  - claim
  - mechanistic
---

# CLM-0501: Soap-like free fatty acids and fatty acid oxidation reduce cellular hydrophobicity, impair terminal mitochondrial respiration, and promote mitochondrial dissolution and apoptotic cell death via release of reduced cytochrome c.

## Summary
- **Proposed Mechanism:** Amphipathic soap-like fatty acids introduce water into relatively hydrophobic cellular substance and impair the terminal oxidative stage of respiration, causing cytochrome c to shift from its stable, hydrophobic oxidized state into a reduced form that detaches and triggers apoptosis.
- **First Asserted:** `2010–2012` (date_range) — Earliest Wayback verified in sugar-issues (latest ref: 2010, copyright: 2006, Wayback: 2012-05-31).
- **Citation Status:** `always_cited` (2 Peat-cited source(s) across 1 article(s))
- **Phenomenon Verdict:** `partially_confirmed` | **Mechanism Verdict:** `wrong_mechanism` | **Timing vs. Field:** `divergent_no_consensus`
- **Own Cited Source Contradicts Claim:** `no` (`0` contradicting source(s))

## Verdict Analysis
### Phenomenon
Two narrow empirical components of Peat's claim have legitimate biochemical grounding, while its sweeping assertion that physiological fatty acid oxidation dissolves mitochondria and triggers apoptosis via reduced cytochrome c is refuted. First, excessive non-esterified **saturated** free fatty acids (lipotoxicity, particularly palmitate when poorly sequestered into triglycerides) genuinely impair mitochondrial integrity and induce apoptosis in non-adipose cells ([Listenberger et al., 2003, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/12629214/)). Second, in Peat's actual inline-cited paper (concatenated inside ref_index 11 behind unrelated Kelly 1967), [Macchioni et al., 2010, Mol Cell Biochem](https://pubmed.ncbi.nlm.nih.gov/20352475/) did observe in cardiolipin liposomes and isolated brain mitochondria that oxidized cytochrome c displays stronger hydrophobic cardiolipin binding than reduced cytochrome c, and that free fatty acids complex exclusively with *reduced* cytochrome c—hypothesizing this could facilitate detachment during pharmacological Complex IV inhibition (NaN3) or oxygen lack. However, physiological **fatty acid oxidation** does NOT impair Complex IV or dissolve mitochondria—it is a primary physiological bioenergetic pathway in myocardium, liver, and muscle—and [Listenberger et al., 2003, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/12629214/) proved that **unsaturated oleic acid actually protects cells against palmitate-induced apoptosis** (the exact opposite of Macchioni et al.'s in vitro reduced-cytochrome c binding order: palmitate < linoleate < oleate). Crucially, releasing **reduced** cytochrome c does NOT drive apoptotic cell death—as demonstrated by [Borutaite & Brown, 2007, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/17690099/) and [Brown & Borutaite, 2008, Biochim Biophys Acta](https://pubmed.ncbi.nlm.nih.gov/18439415/), reduced (Fe2+) cytochrome c is apoptotically *inactive*! (Both DB-linked sources SRC-0630 [Kelly 1967, concatenation mismatch] and SRC-0640 [Nasonov] were metadata-only/unretrievable, so this verdict rests directly on Macchioni et al. 2010 and modern primary biochemistry.)

### Proposed Mechanism
Peat's mechanistic chain is contradicted at every major step by primary mitochondrial and apoptosis biochemistry. First, three independent research groups established that **oxidized (Fe3+) cytochrome c** activates the Apaf-1 apoptosome and caspase-9 cascade, whereas **reduced (Fe2+) cytochrome c CANNOT activate caspases**; in healthy cells, cytosolic reductants rapidly keep leaked cytochrome c *reduced* specifically to *prevent* apoptosis, while Complex IV re-oxidizes cytochrome c during apoptosis to maximize caspase activation ([Borutaite & Brown, 2007, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/17690099/); [Brown & Borutaite, 2008, Biochim Biophys Acta](https://pubmed.ncbi.nlm.nih.gov/18439415/)). Second, canonical mitochondrial cytochrome c release in vivo is driven by **cardiolipin peroxidation** (catalyzed by cytochrome c's own cardiolipin-oxygenase activity) combined with Bcl-2/Bax-mediated outer mitochondrial membrane permeabilization ([Kagan et al., 2005, Nat Chem Biol](https://pubmed.ncbi.nlm.nih.gov/16408039/)), NOT by 'soap-like fatty acids introducing wetness into hydrophobic cell substance.' Third, [Macchioni et al., 2010, Mol Cell Biochem](https://pubmed.ncbi.nlm.nih.gov/20352475/) inhibited Complex IV pharmacologically with sodium azide (NaN3)—not by fatty acid oxidation—and never demonstrated cellular apoptosis. Finally, even Dmitrii Nasonov's historical Universal Cellular Reaction (summarized in [Matveev, 2005, Cell Mol Biol (Noisy-le-grand)](https://pubmed.ncbi.nlm.nih.gov/16359621/)) attributed excitation-linked hydrophobicity shifts to reversible protein conformational transitions exposing hydrophobic domains, not fatty-acid 'wetting.'

### Timing Relative to Field
- **Earliest Primary Literature Milestone:** `2003` | **Mainstream / Regulatory Consensus:** `2008`

Prior to Peat's 2010–2012 essay (Wayback 2012-05-31), primary biochemistry had already established palmitate lipotoxicity rescued by oleate ([Listenberger et al., 2003, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/12629214/)), cardiolipin-peroxidation/MOMP cytochrome c release ([Kagan et al., 2005, Nat Chem Biol](https://pubmed.ncbi.nlm.nih.gov/16408039/)), and the requirement for *oxidized* (Fe3+)—not reduced (Fe2+)—cytochrome c to trigger caspase apoptosis ([Borutaite & Brown, 2007, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/17690099/); [Brown & Borutaite, 2008, Biochim Biophys Acta](https://pubmed.ncbi.nlm.nih.gov/18439415/)). Peat extrapolated [Macchioni et al., 2010, Mol Cell Biochem](https://pubmed.ncbi.nlm.nih.gov/20352475/) into a contrarian FAO-dissolution and cellular-'wetting' model that bioenergetics has never accepted.

### Verification Evidence (Primary Literature & Regulators)
- [Listenberger et al., 2003, Proc Natl Acad Sci U S A](https://pubmed.ncbi.nlm.nih.gov/12629214/) (PMID:12629214, DOI:10.1073/pnas.0630588100) — `primary_literature` / `qualifies_phenomenon`: Showed excess saturated palmitate induces lipotoxic apoptosis whereas unsaturated oleate rescues cells by channeling fatty acids into triglycerides—inverting Macchioni's reduced-cyt c binding order.
- [Kagan et al., 2005, Nat Chem Biol](https://pubmed.ncbi.nlm.nih.gov/16408039/) (PMID:16408039, DOI:10.1038/nchembio727) — `primary_literature` / `refutes_mechanism`: Established canonical apoptotic cytochrome c release requires cardiolipin oxidation (via cytochrome c cardiolipin-oxygenase activity) and Bcl-2 family MOMP.
- [Matveev, 2005, Cell Mol Biol (Noisy-le-grand)](https://pubmed.ncbi.nlm.nih.gov/16359621/) (PMID:16359621) — `primary_literature` / `context`: Peer-reviewed summary of D. N. Nasonov's Universal Cellular Reaction and cell hydrophobicity concept based on reversible protein structural transitions.
- [Borutaite & Brown, 2007, J Biol Chem](https://pubmed.ncbi.nlm.nih.gov/17690099/) (PMID:17690099, DOI:10.1074/jbc.M700322200) — `primary_literature` / `refutes_mechanism`: Proved oxidized cytochrome c stimulates caspase activation while chemically reducing intracellular cytochrome c strongly inhibits apoptosis and caspase activation.
- [Brown & Borutaite, 2008, Biochim Biophys Acta](https://pubmed.ncbi.nlm.nih.gov/18439415/) (PMID:18439415, DOI:10.1016/j.bbabio.2008.03.024) — `primary_literature` / `refutes_mechanism`: Review of three independent groups confirming oxidized (Fe3+) cytochrome c activates the apoptosome/caspases whereas reduced (Fe2+) cytochrome c cannot.
- [Macchioni et al., 2010, Mol Cell Biochem](https://pubmed.ncbi.nlm.nih.gov/20352475/) (PMID:20352475, DOI:10.1007/s11010-010-0446-1) — `primary_literature` / `qualifies_phenomenon`: Peat's actual inline-cited study (concatenated in ref_index 11): showed NaN3 Complex IV block releases reduced cyt c and FFAs (palmitate < linoleate < oleate) bind reduced cyt c in liposomes/isolated brain mitochondria; did not test FAO or apoptosis.

## Peat's Cited Sources
- [[SRC-0640 - Nasonov (nd)]] (`explicitly_cited`, retrieval: `unretrievable`, fidelity: `unretrievable`, in [[sugar-issues]]) — Peat cites only the surname 'Nasonov' without specifying a publication, and Nasonov's original Russian monographs (1940, 1959/1962 translation) are not retrievable in full text or PubMed abstract. Secondary peer-reviewed summary (Matveev 2005, PMID 16359621) confirms Nasonov's school linked cellular excitation/injury to reversible protein conformational shifts altering vital-dye binding and cellular hydrophobicity, but provides no support for Peat's claim that soap-like fatty acids and fatty acid oxidation wet cells and trigger reduced-cytochrome-c apoptosis.
- [[SRC-0630 - Kelly (1967)]] (`explicitly_cited`, retrieval: `metadata_only`, fidelity: `unretrievable`, in [[sugar-issues]]) — DB source SRC-0630 (Kelly et al. 1967, PMID 6018063) is a metadata-only pre-abstract osteoporosis/phosphate paper linked to CLM-0501 solely due to a concatenated 6-reference paragraph in sugar-issues ref_index 11; no abstract or full text of Kelly (1967) is retrievable. Against Peat's actual inline citation in sugar-issues P1—Macchioni et al. (2010, PMID 20352475), located at the end of ref_index 11—Peat substantially extrapolates and misreads the paper: Macchioni et al. found oxidized cyt c binds cardiolipin more hydrophobically than reduced cyt c and that FFAs (palmitate < linoleate < oleate) bind reduced cyt c during pharmacological NaN3 Complex IV block or hypoxia, but did NOT show that fatty acid oxidation impairs Complex IV, causes mitochondrial dissolution, reduces whole-cell hydrophobicity via soap-like 'wetness,' or that released reduced cyt c triggers cellular apoptosis.

## Wording Variants & Adduced Evidence Occurrences
### Thesis Assertions
#### [[sugar-issues]] (¶1, `explicitly_cited`)
> Recent work shows how the oxidation of fatty acids contributes to the dissolution of mitochondria (Macchioni, et al., 2010). At first glance it might seem odd that the presence of fatty material could reduce the "fat loving" (lipophilic, equivalent to hydrophobic) property of a cell, but the fat used as fuel is in the form of fatty acids, which are soap-like, and spontaneously introduce "wetness" into the relatively water-resistant cell substance. The presence of fatty acids, impairing the last oxidative stage of respiration, increases the tendency of the mitochondrion to release its cytochrome c into the cell in a reduced form, leading to the apoptotic death of the cell. The oxidized form of the cytochrome is more hydrophobic, and stable.
- *Local mechanism phrasing:* Amphipathic soap-like fatty acids introduce water into relatively hydrophobic cellular substance and impair the terminal oxidative stage of respiration, causing cytochrome c to shift from its stable, hydrophobic oxidized state into a reduced form that detaches and triggers apoptosis.
- *Attribution note:* Explicitly cites Macchioni et al. (2010), contained in concatenated ref_index 11.

### Adduced Evidence & Single-Study Citations Collapsed Under This Thesis
#### [[sugar-issues]] (¶1, `explicitly_cited`)
> A few times in the last 80 years, people (starting with Nasonov) have recognized that the hydrophobicity of a cell changes with its degree of excitation, and with its energy level. Recently, even in non-living physical-chemical systems, hydrophobicity and redox potential have been seen to vary together and to influence each other.
- *Local mechanism phrasing:* Cellular hydrophobicity and redox potential vary together with cellular excitation and energy state.
- *Attribution note:* Cites Nasonov inline (absent from bottom references) and makes vague reference to recent physicochemical work.

## Verification Search Log
- `pubmed_search.py`: `(Brown GC[au] AND Borutaite[au] AND "cytochrome c" AND redox AND apoptosis) OR (Kagan VE[au] AND cardiolipin AND "cytochrome c" AND 2005[dp]) OR (Listenberger[au] AND oleate AND palmitate AND lipotoxicity AND 2003[dp])` → Retrieved Brown & Borutaite 2008 (PMID 18439415), Borutaite & Brown 2007 (PMID 17690099), Kagan 2005 (PMID 16408039), and Listenberger 2003 (PMID 12629214).
- `pubmed_search.py`: `(Macchioni[au] AND "Cytochrome c redox state" AND 2010[dp]) OR (Matveev[au] AND Nasonov)` → Retrieved Macchioni et al. 2010 (PMID 20352475) and Matveev 2005 (PMID 16359621).
