---
type: index
tags:
  - ray-peat-audit
---

# Ray Peat Audit — Complete 94-Article Corpus Index

> **Important Disclosure (Autonomous LLM Audit — No Systematic Human Grading Yet):** This entire audit—thesis extraction, canonicalization, source auditing, verdict adjudication, all 5 blind calibration drift checks, and report drafting—was executed autonomously by **Gemini 4 Neon** (in Antigravity) against live PubMed, OpenAlex, openFDA, and web primary/regulatory literature. Initial scoping/steering prompts were drafted with **Claude Opus 5**, and independent post-run repository reviews were conducted by **Claude Opus 5.5** (`DEC-013`) and **Fable 5.2** (`DEC-014`; plus an external blind re-score of `30` random theses agreeing on `26 / 30` phenomenon and `21 / 24` mechanism verdicts, `DEC-016`). Two targeted **human-flagged, AI-assisted** verdict reviews (`DEC-015` on `CLM-0415`/`CLM-0685` plus `5` flagged `refuted` PUFA verdicts; `DEC-016` on `CLM-0850`) have been completed, **but no human domain expert has yet systematically graded a random sample of verdicts.** The 50-claim internal blind drift audits measure *inter-run model consistency*, not independent human-verified accuracy. See [FINDINGS_REPORT.md](FINDINGS_REPORT.md) for the complete empirical analysis and caveats, and [DECISIONS.md](DECISIONS.md) for all judgment calls (`DEC-001`–`DEC-016`) and drift tables.

## Headline Corpus Stats
- **Coverage:** **`94 / 94` unique English Ray Peat articles** (`94/94` Wayback-dated) → **`823 / 823` canonical theses verified (`100.0%`)**, backed by **`7,109` unique live-verified PMIDs** and **`262` regulator documents** (`0` schema/format errors on `qa_linter.py`).
- **Bare Assertion Rate (Full Corpus):** **`149 / 823` canonical theses (`18.1%`)** carry **zero** Peat-cited sources anywhere (`own_source_contradicts = not_applicable`); at the individual passage level, **`1,954 / 4,397` occurrences (`44.4%`)** are asserted bare (`asserted_bare`) or with vague attribution only (`vague_attribution`).
- **Own-Source Contradictions:** **`190 / 674` cited theses (`28.2%`)** — and **`190 / 592` (`32.1%`)** of cited theses with ≥1 retrievable content-audited source — are directly contradicted by Peat's own cited papers (`256` contradicting `claim → source` links, conservative lower bound due to the 6-source/claim hub cap).
- **Sources & Coverage:** `4,248` canonical Peat-cited sources (`2,412` audited; `1,836` `pending` overflow links on multi-article hubs capped at 6 prioritized sources/claim under `DEC-011`; `162` genuinely anonymous/institutional `Unknown` author records; `5,045` citation edges).
- **Background Trivia (tagged separately):** `54` | **Dropped Rhetoric (archived):** `17`.

