---
type: source
source_id: SRC-2396
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0960-0760(95)00074-a
pmid: 7626480
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/7626480/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 1
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-2396: Unknown (1995). P. Robel, et al., "Biosynthesis and assay of neurosteroids in rats and mice: Functional correlates," J. Steroid Biochem. Mol. Biol. 53(1-6),.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `7626480` | DOI `10.1016/0960-0760(95)00074-a` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/7626480/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`1` sole-source), listed in `2` article(s)

## Verified Source Findings
Robel P, Young J, Corpéchot C, Mayo W, Perché F et al. (1995, J Steroid Biochem Mol Biol 53(1-6):355-360). Reviews rodent de novo brain pregnenolone synthesis (persisting after adrenalectomy + gonadectomy), conversion to progesterone/neurosteroids, DHEA inhibition of aggression, memory enhancement by pregnenolone sulfate (correlating positively with recognition performance in 2-year-old rats), and memory disruption by GABAergic tetrahydroprogesterone. Note: in Peat's 'alzheimers' bibliography ref 36, this citation was accidentally concatenated in the same text block with a second paper—Lange KW & Riederer P (1994, Life Sci 55(25-26):2067-2075, PMID 7997066)—which reviews glutamatergic excitotoxicity in Parkinson's disease and notes that amantadine and memantine act as non-competitive NMDA receptor antagonists (making no mention of water-cage structuring).

## Dependent Claims
- [[CLM-0795 - cholesterol thyroid vitamin a drive protective steroidogen]] (`bibliography_inferred`, fidelity: `extrapolates`, in [[alzheimers2]]) — Supports brain pregnenolone synthesis from cholesterol as precursor to progesterone/pregnenolone sulfate with memory correlates in aged rats, but does not examine thyroid hormone or vitamin A dependence of cholesterol cleavage or adaptive serum cholesterol elevation.
- [[CLM-0818 - noble gases camphor adamantane amantadine structure water]] (`bibliography_inferred`, fidelity: `tangential`, in [[alzheimers]]) — The canonical record SRC-2396 (Robel et al., 1995, PMID 7626480) concerns rodent neurosteroids (pregnenolone, DHEA, progesterone) and has no relevance to noble gases, adamantane, amantadine, or water cages; it was linked solely because Peat concatenated Lange & Riederer (1994, PMID 7997066) into the same bibliography entry (ref 36). Notably, that co-bundled Lange & Riederer (1994) review confirms amantadine's anti-excitotoxic anti-Parkinsonian action specifically via non-competitive NMDA receptor antagonism—not via Peat's conjectured intracellular water-cage structuring.

## Raw Citations in Peat's Articles
- [[alzheimers]] (ref #36): P. Robel, et al., "Biosynthesis and assay of neurosteroids in rats and mice: Functional correlates," J. Steroid Biochem. Mol. Biol. 53(1-6), 355-360, 1995. [Discusses the effects of pregnenolone and progesterone on aggression and learning. The animals which learned most easily had the highest levels of pregnenolone sulfate.] K. W. Lange and P. Riederer, "Glutamatergic drugs in Parkinson's disease," Life Sci. 55(25-26, 2067-2075, 1994. "...excitatory amino acids such as glutamate are involved in the pathophysiological cascade of MPTP...-induced neuronal cell death." "The 1-amino-adamantanes amantadine and memantine have recently been shown to be non-competitive NMDA antagonists and are widely used in Europe as antiparkinsonian agents."
- [[alzheimers2]] (ref #19): P. Robel, et al., "Biosynthesis and assay of neurosteroids in rats and mice: Functional correlates," J. Steroid Biochem. Mol. Biol. 53(1-6), 355-360, 1995. [Discusses the effects of pregnenolone and progesterone on aggression and learning. The animals which learned most easily had the highest levels of pregnenolone sulfate.]

## Retrieval Search Log
- `pubmed_search.py`: `Robel[Author] AND "Biosynthesis and assay of neurosteroids" AND 1995[dp]` → Retrieved verified PubMed abstract, PMID 7626480, and DOI 10.1016/0960-0760(95)00074-a.
- `pubmed_search.py`: `--pmids 7626480` → Verified PMID 7626480 (Robel et al. 1995) and retrieved full PubMed abstract.
- `pubmed_search.py`: `(Lange[au] AND Riederer[au] AND 1994[dp] AND amantadine)` → Resolved co-bundled paper in ref 36: Lange & Riederer 1994 (PMID 7997066, DOI 10.1016/0024-3205(94)00387-4) with full abstract confirming amantadine as a non-competitive NMDA antagonist.
