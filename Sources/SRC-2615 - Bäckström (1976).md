---
type: source
source_id: SRC-2615
first_author: Bäckström
year: 1976
journal_or_venue: null
source_type: journal_article
doi: 10.1111/j.1600-0404.1976.tb04363.x
pmid: 973554
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/973554/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2615: Bäckström (1976). T. Backstrom, "Epileptic seizures in women related to plasma estrogen and progesterone during the menstrual cycle," Acta Neurol. Scand. 54,.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1976` | **Venue:** Unknown
- **Identifiers:** PMID `973554` | DOI `10.1111/j.1600-0404.1976.tb04363.x` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/973554/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Bäckström T (1976, Acta Neurol Scand 54(4):321-347; PMID 973554). Studied 9 menstrual cycles in 7 women with partial epilepsy; in 6 ovulatory cycles, secondary generalized seizures correlated positively with plasma estrogen/progesterone ratio and negatively with plasma progesterone, while 3 anovulatory cycles had increased seizures on high-estrogen days. (Ref 12 in epilepsy-progesterone also concatenates Bäckström et al. 1984, Acta Neurol Scand 69(4):240-248, PMID 6430018, where 2-h IV progesterone infusion decreased interictal EEG spike frequency in 4/7 women with partial epilepsy, potentially confounded by somnolence in 2 patients.)

## Dependent Claims
- [[CLM-0530 - progesterone controls epilepsy safer than teratogenic anti]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[epilepsy-progesterone]]) — Non-adversarial bibliography-inferred citation in epilepsy-progesterone (ref 12). Accurately reflects hormonal seizure correlations (1976) and acute 2-hour IV progesterone reduction of interictal EEG spikes in 4/7 women (1984), but Peat extrapolates small observational/acute EEG data into broad clinical seizure control, monotherapy replacement of conventional AEDs, and pregnancy safety.
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`bibliography_inferred`, fidelity: `pending`, in [[eclampsia]])

## Raw Citations in Peat's Articles
- [[eclampsia]] (ref #17): T. Backstrom, "Epileptic seizures in women related to plasma estrogen and progesterone during the menstrual cycle," Acta Neurol. Scand. 54, 321-347, 1976.
- [[epilepsy-progesterone]] (ref #12): T. Backstrom, "Epileptic seizures in women related to plasma estrogen and progesterone during the menstrual cycle," Acta Neurol. Scand. 54, 321-347, 1976. (Seizures are more frequent at menstruation and ovulation.) T. Backstrom, et al., "Effects of intravenous progesterone infusion on the epilepsy discharge frequency in women with partial epilepsy," Acta Naurol. Scan. 69(4), 240-248, 1984.

## Retrieval Search Log
- `pubmed_search.py`: `Backstrom[au] AND 1976[dp] AND "Acta Neurol Scand"[ta]` → Retrieved Bäckström 1976 (PMID 973554) full abstract.
- `pubmed_search.py`: `Backstrom[au] AND 1984[dp] AND progesterone` → Retrieved Bäckström et al. 1984 (PMID 6430018) full abstract on acute IV progesterone EEG spike infusion.
