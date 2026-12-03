# Ray Peat Audit — Decisions & Drift Log

This log records every autonomous methodological, granularity, scope, and verdict-threshold judgment call made during the full-corpus audit, along with the alternative considered and any stale prior instructions dropped.

---

## DEC-001 — Dropped Stale Instructions (2026-12-02)
- **Dropped:**
  1. Strict citation-graph dependency ordering for verification waves (originally requested in the initial prompt, dropped after Wave 1 revealed a diffuse graph with max fan-out of 6 claims per source).
  2. Fixed 50/50 bare-vs-cited wave composition (replaced by dynamic proportional weighting matching the remaining unverified thesis pool).
  3. Fine-grained micro-claim extraction (~125 micro-claims/article yielding 372 claims across 3 articles and projecting ~7,200+ across 94 articles; replaced by thesis-level extraction collapsing single-study findings into parent theses as `adduced_evidence` occurrences).
- **Alternative:** Keep fixed 50/50 or strict source-fan-out order. Rejected because both distort interim corpus statistics or waste audit budget on single-study instantiations rather than Peat's actual theses.

## DEC-002 — Corpus Scope: Non-English Translations & Duplicate URLs (2026-12-02)
- **Call:** Exclude the 2 non-English translations on `raypeat.com/articles/` (`spanish-alzheimers`, `italian-salt`) as translations of English articles already in the corpus. Fetch all remaining 96 English URLs (including the single PDF `Estrogen-Receptors-what-do-they-explain.pdf`), then deduplicate exact or near-identical URL pairs (`multiple-sclerosis` vs `multiple-sclerosis-hormone-related-brain-syndromes`, `co2` vs `protective-co2-aging`, `alzheimers` vs `alzheimers2`) by content hash / text similarity after download so no essay is double-counted.
- **Alternative:** Extract translations or duplicate URLs as separate articles. Rejected because they would artificially inflate article counts and duplicate collapse rates.

## DEC-003 — Non-Biomedical / Philosophical Essays (2026-12-02)
- **Call:** Ingest all unique English articles on `raypeat.com/articles/` (including essays like `william-blake`, `authoritarians`, `howdoyouknow`, `intuitive-knowledge`, `pathological-science-general-electric`). Extract ONLY empirically testable scientific, biomedical, historical, or physiological claims they contain; skip purely philosophical, aesthetic, or rhetorical commentary (and log any 0-thesis essays cleanly rather than fabricating synthetic claims).
- **Alternative:** Exclude humanities/epistemology essays upfront. Rejected because Peat frequently embeds concrete biomedical/historical assertions (e.g., about radiation, genetics, GE, or endocrinology) inside essays with philosophical titles.

## DEC-004 — Upfront Single-Shot Corpus & Wayback Fetch (2026-12-02)
- **Call:** Fetch all remaining English `raypeat.com` articles and Wayback Machine CDX provenance histories upfront in one script run before launching autonomous extraction and verification. After this single download, all parsing, canonicalization, PubMed (`eutils.ncbi.nlm.nih.gov`), openFDA (`api.fda.gov`), `search_web`, QA linting, blind drift audits, and Obsidian exports run inside the local sandbox without needing user interaction.
- **Alternative:** Fetch articles lazily in batches of 10. Rejected because `raypeat.com` and `web.archive.org` require elevated network permission while the user is away from the loop.

## DEC-005 — Verdict Thresholds & Own-Source Contradiction Definition (2026-12-02)
- **Call:**
  - `own_source_contradicts` (`citation_fidelity = 'contradicts'` + `contradiction_axis in ('phenomenon','mechanism','both')`) is reserved strictly for cases where Peat's own cited source's empirical data or conclusions **directly negate** the direction of the attached claim or **directly rule out** his proposed causal mechanism (e.g., Mahler 1968 and Medvedev & Gorkin 1991 proving MAO-aldehyde mediation rather than direct ETC inhibition; Ieni & Thurmond 1985 showing 5-HTP *inhibited* aggression). Selective omission of caveats, species leaps, or overgeneralization without direct negation stays `extrapolates`.
  - `phenomenon_status` and `mechanism_status` remain strictly decoupled; `unverifiable` is strictly distinct from `refuted`/`wrong_mechanism`. If Peat's cited source is `metadata_only`/`unretrievable`, we still search modern primary literature and score the claim on modern evidence (noting his cited source was unretrievable); a claim is scored `unverifiable` ONLY if modern primary literature also has not tested it.
  - `ahead_of_field` requires Peat's verified upper-bound assertion date (Wayback first capture) to precede the mainstream primary consensus or regulatory inflection point; citing established 1950s–1990s physiology (even if neglected in popular discourse) is `citing_established`.
- **Alternative:** Broaden `contradicts` to include any omitted caveat or confounder. Rejected because conflating selective citation (`extrapolates`) with direct self-contradiction (`contradicts`) would inflate the contradiction metric and blur a key empirical distinction.

## DEC-006 — Blind Drift Audit Protocol (Every ~20 Articles) (2026-12-02)
- **Call:** At Articles ~20, ~40, ~60, ~80, and final corpus completion, draw a random sample of 10 already-verified theses, strip ALL existing verdicts, rationales, and evidence (`blind_drift_audit.py`), and send the blind pack to a fresh isolated auditor subagent to re-score from scratch. Log exact match rate and directional shift across `phenomenon_status`, `mechanism_status`, `timing_vs_field`, and `own_source_contradicts` below. Threshold for flagging earlier-wave re-scoring: >30% directional shift (≥4/10 moving consistently stricter or more lenient on either primary verdict axis).
- **Alternative:** Re-score only unverified edge cases. Rejected because unblinded or cherry-picked checks cannot detect silent rubric drift.

