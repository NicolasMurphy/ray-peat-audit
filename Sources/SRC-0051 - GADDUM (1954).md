---
type: source
source_id: SRC-0051
first_author: GADDUM
year: 1954
journal_or_venue: British journal of pharmacology and chemotherapy
source_type: journal_article
doi: 10.1111/j.1476-5381.1954.tb00848.x
pmid: 13172437
pmcid: PMC1509436
canonical_url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC1509436/"
language: eng
region_note: null
resolution_method: pubmed
retrieval_status: metadata_only
dependent_claim_count: 3
sole_source_claim_count: 0
listed_in_article_count: 1
tags:
  - ray-peat-audit
  - source
  - journal_article
---

# SRC-0051: GADDUM (1954). Drugs which antagonize 5-hydroxytryptamine. British journal of pharmacology and chemotherapy.

## Bibliographic Metadata
- **Authors:** GADDUM JH, HAMEED KA
- **Year:** `1954` | **Venue:** British journal of pharmacology and chemotherapy
- **Identifiers:** PMID `13172437` | DOI `10.1111/j.1476-5381.1954.tb00848.x` | PMCID `PMC1509436`
- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC1509436/
- **Retrieval Status:** `metadata_only` (resolved via `pubmed`)
- **Language / Region:** eng / Standard
- **Citation Graph Centrality:** `3` dependent claims (`0` sole-source), listed in `1` article(s)

## Verified Source Findings
Gaddum JH & Hameed KA (1954, Br J Pharmacol Chemother 9(2):240–248; PMID 13172437; PMC1509436; DOI 10.1111/j.1476-5381.1954.tb00848.x) is archived as an open-access scanned-image PDF on PMC and confirmed open access on OpenAlex (W1976195294). However, direct programmatic full-text reading was not possible: PubMed has no abstract, PMC E-utilities XML withholds full text ('The publisher of this article does not allow downloading of the full text in XML form'), and the PMC PDF endpoint is behind a client-side proof-of-work gate (not bypassed). Consequently, retrieval_status is strictly recorded as metadata_only and claim fidelities as unretrievable. Peer-reviewed historical coverage in the same journal (Green 2008, Br J Pharmacol 154:1583–1599, PMC2518468, reproducing Figures 3 and 4 directly from Gaddum & Hameed 1954) and Nichols (2016, Pharmacol Rev 68:264–355, PMC4813425) document that Gaddum & Hameed (1954) demonstrated 5-HT contraction of rat/rabbit/guinea-pig uterus and intestine plus rabbit-ear vasoconstriction, showed LSD was the most potent antagonist among eight ergots tested on rat uterus and perfused rabbit ear, proposed multiple 5-HT receptor types, and discussed possible CNS antagonism—while Peat's verbatim CNS quotation in CLM-0160 actually comes from Amin, Crawford & Gaddum (1954, J Physiol 126:596–618).

## Dependent Claims
- [[CLM-0157 - serotonin intestinal smooth muscle vascular contraction]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Direct primary PDF text of PMC1509436 could not be read due to missing XML OCR and a proof-of-work gate on the PMC PDF endpoint (not bypassed) and absent PubMed abstract; secondary peer-reviewed documentation in the same journal (Green 2008, PMC2518468) corroborates that Gaddum & Hameed (1954) demonstrated 5-HT contractions of rat/rabbit/guinea-pig intestine and uterus and vasoconstriction of the perfused rabbit ear.
- [[CLM-0158 - lsd antagonizes serotonin smooth muscle contraction]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Direct primary PDF text of PMC1509436 could not be read due to absent XML full text and a proof-of-work gate on the PMC PDF download (not bypassed); Green (2008, PMC2518468, reproducing Figs 3–4 of Gaddum & Hameed 1954) corroborates that LSD potently antagonized 5-HT in the rat uterus and perfused rabbit ear preparations.
- [[CLM-0160 - lsd mental effects via central serotonin interference]] (`explicitly_cited`, fidelity: `unretrievable`, in [[serotonin-disease-aging-inflammation]]) — Direct primary PDF text of PMC1509436 could not be read due to absent XML full text and a proof-of-work gate on the PMC PDF download (not bypassed). While Nichols (2016, PMC4813425) notes Gaddum & Hameed (1954) proposed central 5-HT blockade as a possible mechanism for LSD's effects, Peat's verbatim quotation ('that the mental effects of lysergic acid diethylamide are due to interference with the normal action of this HT') actually comes from Amin, Crawford & Gaddum (1954, J Physiol 126:596–618).

## Raw Citations in Peat's Articles
- [[serotonin-disease-aging-inflammation]] (ref #23): Brit. J. Pharmacol. 1954, 9, 240, Drugs which antagonize 5-hydroxytryptamine, Gaddum JH, Hameed KA.

## Retrieval Search Log
- `pubmed`: `PMID 13172437 (live efetch verification)` → Verified MEDLINE metadata, DOI 10.1111/j.1476-5381.1954.tb00848.x, and PMCID PMC1509436; no PubMed abstract.
- `pmc`: `efetch db=pmc id=PMC1509436 + HTML inspection` → Confirmed PMC1509436 scanned-PDF record (pp. 240–248); XML withholds full text per publisher restriction, and the PDF endpoint presents a proof-of-work challenge (not bypassed).
- `openalex`: `DOI 10.1111/j.1476-5381.1954.tb00848.x (W1976195294)` → Confirmed is_oa=True pointing to PMC1509436.
- `pmc`: `Green (2008) PMC2518468 & Nichols (2016) PMC4813425 full-text HTML verification` → Read peer-reviewed historical analyses in Br J Pharmacol (reproducing Figs 3–4 of Gaddum & Hameed 1954) and Pharmacol Rev detailing its smooth-muscle 5-HT contraction and LSD antagonism experiments.
