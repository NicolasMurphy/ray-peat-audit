---
type: source
source_id: SRC-0435
first_author: Barbara
year: null
journal_or_venue: null
source_type: journal_article
doi: 10.1073/pnas.36.6.344
pmid: 15430309
pmcid: PMC1063197
canonical_url: "https://pubmed.ncbi.nlm.nih.gov/15430309/"
language: null
region_note: null
resolution_method: pubmed_checked_miss
retrieval_status: metadata_only
dependent_claim_count: 2
sole_source_claim_count: 0
listed_in_article_count: 0
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0435: Barbara McClintock

## Bibliographic Metadata
- **Authors:** Barbara
- **Year:** `n.d.` | **Venue:** Unknown
- **Identifiers:** PMID `15430309` | DOI `10.1073/pnas.36.6.344` | PMCID `PMC1063197`
- **URL:** https://pubmed.ncbi.nlm.nih.gov/15430309/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed_checked_miss`)
- **Citation Graph Centrality:** `2` dependent claims (`0` sole-source), listed in `0` article(s)

## Verified Source Findings
Generic bare-name citation ('Barbara McClintock') without a specific bibliographic entry. Maps to Barbara McClintock's landmark maize cytogenetics papers introducing transposable 'controlling elements' (Ac/Ds): McClintock B (1950, Proc Natl Acad Sci U S A 36(6):344-355, PMID 15430309, PMC1063197, 'The origin and behavior of mutable loci in maize'), McClintock B (1951, Cold Spring Harb Symp Quant Biol 16:13-47, PMID 14942727, 'Chromosome organization and genic expression'), and her Nobel lecture (1984, Science 226:792-801, PMID 15739260, 'The significance of responses of the genome to challenge'). None of these MEDLINE records carry abstracts, and PMC XML bulk download for PMC1063197 is publisher-restricted, so primary text was not retrieved directly in this audit.

## Dependent Claims
- [[CLM-0438 - mcclintock stress mobile genes replicated lysenko rejected]] (`explicitly_cited`, fidelity: `unretrievable`, in [[meat-physiology-stress]]) — Peat cites 'Barbara McClintock' generically without naming a specific work, and the corresponding 1950/1951/1984 MEDLINE records lack abstracts and open XML full text (metadata_only); fidelity is scored unretrievable per source-audit protocol. Peer-reviewed historiography (Comfort 1999, PMID 11623812) independently establishes that McClintock's Mendelian chromosomal transposition work neither replicated Trofim Lysenko's anti-genetic claims nor suffered angry rejection until the 1980s.
- [[CLM-0824 - directed mutations rna reverse flow and stress mobilized g]] (`explicitly_cited`, fidelity: `unretrievable`, in [[imprinting]]) — Author-only inline mention ('Barbara McClintock') without a specific paper cited in the bibliography; cannot verify passage-level fidelity against a specific source text.

## Raw Citations in Peat's Articles

## Retrieval Search Log
- `pubmed_search.py`: `McClintock B[au] AND 1984[dp] AND Science[ta]` → Confirmed McClintock (1984) Science Nobel lecture (PMID 15739260, no abstract in PubMed); bare inline author mention lacks a specific cited article.
- `pubmed_search.py`: `McClintock B[au] AND (1950[dp] OR 1951[dp] OR 1984[dp])` → Confirmed MEDLINE bibliographic metadata for McClintock's 1950 PNAS (PMID 15430309), 1951 CSHSQB (PMID 14942727), and 1984 Science Nobel lecture (PMID 15739260); none include abstracts.
- `NCBI PMC efetch`: `db=pmc&id=1063197&retmode=xml` → PMC XML confirmed front-matter metadata only; publisher restricts full-text XML download.