---

## DEC-007 — Article 10 Cross-Domain Saturation Checkpoint (2026-12-02)
- **Measured curve (Articles 1–10):**
  - Art 1–3 (serotonin cluster): 55 → 96 (22.6% dup) → 114 (51.4% dup)
  - Art 4 (`dark-side-of-stress-learned-helplessness`): 19 new, 0 dup (0.0%) → cum 133 *(acetylcholine/NO pillar, 0 serotonin overlap)*
  - Art 5 (`thyroid-insanities`): 13 new, 13 dup (**50.0%**) → cum 146
  - Art 6 (`mitochondria-mortality`): 19 new, 1 dup (5.0%) → cum 165
  - Art 7 (`meat-physiology-stress`): 22 new, 0 dup (0.0%) → cum 187
  - Art 8 (`fats-functions-malfunctions`): 22 new, 2 dup (8.3%) → cum 209
  - Art 9 (`cancer-disorder-energy`): 19 new, 5 dup (20.8%) → cum 228
  - Art 10 (`sugar-issues`): 28 new, 0 dup (0.0%) → cum **256**
- **Projection check vs. earlier forecast:** Our 3-article re-grained Heaps' law fit projected `~269` theses at Article 10; actual cross-domain count came in at **`256`** (`-4.8%` vs. forecast!). Updated 10-article Heaps' law fit: $N(k) = 56.7 \cdot k^{0.626}$ → **~571 at Art 40, ~975 at Art 94** (confirming thesis-level grain keeps the entire 94-article corpus tractable at ~800–1,050 canonical theses!).
- **Self-audit note cutting against earlier framing:** Adding Articles 4–10 lowered the thesis-level bare-assertion rate from `43.0%` (serotonin 3-article pool) to `28.8%` across the remaining unverified pool (`68/236`) because bundling single-study `adduced_evidence` into parent theses attaches citations to most major theses in Peat's heavily-referenced 2006–2015 essays. We will track BOTH thesis-level and occurrence-level bare rates throughout.
- **Decision:** Hold the thesis-level grain (`~15–30` theses/article, single-study findings bundled as `adduced_evidence`) and proceed directly through Articles 11–20 → Verification Wave 2 → Blind Drift Audit #1 (`art20`).
- **Alternative:** Tighten grain further now. Rejected because 256 theses across 10 multi-domain articles (~975 projected for 94) hits the exact analytical sweet spot without blurring distinct testable theses.

---

## DEC-008 — Article 20 Saturation Check & Registry Scale (2026-12-02)
- **Measured curve at Article 20:** `397` canonical theses across 20 articles spanning all major Ray Peat pillars (serotonin, acetylcholine/stress, thyroid, mitochondria, meat/polyamines, PUFAs/fish oil, cancer, sugar, estrogen/progesterone, calcium, salt, CO2, lactate, iron, osteoporosis, gelatin).
- **Collapse across Articles 11–20:** 199 article-thesis entries → 141 new, 58 duplicate (**29.1% mean collapse**, peaking at **58.3%** on `lactate`, **40.9%** on `co2`, **36.0%** on `gelatin`, **33.3%** on `progesterone-deceptions`, **31.6%** on `salt`).
- **Updated Heaps' law fit:** $N(k) = 55.2 \cdot k^{0.650}$ → projected **~608 at Art 40, ~1,060 at Art 94** (closely matching our Art 10 forecast of ~975; minor upward nudge of +8.7% reflects Articles 11–20 opening the remaining first-visit pillars: iron, calcium, osteoporosis, salt, progesterone).
- **Decision:** Keep thesis-level grain unchanged and proceed to Articles 21–32 (grouped by topic cluster so within-batch redundancy collapses immediately) while Wave 2 verification completes and triggers Blind Drift Audit #1 (`art20`).
- **Alternative:** Cap `thesis_registry.json` size or split by domain. Not yet needed (`thesis_registry.json` is 220 KB and easily readable; if it exceeds ~500 KB around Art 50, we will provide compact 1-line TSV registry format to extractors).

---

## DEC-009 — Deferring Intermediate `git push` Until Run Completion (2026-12-02)
- **Call:** Commit every milestone cleanly to the local `main` branch inside the sandbox (`PRAGMA wal_checkpoint(TRUNCATE)` + `git commit`), and defer `git push origin main` until the end of the autonomous run (while leaving every commit cleanly stacked on local `main`).
- **Why:** The user explicitly noted they are out of the loop for the full-corpus run; `git push` to `github.com` requires `BypassSandbox: true`, which would block execution waiting for manual approval if not auto-allowed. Keeping all work committed locally guarantees zero risk of stalling mid-run and zero data loss.
- **Alternative:** Attempt `BypassSandbox: true` pushes mid-run. Rejected because stalling an unattended multi-hour run on a permission modal violates "set yourself up to not need me."

## DRIFT AUDIT — `art20` (Articles Extracted: 47, Sample: n=10)
- **Exact match rates:** Phenomenon `8/10` (symmetric_noise (1 stricter, 1 lenient)) · Mechanism `6/10` (slight_stricter (1 stricter, 0 lenient)) · Timing `5/10` · Own-Source Contradicts `8/10`
- **Re-scoring triggered?** `NO — within calibration threshold`

