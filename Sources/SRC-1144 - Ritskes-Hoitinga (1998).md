---
type: source
source_id: SRC-1144
first_author: Ritskes-Hoitinga
year: 1998
journal_or_venue: Food Chem Toxicol
source_type: journal_article
doi: 10.1016/s0278-6915(98)00028-3
pmid: 9734717
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9734717/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1144: Ritskes-Hoitinga (1998). The association of increasing dietary concentrations of fish oil with hepatotoxic effects and a higher degree of aorta atherosclerosis in the ad lib.-fed rabbit. Food Chem Toxicol.

## Bibliographic Metadata
- **Authors:** Ritskes-Hoitinga J, Verschuren PM, Meijer GW, Wiersma A, van de Kooij AJ, Timmer WG, Blonk CG, Weststrate JA
- **Year:** `1998` | **Venue:** Food Chem Toxicol
- **Identifiers:** PMID `9734717` | DOI `10.1016/s0278-6915(98)00028-3` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9734717/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Ritskes-Hoitinga J, Verschuren PM, Meijer GW, Wiersma A, van de Kooij AJ, Timmer WG, Blonk CG, Weststrate JA (1998, Food Chem Toxicol 36(8):663-672). Fed female Dutch rabbits 40 en% fat diets containing 0, 1, 10, or 20 en% fish oil, ALA, or LA for 2.5 years. Extreme 10-20 en% fish oil raised AST/ALT/ALP, caused histological liver injury, and increased aortic plaque in correlation with liver pathology. Crucially, blood triacylglycerol levels 'were similar in all groups, and remained constant throughout the study.' Authors concluded high-dose marine n-3 PUFAs may be hepatotoxic specifically to herbivorous rabbits, confounding rabbit atherosclerosis experiments.

## Dependent Claims
- [[CLM-0631 - fish oil lowers serum triglycerides via hepatotoxicity and]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[fishoil]]) — Directly contradicts Peat's claim that 'triglycerides in the blood are decreased because of the fish oil's toxic effects on the liver': although 10-20 en% fish oil caused hepatotoxicity in herbivorous rabbits, blood triacylglycerols did NOT decrease at all ('similar in all groups, and remained constant throughout the study'), negating both the TG-lowering phenomenon and the causal hepatotoxicity-to-hypotriglyceridemia mechanism in that experiment.
- [[CLM-0632 - oxidized cholesterol and fish oil oxidized ldl cause ather]] (`explicitly_cited`, fidelity: `extrapolates`, in [[fishoil]]) — Supports that very-high-dose fish oil (10-20% of energy) increased aortic plaque area in herbivorous rabbits, but authors attributed this to species-specific hepatotoxicity confounding rabbit models (and linoleic-acid-fed rabbits had the lowest serum cholesterol), providing no support for Peat's claim that human fish oil/PUFA intake causes atherosclerosis via acrolein-oxidized LDL.

## Raw Citations in Peat's Articles
- [[fishoil]] (ref #45): Food Chem Toxicol. 1998 Aug;36(8):663-72. The association of increasing dietary concentrations of fish oil with hepatotoxic effects and a higher degree of aorta atherosclerosis in the ad lib.-fed rabbit. Ritskes-Hoitinga J, Verschuren PM, Meijer GW, Wiersma A, van de Kooij AJ, Timmer WG, Blonk CG, Weststrate JA.

## Retrieval Search Log
- `pubmed_search.py`: `Ritskes-Hoitinga[Author] AND 1998[dp] AND fish oil` → Resolved to PMID 9734717 and retrieved complete PubMed abstract.
- `pubmed_search.py`: `--pmids 9734717` → Retrieved verified PubMed metadata, DOI, and full abstract for PMID 9734717 (Ritskes-Hoitinga et al. 1998, Food Chem Toxicol).
