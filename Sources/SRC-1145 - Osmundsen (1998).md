---
type: source
source_id: SRC-1145
first_author: Osmundsen
year: 1998
journal_or_venue: null
source_type: journal_article
doi: 10.1042/bj3310153
pmid: 9512474
pmcid: PMC1219333
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/9512474/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-1145: Osmundsen, et al., 1998

## Bibliographic Metadata
- **Authors:** Osmundsen
- **Year:** `1998` | **Venue:** Unknown
- **Identifiers:** PMID `9512474` | DOI `10.1042/bj3310153` | PMCID `PMC1219333`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/9512474/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Osmundsen H, Braud H, Beauseigneur F, Gresti J, Tsoko M, Clouet P (1998, Biochem J 331(Pt 1):153-160). Studied hepatic mitochondrial lipid metabolism in fed vs fasted male rats treated with EPA or DHA. Hypolipidemia and greater mitochondrial EPA incorporation occurred ONLY in fed rats (fasted rats had hypoglycemia without hypolipidemia). Mitochondria from EPA/DHA-treated rats showed INCREASED respiration on long-chain acyl-CoAs with malonate (though reduced on polyunsaturated acyl-CoAs with malate). Crucially, uncoupled respiration on glutamate, malate, or succinate was lower ONLY in FASTED rats, whereas in FED rats respiratory rates were 'not significantly different from control rates.'

## Dependent Claims
- [[CLM-0460 - pufa and peroxidation products impair mitochondrial cox]] (`explicitly_cited`, fidelity: `pending`, in [[fishoil]])
- [[CLM-0631 - fish oil lowers serum triglycerides via hepatotoxicity and]] (`explicitly_cited`, fidelity: `contradicts/mechanism`, in [[fishoil]]) — Directly contradicts Peat's causal assertion that EPA/DHA lowered blood lipids in fed rats because tissue incorporation 'suppressed mitochondrial respiration': Osmundsen et al. (1998) found that in FED rats (the only state with hypolipidemia), uncoupled mitochondrial respiration on glutamate/malate/succinate was NOT significantly different from controls (and acyl-CoA oxidation with malonate increased), whereas lowered respiration occurred ONLY in FASTED rats where hypolipidemia was absent.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `(Osmundsen[au] AND 1998[dp])` → Resolved PMID 9512474, DOI 10.1042/bj3310153, PMCID PMC1219333, and retrieved verified PubMed abstract for Osmundsen et al. (1998, Biochem J).
