---
type: source
source_id: SRC-1471
first_author: Unknown
year: 1946
journal_or_venue: null
source_type: journal_article
doi: 10.3181/00379727-61-15347
pmid: 20982524
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/20982524/"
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

# SRC-1471: Unknown (1946). A. Lazarow, "Protective effect of glutathione and cysteine against alloxan diabetes in the rat," Proc. Soc. Exp. Biol. & Med. 61, 441-447, 1.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1946` | **Venue:** Unknown
- **Identifiers:** PMID `20982524` | DOI `10.3181/00379727-61-15347` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/20982524/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Lazarow A (1946, Proc Soc Exp Biol Med 61:441-447; PMID 20982524; DOI 10.3181/00379727-61-15347). Primary first-page text excerpt retrieved via OpenAlex confirms that IV neutralized cysteine or glutathione (7.5 mM/kg) given immediately before IP alloxan (200 mg/kg) protected rats from alloxan-induced beta-cell necrosis and diabetes, whereas alanine, glycine, phosphate buffer, ascorbic acid, and succinic acid did NOT protect. Lazarow hypothesized direct chemical reaction of alloxan with sulfhydryl enzymes (such as succinic dehydrogenase), not oxidation of unsaturated fats.

## Dependent Claims
- [[CLM-0703 - protein deficiency sensitizes to diabetes while sulfhydryl]] (`explicitly_cited`, fidelity: `extrapolates`, in [[diabetes]]) — Primary OpenAlex text confirms IV cysteine and glutathione protect rats against acute IP alloxan beta-cell toxicity via sulfhydryl protection (while ascorbic acid failed), but Peat extrapolates this acute chemical antidote against alloxan to clinical diabetes generally and to 'oxidizable unsaturated fats,' which Lazarow did not propose.

## Raw Citations in Peat's Articles
- [[diabetes]] (ref #33): A. Lazarow, "Protective effect of glutathione and cysteine against alloxan diabetes in the rat," Proc. Soc. Exp. Biol. & Med. 61, 441-447, 1946. [While certain doses of cysteine, glutathione, and thioglycolic acid completely prevented alloxan diabetes, it was interesting that all of the rats receiving ascorbic acid became diabetic. To me, this argues for the free radical cause of diabetes, rather than just the sulfhydryl oxidation. Lazarow suggested that succinic dehydrogenase, and various other sulfhydryl enzymes, including those involved in fatty acid oxidation, might be involved.]

## Retrieval Search Log
- `pubmed_search.py`: `Lazarow[au] AND glutathione AND alloxan AND 1946[dp]` → Resolved SRC-1471 to Lazarow (1946, Proc Soc Exp Biol Med, PMID 20982524, DOI 10.3181/00379727-61-15347).
- `OpenAlex`: `https://api.openalex.org/works/https://doi.org/10.3181/00379727-61-15347` → Retrieved 248-word primary opening-page excerpt verifying experimental protocol, SH-enzyme hypothesis, and non-protection by ascorbic acid.
