---
type: source
source_id: SRC-0637
first_author: Pecoraro
year: 2009
journal_or_venue: "Physiology & behavior"
source_type: journal_article
doi: 10.1016/j.physbeh.2008.12.018
pmid: 19162053
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/19162053/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0637: Pecoraro (2009). An unexpected reduction in sucrose concentration activates the HPA axis on successive post shift days without attenuation by discriminative contextual stimuli. Physiology & behavior.

## Bibliographic Metadata
- **Authors:** Pecoraro N, de Jong H, Dallman MF
- **Year:** `2009` | **Venue:** Physiology & behavior
- **Identifiers:** PMID `19162053` | DOI `10.1016/j.physbeh.2008.12.018` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/19162053/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
[CONCATENATED REF NOTE: sugar-issues ref_index 16 merges four papers led by DB head Pecoraro N, de Jong H & Dallman MF (2009, Physiol Behav 96(4-5):651-661, PMID 19162053, unexpected downshift from 32% to 4% sucrose activates rat HPA axis) with Peat's inline-cited paper for CLM-0512: Schoen EJ & Fischell AA (1991, Clin Pediatr 30(7):429-432, PMID 1879099, DOI 10.1177/000992289103000704).] Schoen & Fischell (1991) review neonatal circumcision pain, noting dorsal penile nerve block is probably the most effective anesthesia and citing recent evidence that a sucrose-flavored pacifier is an effective analgesic during newborn circumcision.

## Dependent Claims
- [[CLM-0498 - fructose reduces capillary leakage vascular integrity]] (`explicitly_cited`, fidelity: `tangential`, in [[sugar-issues]]) — DB head record Pecoraro et al. (2009, PMID 19162053) studies rat HPA-axis activation after unexpected sucrose-concentration downshift and has zero relevance to capillary permeability; it was linked to CLM-0498 only because sugar-issues ref_index 16 concatenated it with Plante et al. (2003, PMID 14553836), whose direct own-source contradiction of CLM-0498 is audited separately under SRC-1338 (avoiding double-counting).
- [[CLM-0502 - fructose sucrose raise thermogenesis less fattening]] (`explicitly_cited`, fidelity: `extrapolates`, in [[sugar-issues]]) — DB head record Pecoraro et al. (2009, PMID 19162053) is unrelated rat HPA-axis negative-contrast behavior merged via concatenation. Peat's actual inline-cited study in ref_index 16—Ruzzin et al. (2005, PMID 15959424)—faithfully supports that rats given 10.5% or 35% sucrose/fructose solutions for 11 weeks consumed ~15% more calories without extra weight gain, but Peat extrapolates an 11-week rodent drinking study (without calorimetry or human data) to human weight-gain resistance and clinical fructose therapy in shock/infection.
- [[CLM-0508 - sucrose fruit suppress acth cortisol stress hormones]] (`bibliography_inferred`, fidelity: `pending`, in [[sugar-issues]])
- [[CLM-0512 - oral sucrose honey analgesia newborns adults endorphins]] (`explicitly_cited`, fidelity: `supports`, in [[sugar-issues]]) — [CONCATENATED REF] Embedded inline citation Schoen & Fischell (1991, Clin Pediatr, PMID 1879099) supports the neonatal sucrose-pacifier analgesia clause as a secondary review note (note later Cochrane meta-analyses found sucrose ineffective for circumcision pain; DB head Pecoraro 2009 is unrelated to procedural analgesia).

## Raw Citations in Peat's Articles
- [[sugar-issues]] (ref #16): Physiol Behav. 2009 Mar 23;96(4-5):651-61. An unexpected reduction in sucrose concentration activates the HPA axis on successive post shift days without attenuation by discriminative contextual stimuli. Pecoraro N, de Jong H, Dallman MF.Cardiovasc Res 2003;59(4):963-70. Reduction of endothelial NOS and bradykinin-induced extravastion of macromolecules in skeletal muscle of the fructose-fed rat model. Plante GE, Perreault M, Lanthier A, Marette A, Maheux P.Diabetes Metab. 2005 Apr;31(2):178-88. Consumption of carbohydrate solutions enhances energy intake without increased body weight and impaired insulin action in rat skeletal muscles. Ruzzin J, Lai YC, Jensen J. "Fructose and sucrose solutions enhanced energy intake but did not increase body weight."Clin Pediatr (Phila). 1991 Jul;30(7):429-32. Pain in neonatal circumcision. Schoen EJ, Fischell AA.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 19162053` → Retrieved PubMed metadata and abstract for DB head record Pecoraro et al. (2009).
- `pubmed_search.py`: `--pmids 19162053` → Retrieved PubMed metadata, DOI, and abstract for DB head record Pecoraro et al. (2009).
- `pubmed_search.py`: `Ruzzin[au] AND Jensen[au] AND 2005[dp] AND 178[pg]` → Resolved Peat's inline-cited paper in concatenated ref_index 16: Ruzzin et al. (2005, PMID 15959424) and retrieved full abstract.
- `pubmed_search.py`: `--pmids 19162053; Schoen[au] AND Fischell[au] AND 1991[dp]` → Verified DB head Pecoraro et al. 2009 (PMID 19162053) and ref #16 embedded paper Schoen & Fischell 1991 (PMID 1879099).
