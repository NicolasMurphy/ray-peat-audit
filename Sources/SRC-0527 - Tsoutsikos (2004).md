---
type: source
source_id: SRC-0527
first_author: Tsoutsikos
year: 2004
journal_or_venue: Biochemical pharmacology
source_type: journal_article
doi: 10.1016/j.bcp.2003.08.025
pmid: 14667942
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/14667942/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: abstract_only
dependent_claim_count: 1
sole_source_claim_count: 0
listed_in_article_count: 2
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0527: Tsoutsikos (2004). Evidence that unsaturated fatty acids are potent inhibitors of renal UDP-glucuronosyltransferases (UGT): kinetic studies using human kidney cortical microsomes and recombinant UGT1A9 and UGT2B7. Biochemical pharmacology.

## Bibliographic Metadata
- **Authors:** Tsoutsikos P, Miners JO, Stapleton A, Thomas A, Sallustio BC, Knights KM
- **Year:** `2004` | **Venue:** Biochemical pharmacology
- **Identifiers:** PMID `14667942` | DOI `10.1016/j.bcp.2003.08.025` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/14667942/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `2` article(s)

## Verified Source Findings
Tsoutsikos et al. (2004, Biochem Pharmacol 67(1):191-199, PMID 14667942). Investigated C2:0-C20:5 fatty acids on 4-methylumbelliferone glucuronidation in human kidney cortical microsomes (HKCM) and recombinant UGT1A9 and UGT2B7. Unsaturated fatty acids across C16:1-C20:5 (spanning monounsaturated palmitoleic C16:1 and oleic acid C18:1 as well as polyunsaturated LA C18:2 and AA C20:4) inhibited 4-MU glucuronidation by 25-93%, with LA (Ki 4.06-6.34 uM) and AA (Ki 0.15 uM in HKCM) acting as potent inhibitors. Framed specifically around renal ischemia impairing renal drug glucuronidation; no estrogen or aging data.

## Dependent Claims
- [[CLM-0463 - oleic acid activates glucuronidation pufa inhibit ugt]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[fats-functions-malfunctions]]) — While confirming in vitro that linoleic and arachidonic acids potently inhibit human renal microsomal UGT1A9/UGT2B7 toward 4-MU, Tsoutsikos et al. explicitly showed unsaturated fatty acids across the entire range C16:1-C20:5—including monounsaturated oleic acid (C18:1)—inhibited UGT by 25-93%, directly negating Peat's proposed dichotomy between activating oleic acid and inhibiting PUFAs (and did not test estrogen elimination or aging).
- [[CLM-0463 - oleic acid activates glucuronidation pufa inhibit ugt]] (`explicitly_cited`, fidelity: `contradicts/both`, in [[unsuitablefats]]) — While confirming in vitro that linoleic and arachidonic acids potently inhibit human renal microsomal UGT1A9/UGT2B7 toward 4-MU, Tsoutsikos et al. explicitly showed unsaturated fatty acids across the entire range C16:1-C20:5—including monounsaturated oleic acid (C18:1)—inhibited UGT by 25-93%, directly negating Peat's proposed dichotomy between activating oleic acid and inhibiting PUFAs (and did not test estrogen elimination or aging).

## Raw Citations in Peat's Articles
- [[fats-functions-malfunctions]] (ref #89): Biochem Pharmacol. 2004 Jan 1;67(1):191-9. Evidence that unsaturated fatty acids are potent inhibitors of renal UDP-glucuronosyltransferases (UGT): kinetic studies using human kidney cortical microsomes and recombinant UGT1A9 and UGT2B7.Tsoutsikos P, Miners JO, Stapleton A, Thomas A, Sallustio BC, Knights KM.
- [[unsuitablefats]] (ref #4): Biochem Pharmacol. 2004 Jan 1;67(1):191-9. Evidence that unsaturated fatty acids are potent inhibitors of renal UDP-glucuronosyltransferases (UGT): kinetic studies using human kidney cortical microsomes and recombinant UGT1A9 and UGT2B7. Tsoutsikos P, Miners JO, Stapleton A, Thomas A, Sallustio BC, Knights KM.

## Retrieval Search Log
- `pubmed_search.py`: `--pmids 14667942` → Retrieved PubMed abstract for Tsoutsikos et al. (2004).
- `pubmed_search.py`: `(Knights[au] OR Miners[au] OR Rowland[au]) AND ("oleic acid" OR "fatty acids") AND (UGT1A9 OR UGT2B7) AND inhib*` → Confirmed via same group's follow-ups (Rowland et al. 2007 PMID 17237258, 2008 PMID 18362158) that oleic, linoleic, and arachidonic acids all inhibit human UGT1A9 and UGT2B7 in albumin-free microsomes.
