---
type: source
source_id: SRC-0629
first_author: Jauniaux
year: 2005
journal_or_venue: The Journal of clinical endocrinology and metabolism
source_type: journal_article
doi: 10.1210/jc.2004-1513
pmid: 15562012
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/15562012/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0629: Jauniaux (2005). Polyol concentrations in the fluid compartments of the human conceptus during the first trimester of pregnancy: maintenance of redox potential in a low oxygen environment. The Journal of clinical endocrinology and metabolism.

## Bibliographic Metadata
- **Authors:** Jauniaux E, Hempstock J, Teng C, Battaglia FC, Burton GJ
- **Year:** `2005` | **Venue:** The Journal of clinical endocrinology and metabolism
- **Identifiers:** PMID `15562012` | DOI `10.1210/jc.2004-1513` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/15562012/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `3` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
[CONCATENATED REF NOTE: sugar-issues ref_index 10 merges Jauniaux E et al. (2005, J Clin Endocrinol Metab 90(2):1171-1175, PMID 15562012, DB head record—Peat's inline citation for CLM-0494) with Jentjens RL & Jeukendrup AE (2005, Br J Nutr 93(4):485-492, PMID 15946410, DOI 10.1079/bjn20041368—Peat's inline citation for CLM-0502) and Kapur (2000).] Jauniaux et al. (2005, PMID 15562012) measured sugars and polyols in matched maternal serum and human conceptus fluids at 5-12 wk gestation: fructose, inositol, sorbitol, erythritol, and ribitol were significantly higher in coelomic and amniotic fluids than in maternal serum (reverse for glucose and glycerol), demonstrating an active early-pregnancy polyol pathway that may help maintain ATP and cellular redox potential under low oxygen. Jentjens & Jeukendrup (2005, PMID 15946410) tested 8 trained male cyclists over 150 min at 60% VO2max ingesting water, 1.2 g/min glucose, or 1.2 g/min glucose + 1.2 g/min fructose (2.4 g/min total CHO): adding fructose raised peak exogenous CHO oxidation (1.75 vs 1.06 g/min, P<0.01) and last-90-min exogenous CHO oxidation by ~50% (1.49 vs 0.99 g/min, P<0.05) by engaging dual intestinal transport.

## Dependent Claims
- [[CLM-0494 - fructose primary sugar reproduction fetal redox atp]] (`explicitly_cited`, fidelity: `extrapolates`, in [[sugar-issues]]) — Jauniaux et al. (2005, PMID 15562012) directly supports that first-trimester human coelomic and amniotic fluids contain significantly higher fructose and other polyols (sorbitol, inositol, erythritol, ribitol) than maternal serum via an active conceptus polyol pathway hypothesized to maintain ATP and pyridine-nucleotide redox potential under low oxygen. However, Peat extrapolates beyond Jauniaux (2005) to seminal/intrauterine fluids, unidirectional non-back-diffusing maternal fructose transfer, and describing fructose itself (rather than the broader polyol pathway alongside glucose) as the main sugar of human fetal development.
- [[CLM-0502 - fructose sucrose raise thermogenesis less fattening]] (`explicitly_cited`, fidelity: `extrapolates`, in [[sugar-issues]]) — DB head record Jauniaux et al. (2005, PMID 15562012) is unrelated embryonic polyol physiology merged via bibliography concatenation. Peat's actual inline-cited study in ref_index 10—Jentjens & Jeukendrup (2005, PMID 15946410)—accurately supports ~50% higher EXOGENOUS ingested carbohydrate oxidation during prolonged cycling when 1.2 g/min fructose is added on top of saturating 1.2 g/min glucose (2.4 vs 1.2 g/min total intake, exploiting parallel SGLT1 and GLUT5 intestinal absorption), but Peat extrapolates an exercise intestinal-absorption phenomenon to resting metabolic rate, weight-gain immunity, and clinical fructose therapy in shock/infection.
- [[CLM-0504 - elevated serum phosphate aging cvd prostate osteoporosis]] (`explicitly_cited`, fidelity: `tangential`, in [[sugar-issues]]) — Studies fetal/embryonic polyol concentrations in early pregnancy; says nothing about serum phosphate, Klotho, CVD, cancer, or osteoporosis (linked via concatenated sugar-issues ref #10 alongside Kapur 2000).

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #10): Ishiguro K.J Clin Endocrinol Metab 2005; 90(2):1171-5. Polyol concentrations in the fluid compartments of the human conceptus during the first trimester of pregnancy: maintenance of redox potential in a low oxygen environment. Jauniaux E, Hempstock J, Teng C, Battaglia FC, Burton GJ.Br J Nutr. 2005 Apr;93(4):485-92. High rates of exogenous carbohydrate oxidation from a mixture of glucose and fructose ingested during prolonged cycling exercise. Jentjens RL, Jeukendrup AE. "Furthermore, exogenous CHO oxidation rates during the last 90 min of exercise were approximately 50% higher (P<0.05) in GLU+FRUC compared with GLU (1.49 (SE 0.08) and 0.99 (SE 0.06) g/min, respectively)."Cancer Invest. 2000;18(7):664-9. A medical hypothesis: phosphorus balance and prostate cancer.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 15562012` → Retrieved PubMed abstract confirming embryonic polyol study unrelated to serum phosphate.
- `pubmed_search.py`: `--pmids 15562012` → Retrieved full PubMed metadata, DOI, and abstract for Jauniaux et al. (2005).
- `pubmed_search.py`: `Jentjens[au] AND Jeukendrup[au] AND 2005[dp] AND 485[pg]` → Resolved Peat's inline-cited paper embedded in concatenated ref_index 10: Jentjens & Jeukendrup (2005, PMID 15946410) and retrieved full abstract.
