---
type: source
source_id: SRC-3517
first_author: Unknown
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1254/fpj.88.395
pmid: 3817655
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/3817655/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-3517: Unknown (n.d.). reabsorption of Pi and Mg, respectively.".

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `3817655` | DOI `10.1254/fpj.88.395` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/3817655/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Reference-list line-break parser artifact ('reabsorption of Pi and Mg, respectively."') split from the verbatim abstract quotation in SRC-3516 (Yamada & Morohashi, 1986, Nihon Yakurigaku Zasshi 88(5):395-401; PMID 3817655). Resolves identically to SRC-3516.

## Dependent Claims
- [[CLM-0956 - niacinamide aspirin and coffee lower serum and tissue phos]] (`explicitly_cited`, fidelity: `extrapolates`, in [[phosphate-activation-aging]]) — Split-line continuation of SRC-3516 (Yamada & Morohashi, 1986, PMID 3817655); same fidelity assessment—supports rat high-dose salicylate tubular Pi/Mg shifts while extrapolating 200-400 mg/kg rat toxicity doses to routine human aspirin use.

## Raw Citations in Peat's Articles
- [[phosphate-activation-aging]] (ref #58): reabsorption of Pi and Mg, respectively."

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 3817655` → Verified verbatim text 'reabsorption of Pi and Mg, respectively.' inside the abstract of Yamada & Morohashi (1986, PMID 3817655), confirming SRC-3517 is a split-line continuation of SRC-3516.
