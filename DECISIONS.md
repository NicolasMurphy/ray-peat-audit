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
