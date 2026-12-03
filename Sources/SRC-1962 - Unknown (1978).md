---
type: source
source_id: SRC-1962
first_author: Unknown
year: 1978
journal_or_venue: null
source_type: journal_article
doi: 10.1016/s0015-0282(16)43511-9
pmid: 710598
pmcid: null
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/710598/"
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

# SRC-1962: Unknown (1978). Isaac Schiff, et al., "Effects of estriol administration on the hypogonadal woman," Fertil. Steril. 30(3), 278-282, 1978.

## Bibliographic Metadata
- **Authors:** Unknown
- **Year:** `1978` | **Venue:** Unknown
- **Identifiers:** PMID `710598` | DOI `10.1016/s0015-0282(16)43511-9` | PMCID `none`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/710598/
- **Retrieval Status:** `abstract_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `1` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Schiff I, Wentworth B, Koos B, Ryan KJ, Tulchinsky D (1978, Fertil Steril 30(3):278-82; PMID 710598, DOI 10.1016/s0015-0282(16)43511-9). Evaluated oral (8 mg) and vaginal (0.5 mg) estriol in hypogonadal women: 8 mg oral caused ~600-fold conjugation with minimal acute unconjugated rise, zero acute FSH drop, and only 10–15% acute LH drop (after 30 days daily oral 8 mg, FSH fell to 66% and LH to 83% of baseline), whereas vaginal administration bypassed first-pass conjugation to yield higher unconjugated estriol and acute gonadotropin suppression.

## Dependent Claims
- [[CLM-0756 - estriol is potent estrogen promoting breast cancer anti pr]] (`explicitly_cited`, fidelity: `extrapolates`, in [[estriol-des-ddt]]) — Supports partial gonadotropin suppression after 30 days of 8 mg oral estriol and acute suppression with vaginal estriol bypassing first-pass metabolism, but omits Schiff et al.'s central conclusion that rapid ~600-fold hepatic/intestinal conjugation makes oral estriol a weak, inefficient gonadotropin suppressor compared to other natural estrogens (and cites a 5 mg vaginal dose whereas the retrieved abstract specifies 0.5 mg).

## Raw Citations in Peat's Articles
- [[estriol-des-ddt]] (ref #2): Isaac Schiff, et al., "Effects of estriol administration on the hypogonadal woman," Fertil. Steril. 30(3), 278-282, 1978.

## Retrieval Search Log
- `pubmed_search.py`: `Schiff[au] AND estriol[ti] AND 1978[dp]` → Confirmed PubMed record (PMID 710598, DOI 10.1016/s0015-0282(16)43511-9) without PubMed abstract.
- `search_web`: `"10.1016/s0015-0282(16)43511-9" "Effect of estriol administration on the hypogonadal woman" "5 mg" OR "0.5 mg"` → Retrieved verified abstract details via ResearchGate/NIH confirming 0.5 mg vaginal dosing and 8 mg oral dosing (30-day partial suppression to 66% FSH / 83% LH) with extensive ~600-fold oral conjugation.