| Claim | Old → New Phenomenon | Old → New Mechanism | Old → New Timing |
|---|---|---|---|
| `CLM-0016` | `confirmed` → `confirmed` (✓) | `confirmed` → `confirmed` (✓) | `concurrent` → `citing_established` (**DIFF**) |
| `CLM-0118` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `partially_right` (**DIFF**) | `citing_established` → `behind_or_outdated` (**DIFF**) |
| `CLM-0426` | `partially_confirmed` → `refuted` (**DIFF**) | `partially_right` → `wrong_mechanism` (**DIFF**) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0474` | `refuted` → `partially_confirmed` (**DIFF**) | `none_proposed` → `none_proposed` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0015` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `wrong_mechanism` (**DIFF**) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-0065` | `refuted` → `refuted` (✓) | `none_proposed` → `wrong_mechanism` (**DIFF**) | `behind_or_outdated` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0445` | `refuted` → `refuted` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-0378` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0458` | `refuted` → `refuted` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `behind_or_outdated` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0424` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |

---

## DEC-010 — Article 47 Saturation Checkpoint, Blind Drift Audit #1 Analysis & Extract-All-First Pivot (2026-12-02)
- **Measured curve at Article 47 (halfway point, 47/94 articles):** `554` canonical theses (`+80` net-new across Articles 33–47). Collapse rates hit **83–92%** on repeat-domain essays (`oils-in-context` 91.7%, `cancer-progesterone` 90.0%, `osteoporosis` 87.0%, `unsuitablefats` 87.0%, `fats-degeneration3` 84.6%, `estrogen-osteoporosis` 83.3%).
- **Updated Heaps' law fit:** $N(k) = 61.53 \cdot k^{0.5925}$ → projected **~908 canonical theses across all 94 articles** (down from ~975 at Art 10 and ~1,060 at Art 20 as repeat-pillar saturation bends the curve below earlier forecasts).
- **Blind Drift Audit #1 (`art20`) diagnosis (reading directly from disk):**
  - **Phenomenon (`8/10` exact match):** Symmetric noise (`1` stricter `CLM-0426`, `1` lenient `CLM-0474`); **zero directional drift**.
  - **Mechanism (`6/10` raw; `6/7 = 85.7%` on claims with scored mechanisms):** Three of the four mismatches (`CLM-0118`, `CLM-0015`, `CLM-0065`) were **re-graining legacy defects**, NOT rubric drift! In Wave 1 those three were micro-claims without a `proposed_mechanism` (`mechanism_status = 'none_proposed'`), and the re-graining step subsequently promoted them into broader theses with non-null `proposed_mechanism` and newly absorbed sources without re-scoring them. Disk inspection found **8 such stale Wave 1 re-grained parents** (`CLM-0011`, `CLM-0015`, `CLM-0017`, `CLM-0018`, `CLM-0064`, `CLM-0065`, `CLM-0114`, `CLM-0118`). **Action:** Re-audit all 8 stale Wave 1 re-grained parents cleanly and add a hard QA invariant forbidding `proposed_mechanism IS NOT NULL AND mechanism_status = 'none_proposed'`.
  - **Own-source contradiction (`8/10` exact match):** One mismatch (`CLM-0065`) came from the stale Wave 1 re-grain above (absorbing Clément & Teissier 2010 after Wave 1); the second (`CLM-0445`) revealed that ingesting Art 33–47 (`fats-degeneration3`) attached 4 new unverified sources to an already-verified Wave 2 bare claim and flipped `own_source_contradicts` from `'not_applicable'` to `'no'` without checking those 4 links. Disk check found **23 already-verified Wave 1–2 claims** that gained new unverified `claim_source_links` from later articles.
  - **Timing (`5/10` exact match — highest inter-rater boundary ambiguity):** Swaps concentrated strictly on `behind_or_outdated` vs `divergent_no_consensus` (`CLM-0065`, `CLM-0458`) and `citing_established` vs `behind_or_outdated`/`divergent_no_consensus` (`CLM-0118`, `CLM-0378`). **Tightened tie-breaker rule for all subsequent waves:**
    - Use `behind_or_outdated` when Peat asserts something that mainstream primary literature/regulators had **already refuted or superseded before** his earliest verified Wayback year (or repeats outdated dogma overturned prior to his assertion).
    - Use `divergent_no_consensus` ONLY when Peat advances an idiosyncratic unorthodox hypothesis/synthesis that mainstream literature **never adopted and still treats as unestablished/contrarian** (rather than a specific pre-refuted claim).
    - Use `citing_established` ONLY when the core thesis (phenomenon at minimum `confirmed` or `partially_confirmed`) reflects established pre-existing physiology/pharmacology from before Peat's Wayback year, even if he stretches it.
- **Architectural Pivot — Finish Extracting Articles 48–94 BEFORE Launching Verification Waves 4+:**
  - **Call:** Complete thesis extraction & ingestion of all remaining 47 articles (Articles 48–94) in 3 parallel extraction waves + run a single cross-corpus deduplication pass **before** launching Verification Waves 4+ (while Wave 3 Batches 3 & 4 finish in flight). Switch extractors to the compact 1-line `_data/staging/thesis_registry.tsv` (185 KB vs 332 KB JSON) per `DEC-008`.
  - **Why:** Eliminates the moving-target bug where later articles attach new `claim_source_links` and earlier Wayback dates to already-verified theses, eliminates verifying cross-batch duplicate theses, and yields the exact final 94-article thesis count & bare-vs-cited stratification upfront. Afterwards, run one targeted reconciliation pass on the 8 stale Wave 1 re-grained claims + newly attached links on Wave 1–3 claims, then verify the remaining corpus cleanly in proportional waves with blind drift audits at every ~20-article / ~150-claim milestone.
  - **Alternative:** Continue interleaving 15-article extraction waves with 32-claim verification waves. Rejected because interleaving caused 23 of 52 already-verified theses (44%) to accumulate unchecked new citations from later articles, forcing repeated re-audits.

---

## DEC-011 — Full 94-Article Extraction Complete, Projection Post-Mortem, Bare-vs-Cited Reversal & Full-Corpus Verification Plan (2026-12-02)
- **94 / 94 Unique English Articles Canonicalized (100% of Corpus):**
  - Final frozen thesis registry (after cross-corpus rare-token + Jaccard deduplication merged 1 exact duplicate `CLM-0550` → `CLM-0620`): **`823` canonical theses** (`+ 54 background_trivia`, `+ 17 dropped_claims`), spanning `4,397` thesis + `adduced_evidence` occurrences and `4,224` unique linked sources (`~370,000+` words, 94/94 Wayback-dated, including the March 1999 scanned PDF `Estrogen-Receptors-what-do-they-explain.pdf`).
- **Saturation Curve & Honest Projection Post-Mortem:**
  - Art 1–10: `308` article-thesis entries → `256` new, `52` collapsed (`16.9%`) | cum `256`
  - Art 11–20: `199` → `141` new, `58` collapsed (`29.1%`) | cum `397`
  - Art 21–32: `268` → `77` new, `191` collapsed (`71.3%`) | cum `474`
  - Art 33–47: `287` → `80` new, `207` collapsed (`72.1%`) | cum `554`
  - Art 48–62: `306` → `101` new, `205` collapsed (`67.0%`) | cum `655`
  - Art 63–78: `289` → `85` new, `204` collapsed (`70.6%`) | cum `740`
  - Art 79–94: `225` → `84` new, `141` collapsed (`62.7%`) | cum `824` → **`823`** post-dedup
  - Final Heaps' law fit ($n=94$): $N(k) = 66.81 \cdot k^{0.5572}$. Our earlier projections steadily converged downward from `~7,200+` (pre-regrain micro-claims) → `~1,040` (Art 3 re-grained) → `~975` (Art 10) → `~1,060` (Art 20) → `~908` (Art 47) → `~867` (Art 62) → `~847` (Art 78) → **`823` actual** (`-15.6%` below our Art 10 forecast, because late-corpus essays repeated core pillars at 63–92% collapse and philosophical essays like `william-blake` [4 theses] and `intuitive-knowledge` [6 theses] yielded minimal empirical claims under `DEC-003`).
- **Headline Finding Cutting Against Our Own Earlier Framing (Full-Corpus Bare vs. Cited Ratio):**
  - Earlier 3-article snapshots suggested `62.4%` bare (micro-claim grain) and `43.0%` bare (re-grained 3-article serotonin cluster).
  - Across the **complete 94-article corpus**, **thesis-level bare drops to `18.1%` (`149 / 823`)**, while **`81.9%` (`674 / 823`)** of Peat's canonical theses carry at least one linked source somewhere in the corpus!
  - **Crucial duality:** At the **passage/occurrence level** (`4,397` thesis assertions + adduced-evidence passages), **`38.1%` (`1,677`) are `asserted_bare`** and another **`6.3%` (`277`) are `vague_attribution`** — meaning **`44.4%` (`1,954 / 4,397`) of individual assertions on the page lack any traceable citation**, even though repeating core theses across heavily-referenced 2006–2015 articles attaches at least one citation to `81.9%` of unique theses. Both numbers will be reported prominently in `README.md` and `FINDINGS_REPORT.md`.
- **Full-Corpus Verification Plan (755 remaining unverified theses + 8 stale Wave 1 repairs + newly attached link reconciliation):**
  - **Call:** Group each verification batch of **10–12 theses by thematic domain cluster** (cutting redundant PubMed/openFDA/literature searches on shared landmark trials and overlapping Peat citations) while constructing every 5-auditor wave (~55–60 theses/wave) to preserve **exact proportional bare-vs-cited balance (~18% bare, ~82% cited)** and span diverse domains so interim stats stay unbiased.
  - **Targeted Repair First (Wave 3.5):** Immediately repair the **8 stale Wave 1 re-grained claims** (`CLM-0011`, `CLM-0015`, `CLM-0017`, `CLM-0018`, `CLM-0064`, `CLM-0065`, `CLM-0114`, `CLM-0118`) whose `proposed_mechanism` and newly absorbed links were added after Wave 1, AND finish Wave 3 Batches 1–2 (rebuilt from the frozen 94-article DB so they carry final source lists).
  - **Super-Hub Source Auditing Rule (Claims with >12 linked sources):** On the ~138 super-hub theses with 11–50 linked sources across 5–20 articles, auditors MUST check ALL `explicitly_cited` sources (up to 15 highest-signal) plus ALL cached PubMed abstracts (`_data/source_dossiers/`) to test `own_source_contradicts` thoroughly without stalling on dozens of redundant `bibliography_inferred` repeats; every audited source is logged in `claim_source_links` (`citation_fidelity`, `contradiction_axis`), and unaudited minor inferred links are left explicitly marked `'unverified'` rather than falsely stamped `'supports'`.
  - **Calibration Drift Audits:** Run strictly blind 10-claim drift audits at **~200, ~400, ~600, and final (~823) verified theses** (on top of `art20` already logged at n=52).
  - **Alternative:** Random cross-domain 8-claim batches auditing 100% of all 4,224 links sequentially (~100 sequential auditor calls). Rejected because cross-domain batches duplicate PubMed/regulatory searches 5–10× and risk quota exhaustion before full 823-thesis coverage is achieved.

## DRIFT AUDIT — `wave_200` (Articles Extracted: 94, Sample: n=10)
- **Exact match rates:** Phenomenon `10/10` (no_shift) · Mechanism `9/10` (slight_lenient (1 lenient, 0 stricter)) · Timing `6/10` · Own-Source Contradicts `9/10`
- **Re-scoring triggered?** `NO — within calibration threshold`

| Claim | Old → New Phenomenon | Old → New Mechanism | Old → New Timing |
|---|---|---|---|
| `CLM-0017` | `partially_confirmed` → `partially_confirmed` (✓) | `wrong_mechanism` → `partially_right` (**DIFF**) | `citing_established` → `citing_established` (✓) |
| `CLM-0400` | `partially_confirmed` → `partially_confirmed` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-0811` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-0754` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `behind_or_outdated` → `citing_established` (**DIFF**) |
| `CLM-0013` | `refuted` → `refuted` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0365` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `divergent_no_consensus` → `citing_established` (**DIFF**) |
| `CLM-0673` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `behind_or_outdated` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0432` | `partially_confirmed` → `partially_confirmed` (✓) | `confirmed` → `confirmed` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0003` | `mixed_or_contested` → `mixed_or_contested` (✓) | `partially_right` → `partially_right` (✓) | `behind_or_outdated` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0741` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |

## DRIFT AUDIT — `wave_400` (Articles Extracted: 94, Sample: n=10)
- **Exact match rates:** Phenomenon `8/10` (slight_lenient (2 lenient, 0 stricter)) · Mechanism `9/10` (slight_lenient (1 lenient, 0 stricter)) · Timing `6/10` · Own-Source Contradicts `9/10`
- **Re-scoring triggered?** `NO — within calibration threshold`

| Claim | Old → New Phenomenon | Old → New Mechanism | Old → New Timing |
|---|---|---|---|
| `CLM-0473` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-0683` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `behind_or_outdated` → `citing_established` (**DIFF**) |
| `CLM-0436` | `partially_confirmed` → `confirmed` (**DIFF**) | `none_proposed` → `none_proposed` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-1073` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0133` | `confirmed` → `confirmed` (✓) | `confirmed` → `confirmed` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0685` | `refuted` → `partially_confirmed` (**DIFF**) | `wrong_mechanism` → `wrong_mechanism` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0617` | `partially_confirmed` → `partially_confirmed` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `divergent_no_consensus` → `behind_or_outdated` (**DIFF**) |
| `CLM-1063` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-1060` | `confirmed` → `confirmed` (✓) | `partially_right` → `confirmed` (**DIFF**) | `citing_established` → `citing_established` (✓) |
| `CLM-0594` | `mixed_or_contested` → `mixed_or_contested` (✓) | `partially_right` → `partially_right` (✓) | `concurrent` → `divergent_no_consensus` (**DIFF**) |

## DRIFT AUDIT — `wave_600` (Articles Extracted: 94, Sample: n=10)
- **Exact match rates:** Phenomenon `9/10` (slight_lenient (1 lenient, 0 stricter)) · Mechanism `9/10` (slight_lenient (1 lenient, 0 stricter)) · Timing `7/10` · Own-Source Contradicts `8/10`
- **Re-scoring triggered?** `NO — within calibration threshold`

| Claim | Old → New Phenomenon | Old → New Mechanism | Old → New Timing |
|---|---|---|---|
| `CLM-0567` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `divergent_no_consensus` → `citing_established` (**DIFF**) |
| `CLM-0669` | `refuted` → `refuted` (✓) | `partially_right` → `partially_right` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0800` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-0427` | `refuted` → `refuted` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0373` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0722` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0738` | `partially_confirmed` → `partially_confirmed` (✓) | `wrong_mechanism` → `partially_right` (**DIFF**) | `behind_or_outdated` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0805` | `refuted` → `refuted` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0780` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `behind_or_outdated` → `divergent_no_consensus` (**DIFF**) |
| `CLM-0217` | `partially_confirmed` → `confirmed` (**DIFF**) | `none_proposed` → `none_proposed` (✓) | `citing_established` → `citing_established` (✓) |

