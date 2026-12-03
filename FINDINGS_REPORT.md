---
type: report
title: "Ray Peat Corpus Scientific Audit — Final Findings Report"
date: 2026-12-03
corpus_articles: 94
canonical_theses: 823
verified_theses: 823
tags:
  - ray-peat-audit
  - findings-report
---

# Ray Peat Corpus Audit — Final Findings Report

> **Methodological Disclosure (Autonomous LLM Audit — No Human Grading Yet):** This entire audit—thesis extraction, canonicalization, Peat-source verification, modern literature verdicts, all 5 blind calibration drift checks, and report drafting—was executed autonomously by **Gemini 4 Neon** (in Antigravity) querying live PubMed, OpenAlex, openFDA, and primary/regulatory web sources. Initial scoping and steering prompts were drafted with **Claude Opus 5**, and post-run independent external reviews of the published GitHub repository were conducted by **Claude Opus 5.5** (triggering the errata and hardening logged in [`DECISIONS.md`](DECISIONS.md) `DEC-013`). **No human domain expert has independently graded any sample of verdicts.** Consequently, our `90%` blind re-scoring agreement measures *inter-run model consistency*, not verified human-expert ground truth, and `0` errors on `qa_linter.py` validates schema/format/link integrity, not scientific correctness. A blinded human spot-check of `30–50` random verdicts is the highest-leverage next validation step.

**Scope:** Complete end-to-end audit of all **`94` unique English articles** published on `raypeat.com/articles/` (`94/94` Wayback-dated, ~370,000+ words, including the March 1999 scanned PDF *Estrogen Receptors: What Do They Explain?*), canonicalized at thesis grain into **`823` canonical theses** (`4,397` thesis + adduced-evidence occurrences, `4,248` canonical Peat-cited sources), with **`54` background trivia items** tagged separately and **`17` purely rhetorical items** archived.

**Verification Basis:** All **`823 / 823` (`100.0%`) canonical theses** were adjudicated against live primary literature and regulatory documents: **`8,298` verification evidence records** referencing **`7,101` unique live-verified PMIDs**, **`6,616` unique live-verified DOIs**, and **`262` regulator documents** (FDA, EFSA, IARC, WHO, EPA, ORI, NTP), backed by **`6,250` logged searches**. All headline counts, tables, cross-tabulations (5×5 verdict matrix, scope/confidence splits, timing sensitivity bounds, own-source & source-count bucket tables, bare-vs-cited split, 14-domain table, recurrence tiers, all 5 blind drift rows, all 4 chronological quartiles, and saturation milestones), and relative links in this report are checked against [`_data/audit.sqlite`](_data/audit.sqlite) by [`_scripts/verify_report_numbers.py`](_scripts/verify_report_numbers.py) (see [`DECISIONS.md`](DECISIONS.md) `DEC-013` for the errata log fixing two figures hallucinated from memory in the initial commit).

---

## 1. Executive Summary — Starting With the Numbers & Caveats That Cut Against Our Own Framing

Before summarizing where Ray Peat was right or wrong, five empirical and methodological realities cut directly against simplistic headlines—both against Peat's own claims *and* against overstating our own scorecard:

