---
type: source
source_id: SRC-1207
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1097/00075197-200303000-00013
pmid: 12589194
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/12589194/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1207: Unknown (n.d.). "In recent years, evidence has mounted in favor of the antiinflammatory, immunomodulatory and cytoprotective effects of the simplest amino a.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `12589194` | DOI `10.1097/00075197-200303000-00013` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/12589194/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `4` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Split bibliography entry (gelatin ref 26) reproducing the verbatim PubMed abstract of Zhong Z, Wheeler MD, Li X, Froh M, Schemmer P, Yin M, Bunzendaul H, Bradford B, Lemasters JJ (2003, Curr Opin Clin Nutr Metab Care 6(2):229-240; PMID 12589194; paired with SRC-1208). Reviews preclinical/rodent evidence that L-glycine protects against shock, ischemia-reperfusion injury, hepatic/renal toxicants, peptidoglycan-polysaccharide arthritis, and gastric ulcers by activating macrophage glycine-gated chloride channels to suppress Ca2+ influx, ROS, and cytokines and by blocking necrotic membrane pores. Contains no human clinical trials of oral gelatin (10-15 g/day) or rapid days-long pain relief.

## Dependent Claims
- [[CLM-0328 - glycine protective anti inflammatory effects act as antiserotonin]] (`bibliography_inferred`, fidelity: `pending`, in [[gelatin]])
- [[CLM-0641 - glycine alanine nonmetabolic physical lipophilic cytoprote]] (`bibliography_inferred`, fidelity: `pending`, in [[gelatin]])
- [[CLM-0652 - glycine and gelatinous beef broth alleviate gi diseases an]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[gelatin]]) — Duplicate split-reference excerpt of Zhong et al. 2003 (SRC-1208). Supports the preclinical mechanism that L-glycine protects gastric mucosa against chemically and stress-induced ulcers, but provides no human clinical trial evidence for colitis, dysentery, peptic ulcers, or celiac disease—and notably states that L-glycine inhibits gastric secretion, standing in physiological tension with Peat's claim that gelatinous beef broth acts by stimulating digestive juice secretion.
- [[CLM-0653 - gelatin and glycine rapidly relieve arthritic rheumatic an]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[gelatin]]) — Supports preclinical anti-inflammatory activity of L-glycine in experimental rodent peptidoglycan-polysaccharide arthritis via macrophage chloride channels, but Peat extrapolates preclinical high-dose free L-glycine data to claim that 10-15 g/day oral dietary gelatin produces immediate cortisol/aspirin-like relief of chronic human arthritic, rheumatic, and neuropathic pain within days.

## Raw Citations in Peat's Articles
- [[gelatin]] (ref #26): "In recent years, evidence has mounted in favor of the antiinflammatory, immunomodulatory and cytoprotective effects of the simplest amino acid L-glycine." "Glycine protects against shock caused by hemorrhage, endotoxin and sepsis, prevents ischemia/reperfusion and cold storage/reperfusion injury to a variety of tissues and organs including liver, kidney, heart, intestine and skeletal muscle, and diminishes liver and renal injury caused by hepatic and renal toxicants and drugs. Glycine also protects against peptidoglycan polysaccharide-induced arthritis..." and inhibits gastric secretion '....and protects the gastric mucosa against chemically and stress-induced ulcers. Glycine appears to exert several protective effects, including antiinflammatory, immunomodulatory and direct cytoprotective actions. Glycine acts on inflammatory cells such as macrophages to suppress activation of transcription factors and the formation of free radicals and inflammatory cytokines. In the plasma membrane, glycine appears to activate a chloride channel that stabilizes or hyperpolarizes the plasma membrane potential. As a consequence, .... opening of ... calcium channels and the resulting increases in intracellular calcium ions are suppressed, which may account for the immunomodulatory and antiinflammatory effects of glycine. Lastly, glycine blocks the opening of relatively non-specific pores in the plasma membrane that occurs as the penultimate event leading to necrotic cell death."

## Retrieval Search Log
- `pubmed_search.py`: `Zhong Z[au] AND "L-Glycine" AND 2003[dp]` → Resolved verbatim quote in gelatin ref 26 directly to Zhong et al. 2003 (PMID 12589194, DOI 10.1097/00075197-200303000-00013) and verified full PubMed abstract.
- `pubmed_search.py`: `--pmids 12589194` → Verified verbatim abstract match to Zhong et al. (2003, Curr Opin Clin Nutr Metab Care, PMID 12589194).