## Dual-Verdict & Timing Scorecard (`n = 823` Canonical Theses)
- **Phenomenon ("Does it happen?"):** `confirmed` **23** (`2.8%`) · `partially_confirmed` **548** (`66.6%`) · `mixed_or_contested` **49** (`6.0%`) · `refuted` **202** (`24.5%`) · `unverifiable` **1** (`0.1%`) *(note: thesis-level bundling of multi-clause arguments structurally pushes compound claims into `partially_confirmed` rather than pure `confirmed`)*
- **Mechanism ("Is his explanation right?", among `695` proposing one; `128` `none_proposed`):** `confirmed` **8** (`1.2%`) · `partially_right` **352** (`50.6%`) · `wrong_mechanism` **334** (`48.1%`) · `plausible_untested` **1** (`0.1%`)
- **Timing vs. Field:** `ahead_of_field` **1** (`0.1%`) · `concurrent` **16** (`1.9%`) · `citing_established` **264** (`32.1%`) · `behind_or_outdated` **245** (`29.8%`; `126` unambiguously before Peat's earliest possible year — see sensitivity caveat in [FINDINGS_REPORT.md](FINDINGS_REPORT.md)) · `divergent_no_consensus` **297** (`36.1%`)
- **Evidence Scope & Confidence:** `human_rct_or_regulator` **486** (`59.1%`) · `human_observational` **191** (`23.2%`) · `animal_in_vivo` **124** (`15.1%`) · `in_vitro_only` **22** (`2.7%`) | Confidence: `high` **799** (`97.1%`) · `medium` **24** (`2.9%`) · `low` **0** (`0.0%`).

## How This Audit Was Built & Reproducibility
- **Database:** All structured verdicts, occurrences, Peat-cited sources, live-verified evidence, search logs, and drift audits live in [`_data/audit.sqlite`](_data/audit.sqlite) (schema in [`_scripts/schema.sql`](_scripts/schema.sql)).
- **Rebuilding gitignored article text:** Copyrighted raw `raypeat.com` HTML/clean text (`_data/raw_html/`, `_data/clean_text/`, `_data/parsed/`) is gitignored so this repository does not redistribute full third-party articles. To rebuild local copies from `raypeat.com` and the Wayback Machine, run:
  ```bash
  python3 _scripts/fetch_all_corpus.py
  python3 _scripts/parse_articles.py
  ```
- **Automated Verification Gates (format, ID/label concordance, and report-to-DB parity):**
  ```bash
  python3 _scripts/qa_linter.py                                   # Format/schema/banned-domain/link-integrity check (does NOT grade scientific truth)
  python3 _scripts/verify_ids.py --check-db --sample 400 --seed 42  # Live PubMed esummary check of PMID existence + strict pre-year author/year concordance
  python3 _scripts/verify_report_numbers.py                       # Cross-checks all report tables, counts, sensitivity bounds, CIs & links against audit.sqlite
  python3 _scripts/export_obsidian.py                             # Re-exports Articles/, Claims/, Sources/, Views/*.base, and README.md
  ```

## Reports & Dashboards
- [FINDINGS_REPORT.md](FINDINGS_REPORT.md) — Complete empirical synthesis, timing sensitivity analysis, self-audit, and Peat's best & worst calls
- [DECISIONS.md](DECISIONS.md) — Autonomous judgment calls (`DEC-001`–`DEC-014`), human-flagged reviews (`DEC-015`–`DEC-016`), and all 5 blind calibration drift audits
- [Views/Claims Dashboard.base](Views/Claims%20Dashboard.base) · [Views/Source Priority.base](Views/Source%20Priority.base) · [Views/Unverifiable Queue.base](Views/Unverifiable%20Queue.base)

## Articles Audited (94)
- [[Articles/Estrogen-Receptors-what-do-they-explain|Estrogen Receptors - what do they explain?]] (latest cited: `1998`, Wayback first seen: `2014-06-26`)
- [[Articles/adaptive-substance|Adaptive substance, creative regeneration: Mainstream science, repression, and creativity]] (latest cited: `2005`, Wayback first seen: `2008-01-19`)
- [[Articles/aging-estrogen-progesterone|Aging, estrogen, and progesterone.]] (latest cited: `2000`, Wayback first seen: `2006-08-10`)
- [[Articles/aging-eyes|Aging Eyes, Infant Eyes, and Excitable Tissues]] (latest cited: `2001`, Wayback first seen: `2007-12-29`)
- [[Articles/altitude-mortality|Altitude and Mortality.]] (latest cited: `1999`, Wayback first seen: `2007-10-18`)
- [[Articles/alzheimers|Alzheimer's: The problem of Alzheimer's disease as a clue to immortality - part 1.]] (latest cited: `1995`, Wayback first seen: `2007-12-29`)
- [[Articles/alzheimers2|Alzheimer's: The problem of Alzheimer's disease as a clue to immortality - part 2.]] (latest cited: `1995`, Wayback first seen: `2006-10-31`)
- [[Articles/aspirin-brain-cancer|Aspirin, brain and cancer.]] (latest cited: `2002`, Wayback first seen: `2007-12-25`)
- [[Articles/authoritarians|Academic authoritarians, language, metaphor, animals, and science]] (latest cited: `2008`, Wayback first seen: `2010-01-12`)
- [[Articles/autonomic-systems|Autonomic systems.]] (latest cited: `None`, Wayback first seen: `2007-12-29`)
- [[Articles/bleeding-clotting-cancer|Bleeding, clotting, cancer.]] (latest cited: `2003`, Wayback first seen: `2007-12-29`)
- [[Articles/bonedensity|Bone Density: First Do No Harm.]] (latest cited: `2000`, Wayback first seen: `2006-08-13`)
- [[Articles/breastcancer|Breast Cancer.]] (latest cited: `2001`, Wayback first seen: `2006-06-07`)
- [[Articles/caffeine|Caffeine: A vitamin-like nutrient, or adaptogen. Questions about tea and coffee, cancer and other degenerative diseases, and the hormones.]] (latest cited: `2000`, Wayback first seen: `2006-08-10`)
- [[Articles/calcium|Calcium and Disease: Hypertension, organ calcification, & shock, vs. respiratory energy]] (latest cited: `2002`, Wayback first seen: `2010-01-10`)
- [[Articles/cancer-disorder-energy|Cancer: Disorder and Energy]] (latest cited: `2012`, Wayback first seen: `2013-07-02`)
- [[Articles/cancer-progesterone|Preventing and treating cancer with progesterone.]] (latest cited: `2006`, Wayback first seen: `2007-12-29`)
- [[Articles/carrageenan|Food-junk and some mystery ailments: Fatigue, Alzheimer's, Colitis, Immunodeficiency.]] (latest cited: `1997`, Wayback first seen: `2005-12-16`)
- [[Articles/cascara-energy-cancer-fda-laxative-abuse|Cascara, energy, cancer and the FDA's laxative abuse]] (latest cited: `2009`, Wayback first seen: `2012-06-02`)
- [[Articles/cataracts-water-energy-light-aging|Cataracts: water, energy, light, and aging]] (latest cited: `2013`, Wayback first seen: `2015-10-17`)
- [[Articles/cholesterol-longevity|Cholesterol, longevity, intelligence, and health.]] (latest cited: `2005`, Wayback first seen: `2007-05-01`)
- [[Articles/co2|Protective CO2 and aging]] (latest cited: `2011`, Wayback first seen: `2011-02-25`)
- [[Articles/coconut-oil|Coconut Oil.]] (latest cited: `None`, Wayback first seen: `2007-02-20`)
- [[Articles/coronaryprogesterone|Progesterone, not estrogen, is the coronary protection factor of women.]] (latest cited: `1999`, Wayback first seen: `2006-06-07`)
- [[Articles/dark-side-of-stress-learned-helplessness|The dark side of stress (learned helplesness)]] (latest cited: `None`, Wayback first seen: `2016-02-04`)
- [[Articles/diabetes|Diabetes, scleroderma, oils and hormones.]] (latest cited: `1995`, Wayback first seen: `2007-12-29`)
- [[Articles/eclampsia|Eclampsia in the Real Organism: A Paradigm of General Distress Applicable in Infants, Adults, Etc.]] (latest cited: `1996`, Wayback first seen: `2007-12-29`)
- [[Articles/edema-heart-failure-hypertension-sarcopenia|When energy fails: Edema, heart failure, hypertension, sarcopenia, etc.]] (latest cited: `2012`, Wayback first seen: `2013-07-01`)
- [[Articles/epilepsy-progesterone|Epilepsy and Progesterone.]] (latest cited: `1996`, Wayback first seen: `2007-10-05`)
- [[Articles/estriol-des-ddt|Estriol, DES, DDT, etc.]] (latest cited: `1997`, Wayback first seen: `2006-08-10`)
- [[Articles/estrogen-age-stress|Estrogen - Age Stress Hormone.]] (latest cited: `None`, Wayback first seen: `2009-10-06`)
- [[Articles/estrogen-osteoporosis|Estrogen and Osteoporosis.]] (latest cited: `2000`, Wayback first seen: `2007-01-26`)
- [[Articles/estrogen-progesterone-cancer|Estrogen, progesterone, and cancer: Conflicts of interest in regulation and product promotion]] (latest cited: `2006`, Wayback first seen: `2007-12-29`)
- [[Articles/fatigue-aging-recuperation|Fatigue, aging, and recuperation]] (latest cited: `2005`, Wayback first seen: `2014-06-14`)
- [[Articles/fats-degeneration3|Fats and degeneration.]] (latest cited: `None`, Wayback first seen: `2009-12-13`)
- [[Articles/fats-functions-malfunctions|Fats, functions & malfunctions]] (latest cited: `2011`, Wayback first seen: `2013-07-02`)
- [[Articles/fishoil|The Great Fish Oil Experiment]] (latest cited: `2005`, Wayback first seen: `2008-01-19`)
- [[Articles/gelatin|Gelatin, stress, longevity]] (latest cited: `2003`, Wayback first seen: `2010-01-19`)
- [[Articles/genes-carbon-dioxide-adaptation|Genes, Carbon Dioxide and Adaptation]] (latest cited: `1997`, Wayback first seen: `2012-06-08`)
- [[Articles/glucose-sucrose-diabetes|Glucose and sucrose for diabetes]] (latest cited: `2008`, Wayback first seen: `2012-06-13`)
- [[Articles/glycemia|Glycemia, starch, and sugar in context]] (latest cited: `2002`, Wayback first seen: `2009-09-02`)
- [[Articles/growth-hormone|Growth hormone: Hormone of Stress, Aging, and Death?]] (latest cited: `1999`, Wayback first seen: `2013-07-02`)
- [[Articles/heart-hormones|Heart and hormones]] (latest cited: `2013`, Wayback first seen: `2015-09-18`)
- [[Articles/hot-flashes-energy-aging|Hot flashes, energy, and aging]] (latest cited: `2012`, Wayback first seen: `2013-07-02`)
- [[Articles/howdoyouknow|How do you know? Students, patients, and discovery]] (latest cited: `2010`, Wayback first seen: `2011-02-25`)
- [[Articles/hypothyroidism|TSH, temperature, pulse rate, and other indicators in hypothyroidism]] (latest cited: `2003`, Wayback first seen: `2008-01-19`)
- [[Articles/immunodeficiency|Immunodeficiency, dioxins, stress, and the hormones.]] (latest cited: `1999`, Wayback first seen: `2007-12-29`)
- [[Articles/imprinting|Estrogen, memory and heredity: Imprinting and the stress response]] (latest cited: `1998`, Wayback first seen: `2009-11-16`)
- [[Articles/intelligence|Intelligence and metabolism]] (latest cited: `2000`, Wayback first seen: `2010-01-20`)
- [[Articles/intuitive-knowledge|Intuitive knowledge and its development]] (latest cited: `2000`, Wayback first seen: `2010-05-12`)
- [[Articles/iron-dangers|Iron's Dangers.]] (latest cited: `1994`, Wayback first seen: `2007-12-29`)
- [[Articles/lactate|Lactate vs. CO2 in wounds, sickness, and aging; the other approach to cancer]] (latest cited: `2008`, Wayback first seen: `2009-08-03`)
- [[Articles/leakiness|Leakiness, aging, and cancer.]] (latest cited: `None`, Wayback first seen: `2007-12-29`)
- [[Articles/madcow|BSE ("mad cow"), scrapie, etc.: Stimulated amyloid degeneration and the toxic fats.]] (latest cited: `2004`, Wayback first seen: `2007-03-12`)
- [[Articles/meat-physiology-stress|Meat physiology, stress, and degenerative physiology]] (latest cited: `2005`, Wayback first seen: `2014-02-13`)
- [[Articles/membranes|Membranes, plasma membranes, and surfaces]] (latest cited: `1993`, Wayback first seen: `2010-01-20`)
- [[Articles/menopause|Menopause and its causes.]] (latest cited: `1995`, Wayback first seen: `2007-12-29`)
- [[Articles/milk|Milk in context: allergies, ecology, and some myths]] (latest cited: `2011`, Wayback first seen: `2011-02-26`)
- [[Articles/mitochondria-mortality|Mitochondria and mortality]] (latest cited: `1999`, Wayback first seen: `2016-02-23`)
- [[Articles/ms|Multiple sclerosis, protein, fats, and progesterone]] (latest cited: `2000`, Wayback first seen: `2009-10-08`)
- [[Articles/multiple-sclerosis|Multiple Sclerosis and other hormone-related brain syndromes]] (latest cited: `1993`, Wayback first seen: `2013-07-07`)
- [[Articles/natural-estrogens|Natural Estrogens]] (latest cited: `1998`, Wayback first seen: `2008-03-16`)
- [[Articles/oils-in-context|Oils in Context.]] (latest cited: `1986`, Wayback first seen: `2007-05-01`)
- [[Articles/osteoporosis|Osteoporosis, harmful calcification, and nerve/muscle malfunctions.]] (latest cited: `1997`, Wayback first seen: `2007-12-29`)
- [[Articles/osteoporosis-aging|Osteoporosis, aging, tissue renewal, and product science]] (latest cited: `2011`, Wayback first seen: `2012-06-08`)
- [[Articles/pathological-science-general-electric|Pathological Science & General Electric: Threatening the paradigm]] (latest cited: `2007`, Wayback first seen: `2012-06-08`)
- [[Articles/phosphate-activation-aging|Phosphate, activation, and aging]] (latest cited: `2012`, Wayback first seen: `2013-07-02`)
- [[Articles/physiology-texts-and-the-real-world|Physiology texts and the real world]] (latest cited: `None`, Wayback first seen: `2016-02-04`)
- [[Articles/progesterone-deceptions|Progesterone Deceptions]] (latest cited: `1986`, Wayback first seen: `2007-12-29`)
- [[Articles/progesterone-summaries|Progesterone Summaries]] (latest cited: `None`, Wayback first seen: `2007-12-29`)
- [[Articles/prostate-cancer|Prostate Cancer]] (latest cited: `1998`, Wayback first seen: `2013-07-11`)
- [[Articles/regeneration-degeneration|Regeneration and degeneration: Types of inflammation change with aging]] (latest cited: `2010`, Wayback first seen: `2012-06-08`)
- [[Articles/rosacea-inflammation-aging|Rosacea, inflammation, and aging: The inefficiency of stress]] (latest cited: `2007`, Wayback first seen: `2013-07-02`)
- [[Articles/ru486|RU486, Cancer, Estrogen, and Progesterone]] (latest cited: `2006`, Wayback first seen: `2007-12-29`)
- [[Articles/salt|Salt, energy, metabolic rate, and longevity]] (latest cited: `2007`, Wayback first seen: `2011-02-20`)
- [[Articles/serotonin-depression-aggression|Serotonin, depression, and aggression: The problem of brain energy]] (latest cited: `2000`, Wayback first seen: `2012-06-13`)
- [[Articles/serotonin-disease-aging-inflammation|Serotonin: Effects in disease, aging and inflammation]] (latest cited: `2011`, Wayback first seen: `2015-10-17`)
- [[Articles/stemcells|Stem cells, cell culture, and culture: Issues in regeneration]] (latest cited: `2007`, Wayback first seen: `2008-03-16`)
- [[Articles/sugar-issues|Sugar issues]] (latest cited: `2010`, Wayback first seen: `2012-05-31`)
- [[Articles/the-cancer-matrix|The Cancer Matrix]] (latest cited: `2013`, Wayback first seen: `2015-10-05`)
- [[Articles/three-hormones|Progesterone Pregnenolone & DHEA - Three Youth-Associated Hormones.]] (latest cited: `None`, Wayback first seen: `2007-12-10`)
- [[Articles/thyroid|Thyroid: Therapies, Confusion, and Fraud.]] (latest cited: `1999`, Wayback first seen: `2007-12-29`)
- [[Articles/thyroid-insanities|Thyroid, insomnia, and the insanities: Commonalities in disease]] (latest cited: `2000`, Wayback first seen: `2012-06-13`)
- [[Articles/tissue-bound-estrogen|Tissue-bound estrogen in aging]] (latest cited: `2000`, Wayback first seen: `2008-03-16`)
- [[Articles/tissue-destruction|Blocking Tissue Destruction.]] (latest cited: `None`, Wayback first seen: `2007-12-29`)
- [[Articles/transparency-cataracts|The transparency of life: Cataracts as a model of age-related disease.]] (latest cited: `1997`, Wayback first seen: `2007-12-29`)
- [[Articles/tryptophan-serotonin-aging|Tryptophan, serotonin, and aging.]] (latest cited: `2006`, Wayback first seen: `2006-07-16`)
- [[Articles/unsaturated-oils|Unsaturated Vegetable Oils: Toxic.]] (latest cited: `1997`, Wayback first seen: `2007-02-20`)
- [[Articles/unsaturatedfats|Unsaturated fatty acids: Nutritionally essential, or toxic?]] (latest cited: `2005`, Wayback first seen: `2008-01-19`)
- [[Articles/unsuitablefats|Suitable Fats, Unsuitable Fats: Issues in Nutrition]] (latest cited: `2006`, Wayback first seen: `2008-02-06`)
- [[Articles/vegetables|Vegetables, etc. - Who Defines Food?]] (latest cited: `2000`, Wayback first seen: `2007-01-29`)
- [[Articles/vitamin-e|Vitamin E: Estrogen antagonist, energy promoter, and anti-inflammatory]] (latest cited: `2001`, Wayback first seen: `2007-12-29`)
- [[Articles/water|Water: swelling, tension, pain, fatigue, aging]] (latest cited: `2005`, Wayback first seen: `2009-04-04`)
- [[Articles/william-blake|William Blake as biological visionary. Can art instruct science?]] (latest cited: `None`, Wayback first seen: `2007-12-07`)
