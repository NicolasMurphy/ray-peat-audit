---
type: source
source_id: SRC-2620
first_author: Unknown
year: 1995
journal_or_venue: null
source_type: journal_article
doi: 10.1016/0306-4530(95)00016-x
pmid: 8834095
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/8834095/"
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

# SRC-2620: Unknown (1995). A. J. Roberts and L. D. Keith, "Corticosteroids enhance convulsion susceptibility via central mineralocorticoid receptors," Psychoneuroendoc.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1995` | **Venue:** Unknown
- **Identifiers:** PMID `8834095` | DOI `10.1016/0306-4530(95)00016-x` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/8834095/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Roberts AJ, Keith LD (1995, Psychoneuroendocrinology 20(8):891-902; PMID 8834095). Review of CNS mineralocorticoid receptor (MR) and glucocorticoid receptor (GR) roles in convulsion susceptibility. Explicitly reports that MR mediates excitatory, convulsion-enhancing effects of corticosteroids (tracking circadian corticosterone and MR binding in withdrawal/chemical convulsant models), WHEREAS GR mediates SUPPRESSING effects of corticosteroids on hippocampal excitability, documenting 'opposing actions of central MR and GR.' Progesterone and nocturnal hypoglycemia are not discussed.

## Dependent Claims
- [[CLM-0851 - epilepsy is a metabolic endocrine energy disorder not here]] (`bibliography_inferred`, fidelity: `pending`, in [[epilepsy-progesterone]])
- [[CLM-0855 - corticosteroids mineralocorticoids and glucocorticoids pro]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[epilepsy-progesterone]]) — Own-source contradiction on both phenomenon and mechanism: Peat cites Roberts & Keith (1995) specifically to claim that 'mineralocorticoids and the glucocorticoids, both of which promote seizures,' whereas Roberts & Keith (1995) explicitly state that while MR mediates excitatory/proconvulsant effects, glucocorticoid receptors (GR) mediate SUPPRESSING effects on hippocampal excitability—characterizing central MR and GR as having opposing actions. It also provides no support for Peat's nocturnal hypoglycemia/cortisone or progesterone antagonism claims.

## Raw Citations in Peat's Articles
- [[epilepsy-progesterone]] (ref #34): A. J. Roberts and L. D. Keith, "Corticosteroids enhance convulsion susceptibility via central mineralocorticoid receptors," Psychoneuroendocrinology 20(8), 891-902, 1995. ("...increase corticosterone levels are associated with increased severity of ethanol, pentobarbitol, and diazepam withdrawal. Further work with chemical convulsants suggests that mineralocorticoid receptors mediate excitatory effects of corticosteroids on convulsion susceptibility. The circadian rhythm in convulsion susceptibility varies with the circadian rhythm of plasma corticosterone levels and MR binding." "...MR are substantially bound at rest and maximally occupied during the circadian peak in corticosteroid levels and during stressor exposure, these receptors are implicated in the maintenance of and in changes in the arousal state of animals.") L. Murri, et al., "Neuroendocrine evaluation in catamenial epilepsy," Funct. Neurol. 1(4) 399-403, 1986. "Our data showed a reduction of luteal phase progesterone secretion; an imbalanced secretion of ovarian steroids plays a role in the catamenial exacerbation of epilepsy." S. Bag, et al., "Pregnancy and epilepsy," J. Neurol. 236(5), 311-313, 1989.

## Retrieval Search Log
- `pubmed_search.py`: `Roberts[au] AND Keith[au] AND 1995[dp]` → Resolved and retrieved full PubMed abstract for Roberts & Keith (1995, Psychoneuroendocrinology 20(8):891-902, PMID 8834095).