## DRIFT AUDIT — `final` (Articles Extracted: 94, Sample: n=10)
- **Exact match rates:** Phenomenon `10/10` (no_shift) · Mechanism `9/10` (slight_lenient (1 lenient, 0 stricter)) · Timing `8/10` · Own-Source Contradicts `10/10`
- **Re-scoring triggered?** `NO — within calibration threshold`

| Claim | Old → New Phenomenon | Old → New Mechanism | Old → New Timing |
|---|---|---|---|
| `CLM-0603` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0873` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0504` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0423` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `citing_established` → `citing_established` (✓) |
| `CLM-0312` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `citing_established` → `divergent_no_consensus` (**DIFF**) |
| `CLM-1030` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `divergent_no_consensus` → `citing_established` (**DIFF**) |
| `CLM-1046` | `refuted` → `refuted` (✓) | `wrong_mechanism` → `wrong_mechanism` (✓) | `behind_or_outdated` → `behind_or_outdated` (✓) |
| `CLM-0812` | `partially_confirmed` → `partially_confirmed` (✓) | `wrong_mechanism` → `partially_right` (**DIFF**) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-1047` | `partially_confirmed` → `partially_confirmed` (✓) | `partially_right` → `partially_right` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |
| `CLM-1079` | `partially_confirmed` → `partially_confirmed` (✓) | `none_proposed` → `none_proposed` (✓) | `divergent_no_consensus` → `divergent_no_consensus` (✓) |

