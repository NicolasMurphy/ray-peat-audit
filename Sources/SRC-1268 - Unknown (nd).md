---
type: source
source_id: SRC-1268
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: null
pmid: 6097306
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/6097306/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1268: Unknown (n.d.). [The nature of thyroid hormone receptors. Thyroxine- and triiodothyronine-binding proteins of mitochondria] Azimova ShS; Umarova GD; Petrova.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `6097306` | DOI `none` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/6097306/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Parser-split title fragment (part 1 of 3, alongside SRC-1269 and SRC-1270) of Azimova ShS, Umarova GD, Petrova OS, Tukhtaev KR, Abdukarimov A (1984 Sep, Biokhimiia 49(9):1478-1485, PMID 6097306; Russian with verified English PubMed abstract): '[The nature of thyroid hormone receptors. Thyroxine- and triiodothyronine-binding proteins of mitochondria].' The authors reported that rat liver outer mitochondrial membranes and matrix contain a T4/T3-binding protein immunoprecipitated by anti-TBPA antibodies, that inner mitochondrial membranes contain a T3-only protein and a T4-binding TBPA-antigenic protein, and that 125I-TBPA translocated in vivo across the outer membrane to inner mitochondrial membranes and matrix. No measurements of immediate mitochondrial oxygen consumption, nuclear chromatin remodeling, or sex steroids were reported.

## Dependent Claims
- [[CLM-0453 - anti barrier membrane bulk lipophilicity protein entry]] (`explicitly_cited`, fidelity: `extrapolates`, in [[thyroid]]) — Supports Peat's narrow report that Azimova et al. (1984) observed in vivo translocation of 125I-TBPA into rat liver cytoplasm and mitochondrial inner membrane/matrix, but Peat extrapolates far beyond this single Soviet autoradiographic study to declare the semipermeable barrier-membrane and active ion-pump model of the cell invalid.
- [[CLM-0453 - anti barrier membrane bulk lipophilicity protein entry]] (`bibliography_inferred`, fidelity: `pending`, in [[tissue-bound-estrogen]])
- [[CLM-0660 - free hormone hypothesis invalid protein bound and rbc t3 a]] (`bibliography_inferred`, fidelity: `pending`, in [[tissue-bound-estrogen]])
- [[CLM-0661 - hormones act immediately on mitochondria and chromatin not]] (`explicitly_cited`, fidelity: `extrapolates`, in [[thyroid]]) — Supports mitochondrial localization of TBPA-immunoreactive thyroid-hormone-binding proteins in rat liver, but did not demonstrate immediate mitochondrial respiratory activation, generalized nuclear chromatin remodeling, secondary transcriptional recruitment, or non-genomic actions of estrogen and progesterone.

## Raw Citations in Peat's Articles
- [[thyroid]] (ref #23): [The nature of thyroid hormone receptors. Thyroxine- and triiodothyronine-binding proteins of mitochondria] Azimova ShS; Umarova GD; Petrova OS; Tukhtaev KR; Abdukarimov A.
- [[thyroid]] (ref #24): Biokhimiia 1984 Sep;49(9):1478-85. T4- and T3-binding proteins of rat liver were studied. It was found that the external mitochondrial membranes and matrix contain a protein whose electrophoretic mobility is similar to that of thyroxine-binding blood serum prealbumin (TBPA) and which binds either T4 or T3. This protein is precipitated by monospecific antibodies against TBPA. The internal mitochondrial membrane has two proteins able to bind thyroid hormones, one of which is localized in the cathode part of the gel and binds only T3, while the second one capable of binding T4 rather than T3 and possessing the electrophoretic mobility similar to that of TBPA.
- [[thyroid]] (ref #25): Radioimmunoprecipitation with monospecific antibodies against TBPA revealed that this protein also the antigenic determinants common with those of TBPA. The in vivo translocation of 125I-TBPA into submitochondrial fractions was studied. The analysis of densitograms of submitochondrial protein fraction showed that both TBPA and hormones are localized in the same protein fractions. Electron microscopic autoradiography demonstrated that 125I-TBPA enters the cytoplasm through the external membrane and is localized on the internal mitochondrial membrane and matrix.
- [[tissue-bound-estrogen]] (ref #4): Biokhimiia 1984 Sep;49(9):1478-85[The nature of thyroid hormone receptors. Thyroxine- and triiodothyronine-binding proteins of mitochondria] Azimova ShS; Umarova GD; Petrova OS; Tukhtaev KR; Abdukarimov A. T4- and T3-binding proteins of rat liver were studied. It was found that the external mitochondrial membranes and matrix contain a protein whose electrophoretic mobility is similar to that of thyroxine-binding blood serum prealbumin (TBPA) and which binds either T4 or T3. This protein is precipitated by monospecific antibodies against TBPA. The internal mitochondrial membrane has two proteins able to bind thyroid hormones, one of which is localized in the cathode part of the gel and binds only T3, while the second one capable of binding T4 rather than T3 and possessing the electrophoretic mobility similar to that of TBPA. Radioimmunoprecipitation with monospecific antibodies against TBPA revealed that this protein also the antigenic determinants common with those of TBPA. The in vivo translocation of 125I-TBPA into submitochondrial fractions was studied. The analysis of densitograms of submitochondrial protein fraction showed that both TBPA and hormones are localized in the same protein fractions. Electron microscopic autoradiography demonstrated that 125I-TBPA enters the cytoplasm through the external membrane and is localized on the internal mitochondrial membrane and matrix.

## Retrieval Search Log
- `pubmed_search.py`: `Azimova[Author] AND Biokhimiia[Journal]` → Resolved split ref fragments SRC-1268, SRC-1269, and SRC-1270 to single PubMed record PMID 6097306 (Biokhimiia 1984 Sep;49(9):1478-1485) with full English abstract.