1. **The bare-assertion rate fell sharply from 3 articles to 94—yet passage-level unsupported claims remain nearly half the text.** Early 3-article snapshots suggested `62.4%` bare (micro-claim grain) and `43.0%` bare (3-article re-grained). Across the complete 94-article corpus, **only `18.1%` (`149 / 823`) of canonical theses have zero Peat-cited sources anywhere**, because Peat recycles core theses across his heavily-referenced 2006–2015 essays. Yet at the **passage level on the page**, **`44.4%` (`1,954 / 4,397`) of all occurrences** are asserted bare (`1,677`, `38.1%`) or with vague attribution only (`277`, `6.3%`). Both figures are true simultaneously and measure different units.
2. **"`2.8%` confirmed" is partly an artifact of thesis-level bundling—Peat is rarely *completely* wrong on the raw phenomenon, and rarely completely right.** Outright `refuted` phenomena account for **`24.8%` (`204 / 823`)** of his corpus, while pure `confirmed` phenomena account for **`2.8%` (`23 / 823`)**. The overwhelming center of mass (**`66.6%`, `548 / 823`**) is **`partially_confirmed`**. Two distinct forces produce this distribution: (a) Peat's signature intellectual habit of starting from a genuine biochemical observation and splicing sweeping dietary/clinical extrapolations onto it, **and** (b) our own thesis-level canonicalization (`DEC-001`), which bundles related sub-clauses into compound theses (`partially_confirmed` statements average **`372.5` characters / `5.47` occurrences**, **`+56%` longer** than `confirmed` statements at **`238.8` characters / `3.61` occurrences**). Bundling multiple sub-claims means a thesis with 3 solid sub-claims and 1 overreach lands in `partially_confirmed` rather than `confirmed`.
3. **The Phenomenon–Mechanism Split is the defining fault line of the corpus.** Among the **`695` theses proposing a causal mechanism**, only **`1.2%` (`8 / 695`)** have a `confirmed` mechanism, **`50.6%` (`352 / 695`)** are `partially_right`, and **`48.1%` (`334 / 695`)** have a flatly **`wrong_mechanism`**. Crucially, even restricting to the **`486` theses where the phenomenon IS real or partially real (`confirmed`/`partially_confirmed`) and a mechanism is proposed**, **`32.7%` (`159 / 486`)**—nearly one in three—attach a **`wrong_mechanism`** to a genuine observation.
4. **Our timing rubric structurally leans toward `behind_or_outdated` and against `ahead_of_field`.** Because Wayback Machine first-capture dates are an *upper bound* on when an article was written (`46 / 94` articles cite nothing newer than 6+ years before their Wayback capture; median gap = `6` years), **`118 / 245` (`48.2%`) of `behind_or_outdated` verdicts have `field_consensus_year >= earliest_year`** (`94` fall inside Peat's `[earliest, wayback]` uncertainty window and `24` fall strictly after Wayback). Only **`126 / 823` (`15.3%`)** are unambiguously behind mainstream consensus before Peat's earliest possible writing year. The full sensitivity analysis is in Section 3.
5. **Our blind calibration audits (`n = 50`) show high model consistency (`90%`), lower timing stability (`64%`), and a slight context-effect tilt.** Across 5 blind checkpoints (`50` claims), exact agreement was **`90.0%` (`45/50`)** on Phenomenon, **`89.4%` (`42/47` post-regrain)** on Mechanism, **`88.0%` (`44/50`)** on Own-Source Contradictions, and **`64.0%` (`32/50`)** on Timing. Across the `40` post-regrain blind checks, all `7` primary-axis disagreements shifted **one step more lenient** when an isolated model scored a single claim stripped of neighboring Peat essays (`0` shifted stricter). That indicates thematic-cluster auditors were roughly `1–2%` stricter on borderline calls than a decontextualized reviewer—and again reflects *same-model consistency*, not human-graded accuracy.

### Headline Verdict Snapshot (`n = 823` Canonical Theses)

| Dimension | Headline Result | Exact Disk Count |
| :--- | :--- | :--- |
| **Phenomenon ("Does it happen?")** | `2.8%` confirmed · `66.6%` partially confirmed · `5.7%` mixed · **`24.8%` refuted** · `0.1%` unverifiable | `23` / `548` / `47` / `204` / `1` |
| **Mechanism ("Is his explanation right?")** | Among `695` proposing one (`128` `none_proposed`): **`1.2%` confirmed** · `50.6%` partially right · **`48.1%` wrong mechanism** · `0.1%` plausible untested | `8` / `352` / `334` / `1` |
| **Timing vs. Field** *(see Section 3 rubric caveat)* | `0.1%` ahead · `1.9%` concurrent · `32.1%` citing established · **`29.8%` behind/outdated** (`15.3%` strictly pre-earliest-year) · `36.1%` divergent/no consensus | `1` / `16` / `264` / `245` (`126` strict) / `297` |
| **Own-Source Contradictions (`DEC-005`)** | **`28.2%` of all cited theses** (`28.0%` strictly non-adversarial); **`32.1%` of cited theses with ≥1 retrievable source** (`11.8%` of content-audited links) | `190 / 674` (`189 / 674`); `190 / 592`; `256 / 2,165` links |
| **Bare vs. Cited Accuracy** | Bare theses (`149`) are refuted **`+9.9` percentage points more often** than cited theses (`674`) | `32.9%` (`49/149`) vs. `23.0%` (`155/674`) refuted |

---

## 2. The Dual-Verdict Scorecard: Phenomenon vs. Mechanism

### Full `Phenomenon × Mechanism` Cross-Tabulation (`n = 823` Verified Theses)

| Phenomenon \ Mechanism | `confirmed` | `partially_right` | `wrong_mechanism` | `plausible_untested` | `none_proposed` | **Row Total** | **Share** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`confirmed`** | **2** | 10 | 0 | 0 | 11 | **23** | **2.8%** |
| **`partially_confirmed`** | 6 | **309** | **159** | 0 | 74 | **548** | **66.6%** |
| **`mixed_or_contested`** | 0 | 15 | 18 | 1 | 13 | **47** | **5.7%** |
| **`refuted`** | 0 | 18 | **157** | 0 | 29 | **204** | **24.8%** |
| **`unverifiable`** | 0 | 0 | 0 | 0 | 1 | **1** | **0.1%** |
| **Column Total** | **8** | **352** | **334** | **1** | **128** | **823** | **100.0%** |
| **Share of `695` Proposing Mechanism** | **1.2%** | **50.6%** | **48.1%** | **0.1%** | — | — | — |

### What the Matrix Reveals

1. **Double-confirmed theses (`confirmed × confirmed`) are rare (`2 / 823`, `0.24%`), and pure `confirmed` reflects shorter, single-axis claims:** Only two theses achieve full confirmation on both phenomenon and mechanism: [`CLM-0016`](Claims/CLM-0016%20-%20excess%20serotonin%20promotes%20tissue%20vascular%20fibrosis.md) (excess peripheral serotonin driving carcinoid valvulopathy and vascular fibrosis) and [`CLM-0133`](Claims/CLM-0133%20-%20bcaas%20antiserotonin%20by%20competing%20tryptophan%20uptake.md) (branched-chain amino acids competing with tryptophan via LAT1 for brain entry). Six additional theses achieve `partially_confirmed × confirmed`—getting a canonical biochemical mechanism right (e.g., progesterone antagonizing the mineralocorticoid receptor in [`CLM-0566`](Claims/CLM-0566%20-%20progesterone%20antagonizes%20aldosterone%20superior%20to%20synthetic.md), nutritional immunity iron sequestration in [`CLM-0591`](Claims/CLM-0591%20-%20iron%20regulation%20central%20immune%20defense%20excess%20iron%20increas.md), carbohydrate-induced insulin shifts in the Trp:LNAA ratio in `CLM-0136`, ODC/polyamine activation in `CLM-0429`/`CLM-0432`, and ruminant microbial biohydrogenation in `CLM-0719`) while overclaiming the clinical consequence. Note that `confirmed` statements average `238.8` chars (`3.61` occurrences) vs. `372.5` chars (`5.47` occurrences) for `partially_confirmed` and `357.5` chars (`5.23` occurrences) for `refuted`, confirming that compound thesis bundling compresses the pure `confirmed` rate.
2. **Real phenomenon, wrong explanation (`159` theses, `32.7%` of all `486` mechanism-proposing `confirmed`/`partially_confirmed` claims):** This is the core diagnostic pattern across Peat's corpus. Representative splits include:
   - **Glycine cytoprotection ([`CLM-0641`](Claims/CLM-0641%20-%20glycine%20alanine%20nonmetabolic%20physical%20lipophilic%20cytoprote.md)):** Non-metabolic glycine genuinely blocks hypoxic/lytic cell death—modern cell biology resolved this via plasma-membrane NINJ1 oligomerization blockade (Borges et al. 2022) and canonical glycine-gated Cl⁻ channels—directly refuting Peat's Gilbert Ling "cardinal adsorbent" structured-water explanation (which his own cited papers Wheeler 2000 and Yamashina 2001 also disproved).
   - **Oral sucrose analgesia in newborns ([`CLM-0512`](Claims/CLM-0512%20-%20oral%20sucrose%20honey%20analgesia%20newborns%20adults%20endorphins.md)):** Confirmed in neonatal RCTs, but mediated by lingual sweet-taste gustatory neural afferents—not insulin-driven endorphin BBB transport (his own cited Witt et al. 2000 showed insulin *decreased* central enkephalin analgesia).
   - **Estrogen and Alzheimer's/WHIMS ([`CLM-0816`](Claims/CLM-0816%20-%20estrogen%20exposure%20and%20progesterone%20loss%20increase%20alzheimer.md)):** WHIMS really did show oral CEE+MPA doubled probable dementia in women aged ≥65, yet Peat's universal estrogen-neurotoxicity / progesterone-deficiency mechanism conflicts with surgical-oophorectomy dementia risk and with Experiment 2 of his own cited Frye & Sturgis (1995).
   - **High-altitude longevity and acetazolamide ([`CLM-1034`](Claims/CLM-1034%20-%20high%20altitude%20lower%20oxygen%20pressure%20longevity%20mortality%20an.md)):** Lower ischemic heart disease at altitude and acetazolamide efficacy in acute mountain sickness are real, but high altitude produces **hypocapnia** (lower arterial CO₂) rather than CO₂ retention, and acetazolamide works via renal bicarbonate wasting and metabolic acidosis stimulating ventilation—not by "retaining CO₂."
3. **"Source unretrievable" did NOT become an excuse for "unverifiable":** Although `112` Peat-cited sources were wholly unretrievable and `454` were historical `metadata_only` records, modern primary literature settled **`822 / 823` (`99.9%`)** of canonical theses. Only **`1`** thesis ([`CLM-0518`](Claims/CLM-0518%20-%20ethanol%20antagonizes%20progesterone%20anticancer%20actions.md): ethanol antagonizing progesterone's anticancer actions) remains `unverifiable` due to a genuine lack of modern experimental tests, and only **`1`** thesis ([`CLM-0237`](Claims/CLM-0237%20-%20l%20theanine%20decreased%20brain%20serotonin%20concentration.md): L-theanine decreasing brain serotonin) carries `plausible_untested` on mechanism.
4. **Evidence scope and confidence backing the verdicts (verified directly from `audit.sqlite`):** **`486 / 823` (`59.1%`)** of verdicts rest on `human_rct_or_regulator` evidence, **`191` (`23.2%`)** on `human_observational`, **`124` (`15.1%`)** on `animal_in_vivo`, and **`22` (`2.7%`)** on `in_vitro_only`; **`802 / 823` (`97.4%`)** are rated `high` confidence, **`21` (`2.6%`)** `medium`, and **`0` (`0.0%`)** `low`.

---

## 3. Timing Relative to the Field — Results & Crucial Rubric-Bias Sensitivity Analysis

Every article was bounded between its latest cited reference floor (`earliest_year`) and its Internet Archive Wayback Machine first-capture ceiling (`wayback_upper_year`, `94 / 94` Wayback-dated). Under the `DEC-010` rubric:

| Timing Category | Count | Share | What It Measures (and Caveat) |
| :--- | :---: | :---: | :--- |
| **`ahead_of_field`** | **1** | **0.1%** | Peat's Wayback ceiling preceded mainstream primary/regulatory adoption of a confirmed/partially confirmed finding *(structurally conservative)* |
| **`concurrent`** | **16** | **1.9%** | Peat and mainstream primary/regulatory literature converged in roughly the same timeframe |
| **`citing_established`** | **264** | **32.1%** | Core phenomenon (`confirmed`/`partially_confirmed`) reflects established physiology/pharmacology predating Peat's essay |
| **`behind_or_outdated`** | **245** | **29.8%** | Mainstream literature/regulators had refuted or superseded the claim before Peat's Wayback ceiling *(only **`126` [`15.3%`]** unambiguously preceded Peat's earliest possible writing year — see below)* |
| **`divergent_no_consensus`** | **297** | **36.1%** | Peat advances an idiosyncratic/contrarian synthesis mainstream science never adopted and still treats as unestablished |
| **Total** | **823** | **100.0%** | — |

### Crucial Sensitivity Analysis: Why the Timing Rubric Leans Toward `behind_or_outdated`

Direct database diagnostics expose a genuine asymmetry in how `DEC-010` used Wayback dates:

- **Wide dating windows on Peat's essays:** Across the `83 / 94` articles with dated bibliographies (`11` had no dated references), **`46` articles (`55.4%`) have a gap of ≥6 years** between their latest cited reference (`earliest_year`) and their Wayback Machine first capture (`wayback_upper_year`), with a **median gap of `6` years** (many essays circulated earlier in print newsletters before being posted to `raypeat.com`).
- **Breaking down the `245` `behind_or_outdated` verdicts against Peat's `[earliest_year, wayback_upper_year]` range:**
  - **`126 / 245` (`51.4%`, or `15.3%` of the whole corpus)** are **unambiguously behind consensus** (`field_consensus_year < earliest_year`)—mainstream consensus had already settled against Peat *before* the earliest year he could have written the article.
  - **`118 / 245` (`48.2%`)** have `field_consensus_year >= earliest_year`: **`94`** fall *inside* Peat's `[earliest, wayback]` uncertainty window (so whether consensus preceded Peat depends on whether he wrote the essay closer to its latest citation or its Wayback capture), and **`24`** fall strictly *after* his Wayback capture (scored `behind_or_outdated` because the earliest primary refutation `field_first_primary_year`—which preceded `earliest_year` in `226 / 245` [`92.2%`] of cases—predated Peat, even though formal consensus arrived later). One additional verdict (`1/245`) had `field_consensus_year = NULL`.
- **The mirror-image conservatism on `ahead_of_field`:** Among the `571` `confirmed`/`partially_confirmed` theses, **`143`** have `wayback_upper_year < field_consensus_year` (and `302` have `earliest_year < field_consensus_year`), yet only `1` was scored `ahead_of_field` (and `16` `concurrent`). Most of those `143` legitimately belong in `citing_established` because the auditor logged a *recent meta-analysis* year (e.g., 2016–2024) as `field_consensus_year` for physiology already well established in textbooks decades earlier—**and** scoring against the Wayback ceiling structurally makes `ahead_of_field` far harder to earn than `behind_or_outdated`.
- **Bottom line after sensitivity adjustment:** Even under the strictest lower bound (`126 / 823 = 15.3%` unambiguously behind consensus + `297 / 823 = 36.1%` divergent/unadopted), Peat was predominantly citing older physiology or arguing contrarian/superseded frameworks rather than anticipating mainstream discoveries—**but the raw `0.1% ahead / 29.8% behind` ratio overstates the asymmetry because of the Wayback upper-bound convention.**

### The `1` `ahead_of_field` & `16` `concurrent` Calls

- **The Sole `ahead_of_field` Call — [`CLM-1006`](Claims/CLM-1006%20-%20caffeine%20coffee%20tea%20broad%20anticancer%20protection%20and%20therap.md) (`partially_confirmed` / `partially_right`):** Between `2000–2006` (Wayback `2006-08-10`), while IARC still classified coffee as **Group 2B ("possibly carcinogenic to humans", 1991)**, Peat argued from 1990s rodent chemoprevention studies that coffee/caffeine is non-carcinogenic and protects against liver and skin cancers. A full decade later, IARC Monograph Vol. 116 (Loomis et al. 2016, *Lancet Oncol*, PMID `27318851`) reversed the 1991 classification and documented inverse liver and endometrial cancer associations, reinforced by the *BMJ* umbrella review (Poole et al. 2017, PMID `29167102`). *(Caveat: Peat still overstated the scope, claiming universal protection across breast and lung cancers that large cohorts later found null.)*
- **Notable `concurrent` Calls (`16` total):**
  - **Serotonin-driven organ & valvular fibrosis ([`CLM-0016`](Claims/CLM-0016%20-%20excess%20serotonin%20promotes%20tissue%20vascular%20fibrosis.md), `confirmed`/`confirmed`, 2006):** Aligned right alongside the 2007 *NEJM* pergolide/cabergoline 5-HT₂B valvulopathy trials and FDA withdrawal of pergolide.
  - **St. John's wort serotonin syndrome ([`CLM-0014`](Claims/CLM-0014%20-%20st%20johns%20wort%20causes%20serotonin%20syndrome.md), `confirmed`, 2000–2006)** and **SSRIs/fluoxetine pediatric/young-adult suicidality risk ([`CLM-0021`](Claims/CLM-0021%20-%20fluoxetine%20suicide%20attempt%20rate.md), `partially_confirmed`, 2000–2012 vs. 2004 FDA boxed warning)**.
  - **HRT commercial PR / Wyeth litigation & ghostwriting ([`CLM-0525`](Claims/CLM-0525%20-%20estrogen%20industry%20pr%20campaign%20pricing%20whi%20compounding%20peti.md), `partially_confirmed`, 1997–2006 vs. 2002 WHI & 2009–2010 unsealed Prempro litigation)**.
  - **Dietary protein above the `0.8 g/kg` RDA protecting bone mass and suppressing PTH ([`CLM-0548`](Claims/CLM-0548%20-%20adequate%20animal%20protein%20lowers%20pth%20and%20prevents%20osteoporos.md), `partially_confirmed`/`partially_right`, 2000–2006):** Directly challenged the once-popular "acid-ash / high-protein causes osteoporosis" dogma alongside Kerstetter (2000–2005) and later confirmed by the 2017 NOF systematic review (Shams-White et al., *Am J Clin Nutr*, PMID `28404575`).
  - **Lactate as an angiogenic and immunosuppressive tumor signaling molecule beyond acidity ([`CLM-0471`](Claims/CLM-0471%20-%20lactic%20acid%20excitatory%20inflammatory%20angiogenic%20cancer.md), `partially_confirmed`/`partially_right`, 2006–2007):** Tracked emerging cancer immunometabolism (Fischer et al. 2007 *Blood*; Hirschhaeuser et al. 2011; Colegio et al. 2014 *Nature*), even while his own cited Uchida & Murao (1975) contradicted his nerve-excitation sub-claim.
  - **Neural chromatic adaptation compensating for age-related lens yellowing ([`CLM-0874`](Claims/CLM-0874%20-%20age%20related%20lens%20browning%20is%20benign%20drying%20compensated%20by.md), `partially_confirmed`/`partially_right`, 1997–2007 vs. Delahunt/Werner 2004–2005)**, plus `CLM-0412` (progesterone mitochondrial neuroprotection in animal TBI models—though human ProTECT III/SyNAPSe Phase 3 RCTs later failed), `CLM-0594` (brain iron/ferroptosis in neurodegeneration), `CLM-0626` / `CLM-0630` / `CLM-0638` (FDA fish-oil GRAS history, null omega-3 depression cohorts, and forage-fish ecological stress), `CLM-0740` / `CLM-0846` (aspirin neuroinflammation hypotheses—later largely null in ASPREE/MS trials), `CLM-0972` (injury-primed endogenous regeneration), and `CLM-1061` (usage-based critique of Chomsky's Universal Grammar).

---

## 4. Own-Source Contradictions: How Often Peat's Own Citations Undercut Him

Under `DEC-005`, `citation_fidelity = 'contradicts'` was reserved **strictly** for sources whose own empirical data or authors' conclusions **directly negate** the direction of Peat's claim (`phenomenon`), **directly rule out** his proposed causal mechanism (`mechanism`), or **both** (`both`). Selective extrapolation (`1,380` links), tangential cites (`119`), non-inverting misrepresentations (`96`), and explicit adversarial citations where Peat openly argues *against* a cited paper were excluded.

### Exact Corpus-Wide Contradiction Rates

| Metric / Denominator | Count | Rate | Notes |
| :--- | :---: | :---: | :--- |
| **Cited theses with ≥1 contradicting own source (raw DB)** | **`190 / 674`** | **`28.2%`** | `75` `mechanism` · `70` `both` · `45` `phenomenon` |
| **Strictly non-adversarial cited theses (excl. 1 Wave-3 edge case `CLM-0718`)** | **`189 / 674`** | **`28.0%`** | Pre-clarification Wave 3 scored 2 adversarial cites on `CLM-0718` |
| **Cited theses with ≥1 retrievable content-audited source (testable pool)** | **`190 / 592`** (`189 / 592`) | **`32.1%`** (`31.9%`) | Excludes `78` cited theses whose audited sources were all `unretrievable`/`metadata_only` + `4` Wave-2 theses (`CLM-0138`, `CLM-0422`, `CLM-0445`, `CLM-0451`) that accrued links post-verification |
| **All `823` canonical theses (incl. `149` bare `not_applicable`)** | `190 / 823` | `23.1%` | — |
| **Content-audited `claim → source` links (excl. unretrievable & unaudited overflow)** | **`256 / 2,165`** | **`11.8%`** | Axis split: `116` `mechanism` (`45.3%`), `73` `both` (`28.5%`), `67` `phenomenon` (`26.2%`) |
| **All audited `claim → source` links (incl. `632` unretrievable)** | `256 / 2,797` | `9.2%` | Full link fidelity: `314` `supports` (`11.2%`), `1,380` `extrapolates` (`49.3%`), `256` `contradicts` (`9.2%`), `96` `misrepresents` (`3.4%`), `119` `tangential` (`4.3%`), `632` `unretrievable` (`22.6%`); plus `2,239` unaudited overflow links (`1,836` `pending` source records under `DEC-011` hub cap) |

### Why `28.2%` (`32.1%` of Testable Cited Theses) Is a Conservative Lower Bound

Stratifying cited theses by how many Peat sources are attached exposes the exact sampling geometry:

| Peat Sources Linked to Thesis | Theses (`n`) | Avg. Audited Retrievable Sources | Contradicted Theses | Contradiction Rate |
| :--- | :---: | :---: | :---: | :---: |
| `1` source | 124 | 0.70 | 11 | **8.9%** |
| `2–3` sources | 161 | 1.69 | 23 | **14.3%** |
| `4–6` sources | 136 | 3.83 | 56 | **41.2%** |
| `7–15` sources | 171 | 4.93 | 73 | **42.7%** |
| `16+` sources *(hub cap = 6)* | 82 | 4.70 | 27 | **32.9%** |

When we inspect **4 or more** attached sources (`4–6` and `7–15` buckets), **over `41–43%` of Peat's theses contain at least one own-source contradiction**—closely matching an independent `~11.8%` per-source contradiction hazard (`1 - (1 - 0.118)^4 ≈ 39.5%`). Because `2,239` overflow links (`1,836` `pending` sources) on super-hub claims were not audited under the `max_sources_per_claim = 6` cap, `78` cited theses had only unretrievable/metadata-only references, and `4` Wave-2 theses accrued links after verification, `28.2%` (`32.1%` testable) is a conservative lower bound.

### Two Documented Citation Pathologies (Verified Verbatim Against PubMed Abstracts)

1. **Selective Excerpting / Truncation Omitting Qualifying Clauses (4 Verbatim-Checked Cases):**
   - **[`CLM-0900`](Claims/CLM-0900%20-%20amniotic%20fluid%20embolism%20false%20misnomer%20for%20preventable%20sho.md) ← `SRC-3016` (Tersenov et al. 1989, PMID `2712221`):** Arguing that intravenous amniotic fluid is harmless and "amniotic fluid embolism" is a criminal misnomer, Peat's bibliography ends with: *“An ultracentrifugation study has shown thromboplastin to be the only blood coagulating agent, present in the amniotic fluid (AF). Its AF level shows no correlation to the rate of intrapartum or early postpartum thrombohemorrhagic complications....”* The full PubMed abstract continues immediately after Peat's `....` with: **“...which may rather be related to the AF volume penetrating into the bloodstream. AF thromboplastin has also been shown to have an antiheparin activity.”** *(Precision note: the abstract mentions neither lethality nor DIC, and genuinely reports that AF thromboplastin concentration did not correlate with complications—yet the omitted continuation directly undercuts Peat's claim that amniotic fluid entering the bloodstream is harmless.)*
   - **[`CLM-0816`](Claims/CLM-0816%20-%20estrogen%20exposure%20and%20progesterone%20loss%20increase%20alzheimer.md) ← `SRC-2442` (Frye & Sturgis 1995, PMID `7582815`):** In `alzheimers2`, Peat summarizes Frye & Sturgis in brackets as *“[Female rats take longer to acquire a spatial task during behavioral estrus.]”*—omitting the rest of the paper's opening sentence: **“...when GABA-active progesterone and metabolites are elevated.”** The study never tested estrogen. Its full two-experiment design yielded route-dependent results for the progesterone metabolite allopregnanolone (THP): in **Experiment 1** (subcutaneous injection), peripheral THP (`3.2` and `6.4 mg/kg` s.c.) *improved* Morris water-maze acquisition speed and distance (with `3.2 mg/kg` raising Y-maze percent correct and `6.4 mg/kg` increasing Y-maze latency), whereas in **Experiment 2** (direct central ICV implants), THP *impaired* both Morris water-maze and Y-maze performance while DHEAS improved them.
   - **[`CLM-1007`](Claims/CLM-1007%20-%20caffeine%20does%20not%20cause%20fibrocystic%20breast%20disease%20refutin.md) ← `SRC-3827` (Welsch & VanderPloeg 1994, PMID `7884647`):** Peat prints the paper's full title (which itself states *“a function of increased corticosterone”*) and quotes the abstract through the `p < 0.001` mammary lobulo-alveolar enhancement, stopping before the concluding sentences showing that **only corticosterone (`p < 0.001`)**—out of six measured hormones—increased and mediated the effect (while Peat's essay body argues for a direct breast-cell cAMP mechanism, which his neighboring cite `SRC-3826`, VanderPloeg et al. 1992, PMID `1625188`, also ruled out via direct mammary implants).
   - **[`CLM-0864`](Claims/CLM-0864%20-%20cataract%20surgery%20commercial%20incentives%20discourage%20preventi.md) ← `SRC-2712` (Sasaki et al. 2000, PMID `11053998`):** Following his sentence *“The easy money in lens surgery has obviously discouraged professional interest in preventing cataracts,”* Peat quotes Sasaki et al. as *“‘… Clinicians have even developed the opinion that lens and cataract research is no longer necessary to overcome cataract blindness.’”*—replacing the opening clause **“On the basis of the success of the cataract surgery at the present time”** with an ellipsis.

2. **Reliance on Retracted or ORI-Falsified Papers (3 Live-Confirmed Retractions):**
   - **[`CLM-0754`](Claims/CLM-0754%20-%20environmental%20estrogenic%20pollutants%20synergize%20cause%20wildli.md) ← `SRC-1953` (Arnold, McLachlan et al., 1996, *Science*, PMID `8633243`):** Peat cites the "1000 times as potent" pesticide-estrogen synergy claim years after McLachlan formally **retracted** the paper in *Science* (1997, PMID `9254413`) and the U.S. HHS Office of Research Integrity (2001) found Steven Arnold guilty of data falsification.
   - **[`CLM-0360`](Claims/CLM-0360%20-%20estrogen%20collagen%20formation.md) ← `SRC-1735` (Campisi et al., 2008, PMID `18041095`):** Retracted in 2025 for image duplication/manipulation (PMID `40260576`; even prior to retraction it studied rat astroglial transglutaminase, not breast/tendon collagen).
   - **[`CLM-0587`](Claims/CLM-0587%20-%20endotoxin%20fasted%20exercise%20biophysical%20water%20uptake%20aerobic.md) ← `SRC-1016` (Minutoli et al., 2008, PMID `18555988`):** Retracted in 2025 (*Eur J Pharmacol*, PMID `39676001`; previously tested 20 mg/kg lethal i.p. LPS shock rather than exercise/fasting endotoxin).

---

## 5. Bare vs. Cited Theses: Citation Hygiene Predicts Accuracy

| Subset | `n` | `confirmed` | `partially_confirmed` | `mixed` | **`refuted`** | **`wrong_mechanism`** *(of proposing)* | `citing_established` | `behind` + `divergent` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bare (`0` cited sources)** | **149** (`18.1%`) | 3 (`2.0%`) | 89 (`59.7%`) | 8 (`5.4%`) | **49 (`32.9%`)** | **58 / 107 (`54.2%`)** | 43 (`28.9%`) | 104 (`69.8%`) |
| **Cited (`≥1` cited source)** | **674** (`81.9%`) | 20 (`3.0%`) | 459 (`68.1%`) | 39 (`5.8%`) | **155 (`23.0%`)** | **276 / 588 (`46.9%`)** | 221 (`32.8%`) | 438 (`65.0%`) |
| **All Canonical Theses** | **823** | **23 (`2.8%`)** | **548 (`66.6%`)** | **47 (`5.7%`)** | **204 (`24.8%`)** | **334 / 695 (`48.1%`)** | **264 (`32.1%`)** | **542 (`65.9%`)** |

When Peat asserts a thesis with **zero linked sources**, it is **refuted nearly 10 percentage points more often (`32.9%` vs. `23.0%`)** and carries a wrong mechanism `7.3` points more often (`54.2%` vs. `46.9%`). Yet having citations is far from a guarantee of soundness—cited theses still fail on mechanism `46.9%` of the time and run directly into their own cited data `28.2%` (`32.1%` testable) of the time.

---

## 6. Domain Pillar & Core-Hub Scorecard

### Performance Across Ray Peat's 14 Thematic Domains

*Classification caveat:* Each thesis is assigned to a single domain via the first-match regex priority list (`classify_topic`) in [`_scripts/build_clustered_wave.py`](_scripts/build_clustered_wave.py) (ordered `eyes_light` → `thyroid` → `pufa_fats` → `estrogen_repro` → `progesterone_steroids` → `cancer_radiation` → `calcium_bone_salt` → `sugar_metabolism` → `brain_neuro` → `water_membranes_cellbio` → `serotonin_stress_autonomic` → `diet_pharma` → `history_institutions` → `general_physiology`, with `claim_type = historical_institutional` routed to `history_institutions` first). Multi-domain theses (e.g., linking serotonin and thyroid) land in whichever rule matches first, so cross-domain contrasts such as Thyroid (`37.5%` refuted) vs. Serotonin (`12.5%` refuted) depend partly on that rule order.

| Thematic Pillar | Theses (`n`) | Confirmed | Partially Confirmed | **Refuted (%)** | **Wrong Mechanism** | **Own-Source Contradiction (of Cited)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Thyroid** | 104 | 1 | 62 | **39 (`37.5%`)** | **62** (`59.6%` of all) | `27 / 83` (**`32.5%`**) |
| **PUFAs & Fats** | 110 | 0 | 65 | **38 (`34.5%`)** | **45** (`40.9%`) | `28 / 95` (**`29.5%`**) |
| **Brain & Neurodegeneration** | 35 | 1 | 20 | **11 (`31.4%`)** | **17** (`48.6%`) | `9 / 28` (**`32.1%`**) |
| **Calcium, Bone & Salt** | 64 | 1 | 44 | **16 (`25.0%`)** | 22 (`34.4%`) | `17 / 54` (**`31.5%`**) |
| **Diet & Pharma** | 33 | 1 | 23 | **8 (`24.2%`)** | 9 (`27.3%`) | `5 / 23` (`21.7%`) |
| **Cancer & Radiation** | 58 | 3 | 33 | **14 (`24.1%`)** | **27** (`46.6%`) | `14 / 50` (`28.0%`) |
| **Estrogen & Reproduction** | 134 | 3 | 93 | **31 (`23.1%`)** | **63** (`47.0%`) | `40 / 113` (**`35.4%`**) |
| **Sugar & Metabolism** | 61 | 2 | 44 | **13 (`21.3%`)** | 26 (`42.6%`) | `13 / 54` (`24.1%`) |
| **General Physiology** | 32 | 4 | 19 | 6 (`18.8%`) | 8 (`25.0%`) | `2 / 21` (`9.5%`) |
| **Eyes, Cataracts & Light** | 35 | 0 | 27 | 6 (`17.1%`) | 16 (`45.7%`) | `9 / 31` (`29.0%`) |
| **Progesterone & Steroids** | 50 | 0 | 39 | 8 (`16.0%`) | 19 (`38.0%`) | `14 / 39` (**`35.9%`**) |
| **History & Institutions** | 46 | 2 | 36 | 7 (`15.2%`) | 2 (`4.3%`) | `3 / 37` (`8.1%`) |
| **Serotonin, Stress & Autonomic** | 56 | **5** | 38 | **7 (`12.5%`)** | 16 (`28.6%`) | `9 / 41` (`22.0%`) |
| **Water, Membranes & Cell Bio** *(residual)* | 5 | 0 | 5 | 0 (`0.0%`) | 2 (`40.0%`) | `0 / 5` (`0.0%`) |

**Key Domain Pattern:** Peat's **highest accuracy** is in **Serotonin/Stress/Autonomic** (`12.5%` refuted, `5` full confirmations) and **History & Institutions** (`15.2%` refuted, `8.1%` own-source contradiction—his institutional critiques of pharma ghostwriting, observational healthy-user bias, and editorial conflicts are far better grounded than his cellular biophysics). Conversely, his **three signature clinical pillars—Thyroid (`37.5%` refuted), PUFAs & Fats (`34.5%` refuted, `0` confirmed), and Estrogen/Progesterone (`35.4%–35.9%` own-source contradiction rate)**—suffer his worst failure and self-contradiction rates.

### How Peat's Core Load-Bearing Pillars Held Up (`33` Theses Repeated Across `8–16` Articles)

Stratifying by recurrence across the 94 articles shows that Peat's most-repeated foundational claims did *not* fare better than his one-off remarks:

- `1` article (`n=462`): `27.3%` refuted | `47.9%` wrong mechanism | `26.6%` own-source contradiction
- `2–3` articles (`n=220`): `21.8%` refuted | `50.8%` wrong mechanism | `27.5%` own-source contradiction
- `4–7` articles (`n=108`): `19.4%` refuted | `46.6%` wrong mechanism | `34.0%` own-source contradiction
- **`8+` articles — Peat's Core Load-Bearing Hubs (`n=33`):** **`27.3%` (`9/33`) outright `refuted`**, `37.0%` (`10/27`) `wrong_mechanism`, and **`30.3%` (`10/33`) contradicted by his own cited sources**.

Among his **most-repeated foundational pillars** (each asserted across 9 to 16 essays), **`8` of the top `20` are flatly `refuted` with `wrong_mechanism`**:
- [`CLM-0415`](Claims/CLM-0415%20-%20unsaturated%20oils%20pufas%20inhibit%20thyroid%20displace%20cardiolipi.md) (**#1 most-repeated thesis, `16` articles**): PUFAs inhibit thyroid & mitochondrial respiration and drive diabetes/cancer → **`refuted` / `wrong_mechanism`**
- [`CLM-0453`](Claims/CLM-0453%20-%20anti%20barrier%20membrane%20bulk%20lipophilicity%20protein%20entry.md) (`13` articles): Rejection of semipermeable plasma membrane & Na⁺/K⁺-ATPase pump → **`refuted` / `wrong_mechanism`** (`3` own-source contradictions)
- [`CLM-0047`](Claims/CLM-0047%20-%20receptor%20theory%20invalid%20due%20to%20membrane%20theory.md) (`12` articles): Rejection of specific receptor-ligand theory → **`refuted` / `wrong_mechanism`**
- [`CLM-0448`](Claims/CLM-0448%20-%20endogenous%20sfa%20omega9%20support%20cell%20structure%20and%20energy.md) (`11` articles): Endogenous SFA/Mead acid eliminates dietary PUFA essentiality → **`refuted` / `wrong_mechanism`**
- [`CLM-0711`](Claims/CLM-0711%20-%20pufa%20inhibit%20proteolytic%20enzymes%20impairing%20digestion%20fibri.md) (`10` articles): PUFAs globally inhibit proteolysis & thyroid colloid release → **`refuted` / `wrong_mechanism`**
- [`CLM-0647`](Claims/CLM-0647%20-%20estrogen%20drives%20chronic%20lipolysis%20hepatic%20lipogenesis%20and.md) (`10` articles): Estrogen drives chronic lipolysis, FFA elevation & fatty liver → **`refuted` / `wrong_mechanism`**
- [`CLM-0490`](Claims/CLM-0490%20-%20pufa%20not%20essential%20burr%20efad%20micronutrient%20deficiency.md) (`9` articles): Burr & Burr EFAD was actually B-vitamin deficiency → **`refuted` / `wrong_mechanism`**
- [`CLM-0578`](Claims/CLM-0578%20-%20hypothyroidism%20lowers%20co2%20and%20estrogen%20causes%20respiratory.md) (`9` articles): Hypothyroidism produces hypocarbia and acute respiratory alkalosis → **`refuted` / `wrong_mechanism`** (`1` own-source contradiction)

---

## 7. Individual Findings Worth Your Attention

### A. Ray Peat's Best Calls (10 Strongest Hits Across the Corpus)

1. **Coffee, Caffeine, and Site-Specific Cancer Protection — Ahead of IARC by a Decade ([`CLM-1006`](Claims/CLM-1006%20-%20caffeine%20coffee%20tea%20broad%20anticancer%20protection%20and%20therap.md) | `partially_confirmed` / `partially_right` / `ahead_of_field`):** Argued in `2000–2006`—while IARC's 1991 Group 2B "possibly carcinogenic" label stood—that coffee/caffeine is non-carcinogenic and protects against liver and skin cancers. Validated by IARC Monograph Vol. 116 (Loomis et al. 2016, PMID `27318851`) and Poole et al. (2017 *BMJ*, PMID `29167102`), though Peat overclaimed universal breast/lung protection.
2. **Excess Peripheral Serotonin Driving Organ & Cardiac Valvular Fibrosis ([`CLM-0016`](Claims/CLM-0016%20-%20excess%20serotonin%20promotes%20tissue%20vascular%20fibrosis.md) | `confirmed` / `confirmed` / `concurrent`):** One of only two double-confirmed theses in the corpus. Peat's 2006 emphasis on peripheral serotonin as a direct profibrotic/valvulopathic mediator stood squarely alongside the 2007 *NEJM* 5-HT₂B valvulopathy trials and regulatory withdrawals of serotonergic agonists (Connolly et al. 1997, PMID `9271479`; Zanettini/Schade 2007).
3. **Healthy-User Selection Bias Confounding Observational HRT Cardiovascular Benefits ([`CLM-0781`](Claims/CLM-0781%20-%20observational%20estrogen%20health%20benefits%20confounded%20by%20healt.md) | `confirmed` / `none_proposed` / `citing_established`) & Commercial HRT PR ([`CLM-0525`](Claims/CLM-0525%20-%20estrogen%20industry%20pr%20campaign%20pricing%20whi%20compounding%20peti.md) | `partially_confirmed` / `concurrent`):** Peat accurately nailed why decades of observational estrogen-heart-protection studies collapsed in HERS (Hulley et al. 1998, PMID `9718051`) and WHI (Rossouw et al. 2002, PMID `12117397`), and accurately documented Wyeth's aggressive medical-PR ghostwriting later exposed in unsealed Prempro litigation.
4. **Adequate Dietary Protein (>0.8 g/kg) Suppressing PTH & Preserving Bone ([`CLM-0548`](Claims/CLM-0548%20-%20adequate%20animal%20protein%20lowers%20pth%20and%20prevents%20osteoporos.md) | `partially_confirmed` / `partially_right` / `concurrent`):** At a time (`2000–2006`) when mainstream nutrition popularizers still warned that animal protein "leached calcium from bone," Peat accurately highlighted Kerstetter's low-protein secondary hyperparathyroidism studies (PMID `10871576`, `15546911`)—a view later canonized by the National Osteoporosis Foundation meta-analysis (Shams-White et al. 2017, PMID `28404575`).
5. **Lactate as an Angiogenic & Immunosuppressive Tumor Signal Beyond Acidity ([`CLM-0471`](Claims/CLM-0471%20-%20lactic%20acid%20excitatory%20inflammatory%20angiogenic%20cancer.md) | `partially_confirmed` / `partially_right` / `concurrent`):** Writing in `2006–2007`, Peat emphasized that tumor lactate is not merely passive metabolic waste or H⁺ acidity, but an active angiogenic, pro-migratory, and T-cell-suppressing signal—converging right as cancer immunometabolism established HIF-1α stabilization and cytotoxic T-cell inhibition by lactate (Fischer et al. 2007, PMID `17255361`; Hirschhaeuser et al. 2011, PMID `22084445`).
6. **Inverse Regulation of Serum Cholesterol by Thyroid Status ([`CLM-0489`](Claims/CLM-0489%20-%20serum%20cholesterol%20inversely%20regulated%20by%20thyroid%20rate.md) | `confirmed` / `partially_right` / `citing_established`):** Repeated across 7 essays and solidly confirmed from Turner (1938, PMID `19870701`) through modern clinical meta-analyses (Kotwal et al. 2020, PMID `32954428`; Sinha et al. 2018)—even though modern endocrinology traces the mechanism primarily to hepatic T3 upregulation of LDLR/SREBP-2 clearance rather than steroidogenic cholesterol conversion.
7. **BCAAs Competing With Tryptophan for Brain Entry ([`CLM-0133`](Claims/CLM-0133%20-%20bcaas%20antiserotonin%20by%20competing%20tryptophan%20uptake.md) | `confirmed` / `confirmed` / `citing_established`):** The second double-confirmed thesis—accurately invoking Fernstrom & Wurtman's (1972, PMID `5077329`) competitive LAT1 amino-acid transport physiology.
8. **Refutation of A. V. Hill's Classic "Oxygen Debt = Lactic Acid" Textbook Doctrine ([`CLM-1035`](Claims/CLM-1035%20-%20refutation%20of%20av%20hill%20oxygen%20debt%20equals%20lactic%20acid%20doctr.md) | `confirmed` / `partially_right` / `citing_established`):** Accurately picked up George Brooks' landmark dismantlement (1971–1984, PMID `4323901`, `6369064`) of the classic textbook oxygen-debt equation in favor of EPOC and thermal/catecholaminergic drivers.
9. **Local Extraglandular / Intracrine Estrogen Synthesis in Inflamed & Adipose Tissue ([`CLM-0722`](Claims/CLM-0722%20-%20tissue%20estrogen%20synthesis%20and%20reactivation%20via%20aromatase%20c.md) | `partially_confirmed` / `partially_right` / `citing_established`, `12` articles) & Estriol's True Estrogenic Potency ([`CLM-0756`](Claims/CLM-0756%20-%20estriol%20is%20potent%20estrogen%20promoting%20breast%20cancer%20anti%20pr.md) | `partially_confirmed` / `partially_right`):** Peat correctly emphasized intracrine aromatase/sulfatase activation in inflamed/adipose tissues (Simpson 1997, Bulun 1999) and correctly pushed back against alternative-medicine claims that estriol is a "safe, weak anti-estrogen" (chronic oral estriol triples endometrial cancer risk: Weiderpass et al. 1999 *Lancet*; 2008 FDA enforcement).
10. **Neural Chromatic Adaptation to Age-Related Lens Yellowing ([`CLM-0874`](Claims/CLM-0874%20-%20age%20related%20lens%20browning%20is%20benign%20drying%20compensated%20by.md) | `partially_confirmed` / `partially_right` / `concurrent`) & Serotonergic Cardiac Arrhythmias / St. John's Wort Serotonin Syndrome ([`CLM-0791`](Claims/CLM-0791%20-%20serotonergic%20drugs%20cause%20cardiac%20arrhythmias%20qt%20prolongati.md), [`CLM-0014`](Claims/CLM-0014%20-%20st%20johns%20wort%20causes%20serotonin%20syndrome.md) | both `confirmed`):** Sharp pulls from vision science (Delahunt/Werner 2004–2005, PMID `15518204`) and clinical pharmacovigilance (2012 FDA citalopram QTc warning; Fugh-Berman 2000 *Lancet*, PMID `10675182`).

### B. Ray Peat's Worst Calls (12 Defining Refutations, Own-Source Inversions & Citation Failures)

1. **PUFAs Cause Hypothyroidism, Diabetes, Cancer & Mitochondrial Collapse ([`CLM-0415`](Claims/CLM-0415%20-%20unsaturated%20oils%20pufas%20inhibit%20thyroid%20displace%20cardiolipi.md), `16` articles; [`CLM-0685`](Claims/CLM-0685%20-%20pufa%20and%20free%20fatty%20acids%20damage%20beta%20cells%20efad%20and%20satur.md), `4` articles, `3` own-source contradictions | `refuted` / `wrong_mechanism`):** Peat's single most-repeated thesis is inverted by human feeding-trial meta-analyses: replacing saturated fat with PUFAs *improves* insulin sensitivity, HbA1c, and HOMA-IR (Imamura et al. 2016 *PLoS Med*, PMID `27434027`), lowers T2D incidence (Mousavi et al. 2021 *Diabetes Care*, PMID `34417277`), and shows null human cancer risk (Hanson et al. 2020, PMID `32114592`). On `CLM-0685`, his own cited Houssay & Martínez (1947, `SRC-1322`) showed **saturated ox fat** worsened alloxan diabetes alongside lard, contradicting his SFA-protection claim.
2. **Rejection of the Lipid-Bilayer Membrane, Ion Pumps & Receptor-Ligand Theory ([`CLM-0453`](Claims/CLM-0453%20-%20anti%20barrier%20membrane%20bulk%20lipophilicity%20protein%20entry.md), `13` articles, `3` own-source contradictions; [`CLM-0047`](Claims/CLM-0047%20-%20receptor%20theory%20invalid%20due%20to%20membrane%20theory.md), `12` articles; [`CLM-1043`](Claims/CLM-1043%20-%20em%20osmic%20acid%20lipid%20extraction%20refutes%20lipid%20bilayer%20membr.md), `2` own-source contradictions | `refuted` / `wrong_mechanism` / `behind_or_outdated`):** Peat rejected Na⁺/K⁺-ATPase, membrane transporters, and receptor-ligand biology decades after Skou (1957), perfused squid axons (Baker et al. 1962), ERα knockout mice (Lubahn 1993), ERα crystal structures (Brzozowski 1997), and atomic-resolution Na⁺/K⁺-ATPase structures (Morth 2007). Ironically, on `CLM-1043` he cited the foundational freeze-fracture bilayer proof papers (**James & Branton 1971**, `SRC-4111`, and **Nermut & Ward 1974**, `SRC-4112`) *against* the lipid bilayer, and on `CLM-0453` his own cited McLeese & Eales (1996, `SRC-1259`) proved saturable carrier-mediated T3/T4 transport.
3. **Estrogen Causes Osteoporosis Rather Than Estrogen Deficiency ([`CLM-0606`](Claims/CLM-0606%20-%20osteoporosis%20caused%20by%20estrogen%20exposure%20not%20deficiency.md), `7` articles, `2` own-source contradictions | `refuted` / `wrong_mechanism` / `behind_or_outdated`):** Directly inverted by both WHI RCTs (Rossouw 2002; Anderson 2004: estrogen reduced hip fractures by ~33–39%) and FDA-approved osteoporosis indications—and directly contradicted by his own cited Windahl et al. (1999 & 2001, `SRC-1055`/`SRC-1056`), which confirmed ovariectomy causes trabecular bone loss reversed by estradiol.
4. **Maternal DHA/PUFA Impairs Fetal Brain Development ([`CLM-0459`](Claims/CLM-0459%20-%20maternal%20dha%20pufa%20impairs%20fetal%20memory%20estrogen%20prog.md), `6` articles, `3` own-source contradictions | `refuted` / `wrong_mechanism`):** Refuted by DOMInO (Makrides et al. 2010 *JAMA*, PMID `20959577`) and Cochrane (Middleton et al. 2018, PMID `30480773`: omega-3 reduced preterm birth and perinatal mortality with zero cognitive harm), and contradicted by all three of his cited papers (including Dirix et al. 2009, `SRC-0505`, an observational study with zero supplementation that explicitly concluded ePUFAs probably do not determine fetal memory).
5. **Fish Oil Lowers Triglycerides via Liver Toxicity & Mitochondrial Suppression ([`CLM-0631`](Claims/CLM-0631%20-%20fish%20oil%20lowers%20serum%20triglycerides%20via%20hepatotoxicity%20and.md), `3/3` own sources contradict | `refuted` / `wrong_mechanism` / `behind_or_outdated`):** Every single one of Peat's three cited papers directly refuted him—starting with Hagve & Christophersen (1988, `SRC-1143`, PMID `2853443`), which showed omega-3s *enhanced* hepatic beta-oxidation/ketogenesis and *prevented* steatosis (modern omega-3 PPARα physiology).
6. **HIV/AIDS Denialism ([`CLM-0911`](Claims/CLM-0911%20-%20hiv%20unproven%20as%20sole%20aids%20cause%20cumulative%20environmental%20i.md), `1` own-source contradiction | `refuted` / `wrong_mechanism` / `behind_or_outdated`):** Writing in `1999–2007`—years after HAART slashed AIDS mortality (Palella et al. 1998 *NEJM*, PMID `9516219`) and the Durban Declaration (2000 *Nature*, PMID `10894520`)—Peat asserted HIV causation lacked scientific support and left Duesberg "unanswered," while his own cited Hendrickse (1997, `SRC-3074`) explicitly treated HIV as the pathogenic cause of AIDS modified by aflatoxin as a cofactor.
7. **Essential Fatty Acids Are Not Essential — Burr & Burr Was B-Vitamin Deficiency ([`CLM-0490`](Claims/CLM-0490%20-%20pufa%20not%20essential%20burr%20efad%20micronutrient%20deficiency.md), `9` articles | `refuted` / `wrong_mechanism` / `behind_or_outdated`):** Refuted since the 1970s by human total-parenteral-nutrition EFAD case series (Collins 1971; Paulsrud 1972; Holman 1982) in B-vitamin-replete patients reversed specifically by linoleic/alpha-linolenic acid, and by mammalian lack of Δ12/Δ15 desaturases.
8. **Low Serum Cholesterol / Statins Increase All-Cause Mortality & ~270 mg/dL Is Optimal ([`CLM-0797`](Claims/CLM-0797%20-%20low%20serum%20cholesterol%20increases%20all%20cause%20cancer%20suicide%20m.md), `2` own-source contradictions | `refuted` / `wrong_mechanism` / `behind_or_outdated`):** Directly refuted by CTT statin meta-analyses of >170,000 RCT participants (2010/2019 *Lancet*, PMID `21067804`, `30712900`: 10% all-cause mortality reduction per 1 mmol/L LDL drop, zero excess cancer/suicide/trauma death) and contradicted by his own cited Muldoon et al. (2000, `SRC-2235`, double-blind lovastatin RCT finding no mood/well-being harm) and Flood et al. (1992, `SRC-2233`, finding progesterone did *not* enhance memory retention).
9. **Denying Amniotic Fluid Embolism via Truncated Abstract ([`CLM-0900`](Claims/CLM-0900%20-%20amniotic%20fluid%20embolism%20false%20misnomer%20for%20preventable%20sho.md), `1` own-source contradiction | `refuted` / `behind_or_outdated`):** Dismissed amniotic fluid embolism as a "criminal misnomer" claiming intravenous amniotic fluid is harmless, while truncating Tersenov et al. (1989, `SRC-3016`, PMID `2712221`) with `....` right before the authors' statement that thrombohemorrhagic complications *"may rather be related to the AF volume penetrating into the bloodstream"* and that amniotic-fluid thromboplastin has antiheparin activity.
10. **Complete Directional Inversions of Own Cited Papers — Endorphins/Naltrexone ([`CLM-0727`](Claims/CLM-0727%20-%20estrogen%20leptin%20pomc%20endorphin%20axis%20drives%20cancer%20opposed.md)), Green Tea Polyphenols ([`CLM-0746`](Claims/CLM-0746%20-%20tea%20caffeine%20anticancer%20while%20polyphenols%20flavonoids%20suppr.md)), LSD ([`CLM-0030`](Claims/CLM-0030%20-%20lysergic%20acid%20diethylamide%20serotonin%20antagonism.md)), and Low-Salt FFAs ([`CLM-0951`](Claims/CLM-0951%20-%20low%20salt%20diet%20raises%20free%20fatty%20acids%20insulin%20resistance%20l.md)):**
    - On `CLM-0727`, Peat cited Zagon et al. (1999, `SRC-1695`, PMID `10519055`) for endorphins stimulating tumor growth and naltrexone blocking it—when Zagon proved native `[Met⁵]`-enkephalin *inhibits* DNA synthesis and naltrexone *increases* DNA synthesis.
    - On `CLM-0746`, Zhu et al. (1998, `SRC-1888`, pasted verbatim in Peat's bibliography) proved 18-day oral green tea **stimulated** hepatic estrogen glucuronidation by 12–37% in vivo—the exact opposite of his claim.
    - On `CLM-0030`, Peat insisted LSD is a central serotonin *antagonist* while his own cited Jacobs et al. (1983, `SRC-0069`) classified LSD as a **serotonin agonist** (5-HT₂A partial agonism confirmed in human ketanserin blockade trials, Preller et al. 2017–2019).
    - On `CLM-0951`, his own cited Donovan et al. (1993, `SRC-3441`) crossover clamp found **high** sodium (not low sodium) raised FFAs and impaired insulin sensitivity.
11. **CO₂-Initiated Calcium Carbonate Bone Nucleation ([`CLM-0777`](Claims/CLM-0777%20-%20carbon%20dioxide%20initiates%20bone%20mineralization%20via%20carbamino.md) | `refuted` / `wrong_mechanism`):** Refuted by cryo-EM demonstrating amorphous calcium *phosphate* (ACP) precursor vesicles (Mahamid et al. 2008–2011 *PNAS*)—and Peat misread `SRC-2081` (Vuola et al. 1996, PMID `8879513`), which studied *surgically implanted coral CaCO₃ blocks*, as biological CaCO₃ crystal nucleation.
12. **Lactic Acid Causing DIC / "Blood Sludge" ([`CLM-0586`](Claims/CLM-0586%20-%20lactate%20displaces%20co2%20causes%20dic%20blood%20sludge%20rbc%20rigidity.md) | `refuted` / `wrong_mechanism`):** Reversed the causal arrow of critical care (his own cited Kobayashi et al. 2001, `SRC-1005`, explicitly concluded *DIC drives lactate production*, not the reverse), mirroring his schizophrenia lipid-peroxidation inversion on [`CLM-0392`](Claims/CLM-0392%20-%20serotonin%20drives%20lipid%20peroxidation%20and%20antioxidant%20deplet.md) (citing Praticò et al. 1998, `SRC-0282`, where schizophrenia brains served as the *normal non-AD control group*).

---

## 8. Methodological Self-Audit: Checking Our Own Projections, Consistency & Limits

### A. Saturation Curve vs. Earlier Projections (Post-Mortem)

Re-graining from micro-claims to canonical theses (`DEC-001`) turned an intractable `~7,200+` projected claim explosion into an `823`-thesis corpus, with later projections converging steadily downward as repeat-pillar saturation climbed to `63–92%`:

| Checkpoint | Articles Extracted | Cumulative Theses | Collapse Rate in Block | Heaps' Law Forecast for `94` Articles | Error vs. Final (`823`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Pre-regrain (micro-claim) | 3 | 372 | — | `~7,200+` | Wrong unit (re-grained in `DEC-001`) |
| Art 3 (re-grained baseline) | 3 | 114 | 51.4% (Art 3) | `~1,040` | `+26.4%` |
| Art 10 (`DEC-007`) | 10 | 256 | 16.9% (Art 1–10) | `~975` | `+18.5%` |
| Art 20 (`DEC-008`) | 20 | 397 | 29.1% (Art 11–20) | `~1,060` | `+28.8%` |
| Art 47 (`DEC-010`) | 47 | 554 | 72.1% (Art 33–47) | `~908` | `+10.3%` |
| Art 62 | 62 | 655 | 67.0% (Art 48–62) | `~867` | `+5.3%` |
| Art 78 | 78 | 740 | 70.6% (Art 63–78) | `~847` | `+2.9%` |
| **Final (`94 / 94`, `DEC-011`)** | **94** | **823** *(1 dedup merge)* | **62.7% (Art 79–94)** | **$N(k) = 66.81 \cdot k^{0.5572}$** | **Actual = `823`** |

### B. Five Blind Calibration Drift Audits (`n = 50` Independent Model Re-Scorings)

Every ~20 articles / ~200 verified theses, 10 already-verified claims were stripped of all prior verdicts, rationales, and evidence and sent to a strictly blinded model auditor (`DEC-006`). **Reminder:** because the same model family performed both the original scoring and the blind re-scoring, this measures *internal rubric consistency*, not independent human ground truth.

| Checkpoint | Verified Pool (`n`) | Phenomenon Match | Mechanism Match | Timing Match | Own-Source Match | Shift Direction | Re-Scoring Triggered? |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 1. `art20` | 52 | `8/10` | `6/10` *(6/7 post-regrain)* | `5/10` | `8/10` | Phenom: symmetric · Mech: exposed 8 stale Wave-1 re-grained parents *(repaired in Wave 3.5)* | No *(targeted 8-claim repair run)* |
| 2. `wave_200` | 200 | `10/10` | `9/10` | `6/10` | `9/10` | Phenom: none · Mech: 1 lenient | No |
| 3. `wave_400` | 404 | `8/10` | `9/10` | `6/10` | `9/10` | Phenom: 2 lenient · Mech: 1 lenient | No |
| 4. `wave_600` | 608 | `9/10` | `9/10` | `7/10` | `8/10` | Phenom: 1 lenient · Mech: 1 lenient | No |
| 5. `final` | 823 | `10/10` | `9/10` | `8/10` | `10/10` | Phenom: none · Mech: 1 lenient | No |
| **Pooled (`n = 50`)** | **823** | **`45/50` (`90.0%`)** | **`42/47` (`89.4%`)** *(42/50 raw)* | **`32/50` (`64.0%`)** | **`44/50` (`88.0%`)** | **Audits #2–#5 (`n=40`): `7/7` primary diffs moved 1 step lenient (`0` stricter)** | **0 / 5 triggered** |

### C. Chronological Quartile Audit (Checking for Silent Drift Across Waves 1–16)

Ordering all `823` verified theses strictly by `verified_at` timestamp into four equal quartiles:

| Quartile | `n` (`bare`) | Confirmed | Partially Confirmed | Refuted | Wrong Mechanism *(of prop.)* | Avg. Audited Retrievable Links/Cited | Claim-Level Contradicts *(of cited)* | **Per-Link Contradicts** *(retrievable)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Q1** (Waves 1–5) | 205 (37) | 3.9% | 66.3% | 20.0% | 45.8% | `3.83` | `33.3%` | **`11.8%`** (`76/644`) |
| **Q2** (Waves 5–8) | 205 (35) | 2.0% | 68.3% | 26.3% | 46.4% | `3.19` | `24.7%` | **`10.3%`** (`56/542`) |
| **Q3** (Waves 8–12) | 205 (39) | 3.9% | 63.4% | 28.3% | 49.1% | `1.80` | `15.1%` | **`10.1%`** (`30/298`) |
| **Q4** (Waves 12–16) | 208 (38) | 1.4% | 68.3% | 24.5% | 50.8% | `3.67` | `39.4%` | **`14.3%`** (`89/624`) |

The sharp dip in claim-level own-source contradiction during Q3 (`15.1%`) was **purely an artifact of source count** (`avg 1.80` retrievable links/claim as single-source essays entered), while the **per-link contradiction rate stayed flat across Q1–Q3 (`11.8%` → `10.3%` → `10.1%`)** and ticked up modestly to `14.3%` in Q4 as dense single-article controversy essays (carrageenan, CO₂/phosphate, lipid-bilayer denial, caffeine/estriol) were audited.

### D. Explicit Accounting of Remaining Audit Limitations

1. **No human grading yet:** All verdicts, extraction boundaries, and blind drift checks were produced by an LLM pipeline. External audit of `400` random PMIDs confirmed `100%` author/year citation accuracy (6 group-author flags), and `_scripts/verify_ids.py` has now been upgraded to enforce author/year label concordance on PubMed `esummary`, **but scientific judgment calls have not yet been audited by human subject-matter experts.**
2. **Timing rubric upper-bound bias:** As detailed in Section 3, `46 / 94` articles have ≥6-year citation-to-Wayback gaps and `118 / 245` (`48.2%`) of `behind_or_outdated` verdicts have `field_consensus_year >= earliest_year`; only `126 / 823` (`15.3%`) are unambiguously behind consensus prior to Peat's earliest possible writing year.
3. **Hub source cap (`2,239` unaudited overflow links / `1,836` `pending` source records):** Under `DEC-011`, auditing prioritized up to 6 `explicitly_cited` + PubMed-abstract-cached links per thesis (`2,412` of `4,248` canonical sources audited; `1,836` left `pending`), making our `28.2%` (`32.1%` testable) contradiction rate a **conservative lower bound**.
4. **Four Wave-2 link-accrual claims:** [`CLM-0138`](Claims/CLM-0138%20-%20estrogen%20cellular%20atp%20depletion%20impaired%20oxidative%20metabolism.md), [`CLM-0422`](Claims/CLM-0422%20-%20protein%20deficiency%20increases%20estrogen%20exposure.md), [`CLM-0445`](Claims/CLM-0445%20-%20sfa%20terminate%20stress%20pufa%20amplify%20stress%20hormones.md), and [`CLM-0451`](Claims/CLM-0451%20-%20palmitic%20acid%20lung%20surfactant%20vs%20pufa%20lung%20edema.md) were verified in Wave 2 before Articles 10–94 attached `30` links to them; their `own_source_contradicts` remained conservatively `'no'` and they are excluded from the `592` testable-source denominator.
5. **One pre-clarification adversarial-cite edge case:** [`CLM-0718`](Claims/CLM-0718%20-%20cancer%20mortality%20decline%20and%20cure%20rates%20artifacts%20of%20age%20r.md) (Wave 3) scored two explicit adversarial citations (`SRC-1616`, `SRC-1618`) as `contradicts` before `DEC-005` formalized adversarial-cite exclusion for Waves 4–16; removing it shifts the corpus rate by `-0.15` points (`28.0%` vs. `28.2%`).
6. **Remaining `162` `Unknown` author records & `2` legacy verified `background_trivia`:** After backfilling `594` previously `Unknown` source authors from PubMed `esummary` and citation text (plus `174` initial-only entries), `162 / 4,248` sources remain `Unknown` (mostly anonymous press clippings, institutional reports, URLs, and unparsed fragments). `2` of the `54` `background_trivia` items were verified in Wave 1 prior to re-graining; all `823` metrics in this report filter strictly on `claim_tier = 'thesis'`.

---

## 9. Vault Navigation

- **Index, Reproducibility & Headline Stats:** [`README.md`](README.md)
- **Methodological Decisions, Errata (`DEC-013`) & All 5 Blind Drift Audits:** [`DECISIONS.md`](DECISIONS.md)
- **Structured SQLite Database:** [`_data/audit.sqlite`](_data/audit.sqlite)
- **Automated Verification Scripts:** [`_scripts/qa_linter.py`](_scripts/qa_linter.py) · [`_scripts/verify_ids.py`](_scripts/verify_ids.py) · [`_scripts/verify_report_numbers.py`](_scripts/verify_report_numbers.py)
- **Obsidian Base Dashboards:** [`Views/Claims Dashboard.base`](Views/Claims%20Dashboard.base) · [`Views/Source Priority.base`](Views/Source%20Priority.base) · [`Views/Unverifiable Queue.base`](Views/Unverifiable%20Queue.base)