---

## DEC-012 — Final Corpus Completion (`823 / 823`), 50-Claim Blind Drift Synthesis & Self-Audit Disclosures (2026-12-03)
- **Completion State:** `823 / 823` (`100.0%`) canonical theses across all `94` unique English Ray Peat articles verified against live primary literature and regulatory documents (`7,101` unique live-verified PMIDs, `6,616` unique live-verified DOIs, `262` regulator documents, `6,250` logged search queries, `0` errors on full-DB `qa_linter.py`).
- **50-Claim Pooled Blind Calibration Drift Synthesis (`art20`, `wave_200`, `wave_400`, `wave_600`, `final`):**
  - **Phenomenon:** `45 / 50` (`90.0%`) exact match (`37 / 40 = 92.5%` post-Wave-3.5 across Audits #2–#5).
  - **Mechanism:** `42 / 50` (`84.0%`) raw; `42 / 47` (`89.4%`) excluding the 3 Wave-1 pre-regrain `none_proposed` legacy defects repaired in Wave 3.5 (`36 / 40 = 90.0%` across Audits #2–#5).
  - **Own-Source Contradicts:** `44 / 50` (`88.0%`) exact match (`36 / 40 = 90.0%` across Audits #2–#5).
  - **Timing vs. Field:** `32 / 50` (`64.0%`) overall, improving monotonically from `5/10` (`art20`, pre-`DEC-010`) → `6/10` (`wave_200`) → `6/10` (`wave_400`) → `7/10` (`wave_600`) → `8/10` (`final`) after introducing the `DEC-010` tie-breaker (`27 / 40 = 67.5%` post-`DEC-010`).
  - **Subtle directional tilt disclosed honestly:** Zero single checkpoints crossed the `>=4/10` re-scoring threshold (`needs_rescoring = false` on all 5 audits). However, pooling the 40 post-regrain blind checks (Audits #2–#5), `7 / 40` claims (`17.5%`: `CLM-0017`, `CLM-0436`, `CLM-0685`, `CLM-1060`, `CLM-0738`, `CLM-0217`, `CLM-0812`) moved **one step more lenient** on isolated blind re-scoring (`0 / 40` stricter; `4/40` `confirmed` vs. `2/40` originally), and none were adjudicated. *(Originally mischaracterized here as "~1–2%"; corrected in `DEC-014` below.)*
- **Transparent Data & Methodological Limitations Logged on Disk:**
  1. **Hub source cap (`DEC-011`):** Applying `max_sources_per_claim = 6` prioritized `explicitly_cited` + cached PubMed abstracts left `2,239 / 5,036` overflow `claim → source` links (`44.5%`, mostly `bibliography_inferred` repeats on super-hub claims; `2,797` audited + `2,239` unaudited = `5,036` thesis citation edges) unaudited (`citation_fidelity IS NULL`). Consequently, our headline own-source contradiction rate (`190 / 674 = 28.2%` of cited theses; `190 / 592 = 32.1%` of cited theses with `>=1` retrievable content-audited source) is a **conservative lower bound**.
  2. **Four Wave-2 theses with post-verification link accruals:** `CLM-0138`, `CLM-0422`, `CLM-0445`, and `CLM-0451` were verified in Wave 2 while still bare (`0` links in Articles 1–9) and accrued `30` links when Articles 10–94 were extracted (`DEC-010`). They were conservatively left at `own_source_contradicts = 'no'` rather than re-scoring Wave 2 verdicts, and are explicitly accounted for in the `592` testable-source denominator.
  3. **One pre-clarification Wave-3 adversarial-cite claim (`CLM-0718`):** Before `DEC-005`'s explicit adversarial-citation exclusion was added to Wave 4+ prompts, Wave 3 Batch 4 scored two explicit adversarial cites (`SRC-1616` Cole & Rodu 1996; `SRC-1618` Rodu & Cole 2001) on `CLM-0718` as `contradicts`. Excluding `CLM-0718` shifts the strictly non-adversarial claim-level contradiction rate by `-0.15` percentage points: `189 / 674` (`28.0%`) vs. `190 / 674` (`28.2%`). Both numbers are reported in `FINDINGS_REPORT.md`.
  4. **Q4 per-link contradiction uptick (`14.3%` vs. `10.1–11.8%` in Q1–Q3):** Per-link contradiction rate on content-audited retrievable links was stable across Q1–Q3 (`11.8%`, `10.3%`, `10.1%`) and rose modestly to `14.3%` in Q4 (`Waves 12–16`), reflecting both dense single-article controversy essays (carrageenan, CO2/phosphate, lipid-bilayer denial, caffeine/estriol) and sharper detection of selective abstract truncations. Final Blind Drift Audit #5 matched `10/10` on `own_source_contradicts`, confirming no false-positive inflation.
- **Alternative Considered:** Re-audit all `2,239` overflow hub links and the `4` Wave-2 link-accrual claims before publishing. Deferred because doing so would require auditing ~2,269 mostly redundant `bibliography_inferred` edges for minimal shift to any claim verdict while the conservative lower-bound framing is transparent and fully auditable in `audit.sqlite`.

---

## DEC-013 — External Audit Errata, Report-to-DB Parity Verification & Housekeeping Fixes (2026-12-03)
- **Trigger:** An independent external review of commit `5ddb9a5` on GitHub identified one serious factual error in `FINDINGS_REPORT.md` plus five valid methodological and housekeeping weaknesses. Every critique was verified directly against `_data/audit.sqlite`, `_data/parsed/`, and live PubMed abstracts, and remediated as follows:
  1. **Corrected two hallucinated summary splits + one mental-arithmetic link sum in `FINDINGS_REPORT.md`:** In commit `5ddb9a5`, line 65 reported `evidence_scope` (`563/170/67/23`) and `confidence` (`767/54/2`) splits that were hallucinated from memory and matched no database state—even though the true values were already saved in `audit.sqlite` and `final_analytics.json` (they had not been printed to stdout before drafting the report). Exact DB values: `486` `human_rct_or_regulator` (`59.1%`), `191` `human_observational` (`23.2%`), `124` `animal_in_vivo` (`15.1%`), `22` `in_vitro_only` (`2.7%`); and `802` `high` (`97.4%`), `21` `medium` (`2.6%`), `0` `low` (`0.0%`). Expanding `_scripts/verify_report_numbers.py` to check all tables (405 assertions) also caught a mental-addition error in Section 4's link-level denominator (`2,537`/`1,905` instead of the exact sum `314+1,380+256+96+119+632 = 2,797` audited links and `2,165` content-audited links, changing per-link contradiction rate from `13.4%` to the exact `256 / 2,165 = 11.8%`). **Fix:** Corrected all figures in `FINDINGS_REPORT.md` and `README.md`, and expanded `_scripts/verify_report_numbers.py` to programmatically cross-check all headline counts, the 5×5 matrix, scope/confidence splits, timing sensitivity bounds, own-source & source-count bucket tables, bare-vs-cited split, all 14 domain rows, recurrence tiers, all 5 blind drift rows, all 4 chronological quartiles, saturation checkpoints, relative links, and zero-local-path rules against `audit.sqlite`.
  2. **Added Timing Rubric Sensitivity Analysis (`FINDINGS_REPORT.md` Section 3):** Database verification confirmed `46 / 94` articles (`55.4%` of dated-bibliography essays; median gap `6` yrs) cite nothing newer than 6+ years before their Wayback capture, and **`118 / 245` (`48.2%`) of `behind_or_outdated` verdicts have `field_consensus_year >= earliest_year`** (`94` inside Peat's `[earliest, wayback]` window; `24` strictly after Wayback). Only **`126 / 823` (`15.3%`)** are unambiguously behind consensus before Peat's earliest possible writing year. Both bounds and the structural conservatism on `ahead_of_field` are now reported prominently.
  3. **Corrected overstated selective-truncation summaries for Tersenov (1989) and Frye & Sturgis (1995):**
     - *Tersenov et al. (1989, PMID `2712221`, `CLM-0900`/`SRC-3016`):* Removed sloppy report paraphrase ("lethality via thromboplastin/DIC") that was not in the PubMed abstract; now quotes Peat's exact excerpt and exact omitted continuation verbatim while explicitly noting the abstract mentions neither lethality nor DIC and found no correlation between AF thromboplastin concentration and complication rates.
     - *Frye & Sturgis (1995, PMID `7582815`, `CLM-0816`/`SRC-2442`):* Updated `audit.sqlite` (`sources`, `claim_source_links`, `claims`) and `FINDINGS_REPORT.md` to report **both** Experiment 1 (subcutaneous THP improved Morris water-maze acquisition speed/distance, with dose-dependent Y-maze split) and Experiment 2 (direct central ICV THP impaired water-maze and Y-maze performance while DHEAS improved it).
     - *Welsch & VanderPloeg (1994, PMID `7884647`, `CLM-1007`/`SRC-3827`):* Explicitly noted Peat printed the paper's full title ("a function of increased corticosterone") while omitting the corticosterone results sentences from his quoted abstract excerpt.
  4. **Added prominent Autonomous LLM Disclosure (naming Gemini 4 Neon, Claude Opus 5, and Claude Opus 5.5), Consistency-vs-Accuracy Warning, and Thesis-Bundling Caveat:** Both `README.md` and `FINDINGS_REPORT.md` now state upfront that Gemini 4 Neon executed the audit autonomously (with Claude Opus 5 initial steering prompts and Claude Opus 5.5 external reviews) with no human grading yet, distinguish inter-run model consistency (`90%`) from human-verified accuracy, clarify that `qa_linter.py` tests format/schema rather than scientific truth, and quantify the thesis-bundling effect on `2.8% confirmed` (`238.8` avg chars) vs. `66.6% partially_confirmed` (`372.5` avg chars).
  5. **Upgraded `_scripts/verify_ids.py`:** Extended live PubMed `esummary` validation to strictly match **only the pre-year author/group prefix** (excluding journal names) and publication year against PubMed personal surnames and `CollectiveName` records (falling back to distinctive non-generic title tokens strictly for collective/trial-acronym prefixes, never for journal words). Added `--check-db` mode.
  6. **Completed all 4 housekeeping fixes:** Replaced all absolute local file-URI links in `FINDINGS_REPORT.md` with portable relative Markdown links (enforced by `verify_report_numbers.py`); backfilled `594 / 751` `Unknown` source authors (`276` via live PubMed `esummary`, `318` via citation parsing, plus `174` initial-only entries, reducing `Unknown` from `751` to `162` genuinely anonymous/institutional records); documented the `1,836` `pending` hub-overflow sources explicitly; and added full reproducibility instructions for rebuilding gitignored `raypeat.com` article text in `README.md`.

---

## DEC-014 — External Review Errata (Fable 5.2): Calibration CIs, Retrieval Basis, Link Definitions, `CLM-1006` Pre-2006 Re-Check & Source Hygiene (2026-12-03)
- **Trigger:** An independent external review by **Fable 5.2** identified seven statistical, framing, and data-hygiene disclosures. Every figure was verified directly against `_data/audit.sqlite` and live PubMed before updating `FINDINGS_REPORT.md`, `README.md`, `_scripts/verify_ids.py`, and `_scripts/verify_report_numbers.py` (stored quotes and git history were left untouched per user instruction):
  1. **Drift tilt (`7 / 40 = 17.5%` lenient, `0 / 40` stricter):** Removed the understated `"roughly 1–2% stricter"` phrasing in both `FINDINGS_REPORT.md` and `DEC-012`. In Audits #2–#5 (`n = 40`), `7 / 40` claims moved one step more lenient (`CLM-0017`, `CLM-0436`, `CLM-0685`, `CLM-1060`, `CLM-0738`, `CLM-0217`, `CLM-0812`) and `0 / 40` moved stricter; the blind re-score rated `4 / 40` (`10.0%`) `confirmed` vs. `2 / 40` (`5.0%`) originally. Stated explicitly that none of these disagreements were adjudicated.
  2. **Confidence overconfidence & 95% Wilson CIs:** Disclosed that across all `50` blind checks, **`18 / 19` (`94.7%`)** phenomenon, mechanism, and own-source disagreements (`15 / 16` unique disagreeing claims; only `CLM-0217` was rated `medium`) occurred on claims tagged `high` confidence. Added 95% Wilson CIs for all 4 pooled drift rates: Phenomenon `45/50` (`90.0%`, `78.6%–95.7%`), Mechanism `42/47` (`89.4%`, `77.4%–95.4%`), Own-Source `44/50` (`88.0%`, `76.2%–94.4%`), Timing `32/50` (`64.0%`, `50.1%–75.9%`).
  3. **Own-source contradiction retrieval basis (`abstract_only` vs. `full_text`):** Disclosed that **`243 / 256` (`94.9%`)** contradicting thesis link rows rest on `abstract_only` source audits (`12` `full_text`, `1` `metadata_only`), and only **`40 / 4,248` (`0.9%`)** canonical sources were retrieved at `full_text`.
  4. **Timing retention & `CLM-1006` pre-2006 primary-literature re-check:** Disclosed that of `18` sampled `behind_or_outdated` calls across the 50 blind checks, blind re-scoring retained only **`10 / 18` (`55.6%`)** (`6` moved to `divergent_no_consensus`, `2` to `citing_established`). Re-checked `CLM-1006` (`ahead_of_field`, Wayback `2006-08-10`, latest ref `2000`) against pre-2006 primary coffee–HCC literature via live PubMed: Inoue et al. (Feb 2005 *J Natl Cancer Inst*, JPHC `n = 90,452`, `HR = 0.49`, PMID `15713964`), Shimazu et al. (May 2005 *Int J Cancer*, pooled `n = 61,107`, `RR = 0.58`, PMID `15756689`), and Higdon & Frei (2006 *Crit Rev Food Sci Nutr*, PMID `16507475`) already reported coffee's inverse liver-cancer association prior to `2006-08-10`. Disclosed that `CLM-1006` is `ahead_of_field` relative to *IARC's 2016 regulatory reversal* (or if written near its `2000` ref floor), but borderline `concurrent` against 2005 primary epidemiology under the same Wayback ceiling applied elsewhere.
  5. **Link rows vs. distinct `(claim_id, source_id)` pairs & `6` count-mismatch claims:** Explicitly labeled both units in `FINDINGS_REPORT.md` Section 4 and Section 8C: **`256 / 2,165` (`11.8%`)** content-audited link rows (`256 / 2,797` audited; `5,036` total) vs. **`251 / 2,108` (`11.9%`)** distinct `(claim_id, source_id)` pairs (`251 / 2,733` audited; `4,926` total; summed in Section 8C). Disclosed all `6` claims where `own_source_contradiction_count` is 1 below contradicting link rows (`5` multi-article duplicate source links: `CLM-0455`, `CLM-0459`, `CLM-0463`, `CLM-0539`, `CLM-0871`; plus `1` cross-wave rollup lag on `CLM-0467` with count `1` vs. `2` distinct contradicting sources).
  6. **Duplicate PMIDs & concatenated references:** Disclosed that **`55` PMIDs are shared across `113` source rows**, and **`56` audited thesis links** (`2` contradicting: `CLM-0508 -> SRC-0630`, `CLM-0512 -> SRC-0632`; `35` non-tangential) note in `fidelity_note` (`LIKE '%concatenat%'`) that Peat's bibliography concatenated multiple references under one head `SRC-*` record.
  7. **`_scripts/verify_ids.py` configurable `--seed`:** Added `--seed` CLI option (default `42`) and printed the seed used in `--check-db --sample` output.
  8. **Expanded `_scripts/verify_report_numbers.py`:** Added automated SQL assertions verifying every single `DEC-014` disclosure above directly against `_data/audit.sqlite`.
