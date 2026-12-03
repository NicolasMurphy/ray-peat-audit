---
type: source
source_id: SRC-0024
first_author: Brazenor
year: 1982
journal_or_venue: European journal of pharmacology
source_type: journal_article
doi: 10.1016/0014-2999(82)90346-6
pmid: 6126378
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/6126378/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 4
sole_source_claim_count: 1
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0024: Brazenor (1982). Actions of serotonin antagonists on dog coronary artery. European journal of pharmacology.

## Bibliographic Metadata
- **Authors:** Brazenor RM, Angus JA
- **Year:** `1982` | **Venue:** European journal of pharmacology
- **Identifiers:** PMID `6126378` | DOI `10.1016/0014-2999(82)90346-6` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/6126378/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `4` dependent claims (`1` sole-source), listed in `1` article(s)

## Verified Source Findings
Brazenor RM, Angus JA (1982, Eur J Pharmacol 81(4):569-576; PMID 6126378). In vitro study of serotonin antagonists on dog circumflex coronary artery rings. Non-competitive 5-HT antagonism occurred with ergotamine, dihydroergotamine, bromocriptine, lisuride, ergometrine, ketanserin, trazodone, cyproheptadine, and pizotifen, but all EXCEPT ketanserin, cyproheptadine, and pizotifen (and including competitive antagonist methysergide) exhibited intrinsic coronary constrictor activity; authors proposed ketanserin might be most useful in variant angina.

## Dependent Claims
- [[CLM-0101 - platelet derived serotonin vasoconstriction vasospasm blood clotting]] (`bibliography_inferred`, fidelity: `supports`, in [[serotonin-depression-aggression]]) — Supports the vasoconstriction/vasospasm portion by noting platelet-released serotonin may initiate coronary vasospasm in variant angina and showing serotonin-induced contraction of dog coronary artery rings, though platelet aggregation/clotting itself was not assayed.
- [[CLM-0106 - bromocriptine serotonin antagonism]] (`bibliography_inferred`, fidelity: `supports`, in [[serotonin-depression-aggression]]) — Directly shows bromocriptine produced non-competitive antagonism of serotonin concentration-response curves in dog coronary artery rings in vitro, although Peat omits that bromocriptine simultaneously exhibited intrinsic coronary vasoconstrictor (partial agonist) activity and inhibited noradrenaline responses.
- [[CLM-0108 - methysergide serotonin antagonism]] (`bibliography_inferred`, fidelity: `supports`, in [[serotonin-depression-aggression]]) — Directly confirms competitive serotonin antagonism by methysergide in dog coronary arteries (while noting intrinsic coronary vasoconstrictor activity; LSD structural lineage is background chemistry not discussed in the abstract).
- [[CLM-0980 - serotonin histamine acetylcholine pufas cause coronary vas]] (`explicitly_cited`, fidelity: `extrapolates`, in [[autonomic-systems]]) — Supports in vitro antagonism of serotonin-induced canine coronary constriction by silent antagonists (ketanserin, cyproheptadine, pizotifen), but highlights that most ergot antiserotonin drugs actually constrict coronary arteries themselves, provides no human clinical efficacy data for heart or degenerative diseases, and does not test PUFAs or mitochondrial respiration.

## Raw Citations in Peat's Articles
- [[serotonin-depression-aggression]] (ref #24): Eur J Pharmacol 1982 Jul 30;81(4):569-76. Actions of serotonin antagonists on dog coronary artery. Brazenor RM, Angus JA. Serotonin released from platelets may initiate coronary vasospasm in patients with variant angina. If this hypothesis is correct, serotonin antagonists without constrictor activity may be useful in this form of angina. We have investigated drugs classified as serotonin antagonists on dog circumflex coronary artery ring segments in vitro. Ergotamine, dihydroergotamine, bromocriptine, lisuride, ergometrine, ketanserin, trazodone, cyproheptadine and pizotifen caused non-competitive antagonism of serotonin concentration-response curves. In addition, ketanserin, trazodone, bromocriptine and pizotifen inhibited noradrenaline responses in concentrations similar to those required for serotonin antagonism. All drugs with the exception of ketanserin, cyproheptadine and pizotifen showed some degree of intrinsic constrictor activity. Methysergide antagonized responses to serotonin competitively but also constricted the coronary artery. The lack of a silent competitive serotonin antagonist precludes a definite characterization of coronary serotonin receptors at this time. However, the profile of activity observed for the antagonist drugs in the coronary artery differs from that seen in other vascular tissues. Of the drugs tested, ketanserin may be the most useful in variant angina since it is a potent 5HT antagonist, lacks agonist activity and has alpha-adrenoceptor blocking activity.

## Retrieval Search Log
- `pubmed_eutils`: `pmid=6126378` → Verified PMID 6126378, DOI 10.1016/0014-2999(82)90346-6, no PMCID; retrieved full PubMed abstract.
- `search_web`: `"Actions of serotonin antagonists on dog coronary artery" Brazenor Angus 1982 bromocriptine methysergide` → Confirmed European Journal of Pharmacology 1982;81(4):569-576 findings regarding bromocriptine non-competitive antagonism plus intrinsic constrictor activity and alpha-adrenergic blockade.
- `pubmed_search.py`: `--pmids 6126378` → Retrieved verified PubMed record and abstract for Brazenor & Angus (1982, Eur J Pharmacol 81:569-576, PMID 6126378).
