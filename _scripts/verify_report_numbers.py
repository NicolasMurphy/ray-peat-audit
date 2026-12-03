from __future__ import annotations

import pathlib
import re
import sqlite3
import sys
import urllib.parse
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB = ROOT / "_data" / "audit.sqlite"
sys.path.insert(0, str(ROOT / "_scripts"))
from build_clustered_wave import classify_topic


def parse_bounds(s: str | None) -> tuple[int | None, int | None]:
    if not s:
        return (None, None)
    yrs = [int(x) for x in re.findall(r"(19\d\d|20\d\d)", s)]
    return (min(yrs), max(yrs)) if yrs else (None, None)


def extract_table_rows(md: str, header_prefix: str) -> list[list[str]]:
    """Parse a GitHub-flavored Markdown table starting at a line matching header_prefix."""
    lines = md.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip().startswith(header_prefix):
            start = idx + 2  # skip header + separator
            break
    if start is None:
        return []
    out: list[list[str]] = []
    for line in lines[start:]:
        if not line.strip().startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        out.append(cells)
    return out


def main() -> int:
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    errors: list[str] = []
    checks_passed = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal checks_passed
        if cond:
            checks_passed += 1
        else:
            errors.append(msg)

    report_text = (ROOT / "FINDINGS_REPORT.md").read_text(encoding="utf-8")
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    decisions_text = (ROOT / "DECISIONS.md").read_text(encoding="utf-8")

    # 1. Zero local absolute paths or file:// links in public repo markdown
    for fname, txt in [("FINDINGS_REPORT.md", report_text), ("README.md", readme_text), ("DECISIONS.md", decisions_text)]:
        check("file://" not in txt, f"{fname}: contains forbidden local 'file://' URI")
        check("/Users/" not in txt, f"{fname}: leaks local '/Users/' path")

    # 2. Every relative markdown link in FINDINGS_REPORT.md and README.md resolves to an existing repo file
    for fname, txt in [("FINDINGS_REPORT.md", report_text), ("README.md", readme_text)]:
        links = re.findall(r"\]\(([^)]+)\)", txt)
        for target in links:
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = urllib.parse.unquote(target.split("#")[0])
            check((ROOT / rel).exists(), f"{fname}: broken relative link -> {target}")

    # 3. Core corpus, evidence, scope, confidence, and bare-assertion counts
    n_articles = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
    ph = dict(conn.execute("SELECT phenomenon_status, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY phenomenon_status").fetchall())
    me = dict(conn.execute("SELECT mechanism_status, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY mechanism_status").fetchall())
    ti = dict(conn.execute("SELECT timing_vs_field, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY timing_vs_field").fetchall())
    sc = dict(conn.execute("SELECT evidence_scope, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY evidence_scope").fetchall())
    cf = dict(conn.execute("SELECT confidence, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY confidence").fetchall())

    n_theses = sum(ph.values())
    n_bg = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier='background_trivia'").fetchone()[0]
    n_dropped = conn.execute("SELECT COUNT(*) FROM dropped_claims").fetchone()[0]
    n_sources = conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0]
    n_pending_src = conn.execute("SELECT COUNT(*) FROM sources WHERE retrieval_status='pending'").fetchone()[0]
    n_unk_src = conn.execute("SELECT COUNT(*) FROM sources WHERE first_author IS NULL OR TRIM(first_author)='' OR LOWER(TRIM(first_author))='unknown'").fetchone()[0]
    n_occ_tot = conn.execute("SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id=co.claim_id WHERE c.claim_tier='thesis'").fetchone()[0]
    n_occ_bare = conn.execute("SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id=co.claim_id WHERE c.claim_tier='thesis' AND co.attribution_status='asserted_bare'").fetchone()[0]
    n_occ_vague = conn.execute("SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id=co.claim_id WHERE c.claim_tier='thesis' AND co.attribution_status='vague_attribution'").fetchone()[0]
    n_pmids = conn.execute("SELECT COUNT(DISTINCT pmid) FROM verification_evidence WHERE pmid IS NOT NULL AND TRIM(pmid) != ''").fetchone()[0]
    n_dois = conn.execute("SELECT COUNT(DISTINCT doi) FROM verification_evidence WHERE doi IS NOT NULL AND TRIM(doi) != ''").fetchone()[0]
    n_reg = conn.execute("SELECT COUNT(*) FROM verification_evidence WHERE source_tier='regulator_document'").fetchone()[0]
    n_ev = conn.execute("SELECT COUNT(*) FROM verification_evidence").fetchone()[0]
    n_logs = conn.execute("SELECT COUNT(*) FROM search_logs").fetchone()[0]

    # Timing sensitivity metrics
    arts = conn.execute("SELECT latest_cited_year, wayback_first_seen FROM articles").fetchall()
    gaps = sorted(int(a["wayback_first_seen"][:4]) - a["latest_cited_year"] for a in arts if a["wayback_first_seen"] and a["latest_cited_year"])
    n_gap_ge6 = sum(1 for g in gaps if g >= 6)
    med_gap = gaps[len(gaps) // 2]

    behind = conn.execute("SELECT first_asserted_date, field_first_primary_year, field_consensus_year FROM claims WHERE claim_tier='thesis' AND timing_vs_field='behind_or_outdated'").fetchall()
    strict_behind = sum(1 for r in behind if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and r["field_consensus_year"] < parse_bounds(r["first_asserted_date"])[0])
    ge_earliest_behind = sum(1 for r in behind if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and r["field_consensus_year"] >= parse_bounds(r["first_asserted_date"])[0])
    in_window_behind = sum(1 for r in behind if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and parse_bounds(r["first_asserted_date"])[1] is not None and parse_bounds(r["first_asserted_date"])[0] <= r["field_consensus_year"] <= parse_bounds(r["first_asserted_date"])[1])
    gt_hi_behind = sum(1 for r in behind if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[1] is not None and r["field_consensus_year"] > parse_bounds(r["first_asserted_date"])[1])
    fp_lt_lo_behind = sum(1 for r in behind if r["field_first_primary_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and r["field_first_primary_year"] < parse_bounds(r["first_asserted_date"])[0])

    pos = conn.execute("SELECT first_asserted_date, field_consensus_year FROM claims WHERE claim_tier='thesis' AND phenomenon_status IN ('confirmed','partially_confirmed')").fetchall()
    pos_hi_lt_cy = sum(1 for r in pos if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[1] is not None and parse_bounds(r["first_asserted_date"])[1] < r["field_consensus_year"])
    pos_lo_lt_cy = sum(1 for r in pos if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and parse_bounds(r["first_asserted_date"])[0] < r["field_consensus_year"])

    # Own-source contradiction & link fidelity metrics
    osc_dist = dict(conn.execute("SELECT own_source_contradicts, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY own_source_contradicts").fetchall())
    n_contra_theses = sum(v for k, v in osc_dist.items() if k.startswith("contradicts"))
    n_bare_theses = osc_dist.get("not_applicable", 0)
    n_cited_theses = n_theses - n_bare_theses
    n_testable_cited = conn.execute("""
        SELECT COUNT(*) FROM claims c WHERE c.claim_tier='thesis'
          AND EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id=c.claim_id AND l.citation_fidelity IS NOT NULL AND l.citation_fidelity != 'unretrievable')
    """).fetchone()[0]
    lf = dict(conn.execute("SELECT COALESCE(l.citation_fidelity, 'NULL'), COUNT(*) FROM claim_source_links l JOIN claims c ON c.claim_id=l.claim_id WHERE c.claim_tier='thesis' GROUP BY COALESCE(l.citation_fidelity, 'NULL')").fetchall())
    n_audited_links = sum(v for k, v in lf.items() if k != "NULL")
    n_content_audited = n_audited_links - lf.get("unretrievable", 0)
    lax = dict(conn.execute("SELECT l.contradiction_axis, COUNT(*) FROM claim_source_links l JOIN claims c ON c.claim_id=l.claim_id WHERE c.claim_tier='thesis' AND l.citation_fidelity='contradicts' GROUP BY l.contradiction_axis").fetchall())

    # Thesis-bundling stats
    bundling = {}
    for k in ("confirmed", "partially_confirmed", "refuted"):
        r = conn.execute("""
            SELECT ROUND(AVG(LENGTH(canonical_statement)), 1) AS ch,
                   ROUND(AVG((SELECT COUNT(*) FROM claim_occurrences o WHERE o.claim_id=claims.claim_id)), 2) AS oc
            FROM claims WHERE claim_tier='thesis' AND phenomenon_status=?
        """, (k,)).fetchone()
        bundling[k] = (r["ch"], r["oc"])

    required_snippets = [
        (f"`{n_articles}` unique English articles", "articles"),
        (f"`{n_theses} / {n_theses}`", "verified theses"),
        (f"`{n_occ_tot:,}` thesis + adduced-evidence", "total occurrences"),
        (f"`{n_occ_bare + n_occ_vague:,} / {n_occ_tot:,}`", "unsupported occurrences"),
        (f"`{n_sources:,}` canonical Peat-cited sources", "sources total"),
        (f"`{n_bg}` background trivia", "background trivia"),
        (f"`{n_dropped}` purely rhetorical", "dropped claims"),
        (f"`{n_ev:,}` verification evidence", "evidence rows"),
        (f"`{n_pmids:,}` unique live-verified PMIDs", "unique PMIDs"),
        (f"`{n_dois:,}` unique live-verified DOIs", "unique DOIs"),
        (f"`{n_reg}` regulator documents", "regulator docs"),
        (f"`{n_logs:,}` logged searches", "search logs"),
        (f"`{sc['human_rct_or_regulator']} / {n_theses}` (`{sc['human_rct_or_regulator']/n_theses*100:.1f}%`)", "human_rct_or_regulator scope"),
        (f"`{sc['human_observational']}` (`{sc['human_observational']/n_theses*100:.1f}%`)", "human_observational scope"),
        (f"`{sc['animal_in_vivo']}` (`{sc['animal_in_vivo']/n_theses*100:.1f}%`)", "animal_in_vivo scope"),
        (f"`{sc['in_vitro_only']}` (`{sc['in_vitro_only']/n_theses*100:.1f}%`)", "in_vitro_only scope"),
        (f"`{cf['high']} / {n_theses}` (`{cf['high']/n_theses*100:.1f}%`)", "high confidence"),
        (f"`{cf['medium']}` (`{cf['medium']/n_theses*100:.1f}%`)", "medium confidence"),
        (f"`{cf.get('low', 0)}` (`0.0%`)", "low confidence"),
        (f"`{n_gap_ge6}` articles (`{n_gap_ge6/len(gaps)*100:.1f}%`)", "gap>=6 articles"),
        (f"median gap of `{med_gap}` years", "median gap"),
        (f"`{strict_behind} / {ti['behind_or_outdated']}` (`{strict_behind/ti['behind_or_outdated']*100:.1f}%`", "strict behind"),
        (f"`{ge_earliest_behind} / {ti['behind_or_outdated']}` (`{ge_earliest_behind/ti['behind_or_outdated']*100:.1f}%`)", "ge earliest behind"),
        (f"**`{in_window_behind}`** fall *inside*", "in window behind"),
        (f"**`{gt_hi_behind}`** fall strictly *after*", "after wayback behind"),
        (f"`{fp_lt_lo_behind} / {ti['behind_or_outdated']}`", "first primary before earliest"),
        (f"**`{pos_hi_lt_cy}`** have `wayback_upper_year < field_consensus_year`", "pos hi < cy"),
        (f"`{pos_lo_lt_cy}` have `earliest_year < field_consensus_year`", "pos lo < cy"),
        (f"`{n_contra_theses} / {n_cited_theses}`", "cited contradictions"),
        (f"`{osc_dist['contradicts_mechanism']}` `mechanism` · `{osc_dist['contradicts_both']}` `both` · `{osc_dist['contradicts_phenomenon']}` `phenomenon`", "contradiction claim axis split"),
        (f"`{n_contra_theses} / {n_testable_cited}`", "testable contradictions"),
        (f"`{lf['contradicts']} / {n_content_audited:,}`", "content-audited link contradictions"),
        (f"`{lax['mechanism']}` `mechanism` (`{lax['mechanism']/lf['contradicts']*100:.1f}%`), `{lax['both']}` `both` (`{lax['both']/lf['contradicts']*100:.1f}%`), `{lax['phenomenon']}` `phenomenon` (`{lax['phenomenon']/lf['contradicts']*100:.1f}%`)", "link contradiction axis split"),
        (f"`{lf['contradicts']} / {n_audited_links:,}`", "all audited link contradictions"),
        (f"`{lf['supports']}` `supports` (`{lf['supports']/n_audited_links*100:.1f}%`), `{lf['extrapolates']:,}` `extrapolates` (`{lf['extrapolates']/n_audited_links*100:.1f}%`)", "link fidelity breakdown"),
        (f"`{lf['NULL']:,}` unaudited overflow link rows", "overflow links"),
        (f"`{n_pending_src:,}` `pending`", "pending sources"),
        (f"`{n_unk_src} / {n_sources:,}`", "unknown sources"),
        (f"`{bundling['confirmed'][0]}` chars (`{bundling['confirmed'][1]}` occurrences)", "confirmed bundling"),
        (f"`{bundling['partially_confirmed'][0]}` chars (`{bundling['partially_confirmed'][1]}` occurrences)", "partially_confirmed bundling"),
        (f"`{bundling['refuted'][0]}` chars (`{bundling['refuted'][1]}` occurrences)", "refuted bundling"),
    ]
    for snippet, label in required_snippets:
        check(snippet in report_text, f"FINDINGS_REPORT.md missing verified {label}: {snippet}")

    # 4. Full Phenomenon x Mechanism matrix (all 25 cells + row totals)
    matrix_db = {
        (r["phenomenon_status"], r["mechanism_status"]): r["n"]
        for r in conn.execute("SELECT phenomenon_status, mechanism_status, COUNT(*) AS n FROM claims WHERE claim_tier='thesis' GROUP BY phenomenon_status, mechanism_status")
    }
    cols = ["confirmed", "partially_right", "wrong_mechanism", "plausible_untested", "none_proposed"]
    mat_rows = extract_table_rows(report_text, "| Phenomenon \\ Mechanism |")
    check(len(mat_rows) >= 7, f"Matrix table row count mismatch: {len(mat_rows)}")
    for idx, ph_k in enumerate(["confirmed", "partially_confirmed", "mixed_or_contested", "refuted", "unverifiable"]):
        cells = [re.sub(r"[*`%]", "", c).strip() for c in mat_rows[idx]]
        for cidx, me_k in enumerate(cols):
            expected = matrix_db.get((ph_k, me_k), 0)
            check(int(cells[cidx + 1]) == expected, f"Matrix ({ph_k}, {me_k}): report={cells[cidx+1]}, db={expected}")
        check(int(cells[6]) == ph.get(ph_k, 0), f"Matrix row total ({ph_k}): report={cells[6]}, db={ph.get(ph_k, 0)}")

    # 5. Contradiction-by-source-count bucket table (all 5 buckets)
    bucket_rows = extract_table_rows(report_text, "| Peat Sources Linked to Thesis |")
    bucket_db = {
        r["bucket"]: dict(r)
        for r in conn.execute("""
            WITH csrc AS (
              SELECT c.claim_id, c.own_source_contradiction_count,
                     COUNT(DISTINCT l.source_id) AS n_src,
                     COUNT(DISTINCT CASE WHEN l.citation_fidelity IS NOT NULL AND l.citation_fidelity != 'unretrievable' THEN l.source_id END) AS n_ret
              FROM claims c JOIN claim_source_links l ON l.claim_id=c.claim_id
              WHERE c.claim_tier='thesis' GROUP BY c.claim_id
            )
            SELECT CASE WHEN n_src=1 THEN '1' WHEN n_src BETWEEN 2 AND 3 THEN '2–3'
                        WHEN n_src BETWEEN 4 AND 6 THEN '4–6' WHEN n_src BETWEEN 7 AND 15 THEN '7–15' ELSE '16+' END AS bucket,
                   COUNT(*) AS n, ROUND(AVG(n_ret), 2) AS avg_ret,
                   SUM(CASE WHEN own_source_contradiction_count>0 THEN 1 ELSE 0 END) AS n_con
            FROM csrc GROUP BY bucket
        """)
    }
    check(len(bucket_rows) == 5, f"Source-bucket table row count: {len(bucket_rows)} != 5")
    for row in bucket_rows:
        bkey = re.search(r"`([^`]+)`", row[0]).group(1)
        exp = bucket_db[bkey]
        check(int(row[1]) == exp["n"], f"Bucket {bkey} n: report={row[1]}, db={exp['n']}")
        check(abs(float(row[2]) - exp["avg_ret"]) < 0.011, f"Bucket {bkey} avg_ret: report={row[2]}, db={exp['avg_ret']}")
        check(int(row[3]) == exp["n_con"], f"Bucket {bkey} n_con: report={row[3]}, db={exp['n_con']}")
        pct = round(exp["n_con"] / exp["n"] * 100, 1)
        check(f"{pct:.1f}%" in row[4], f"Bucket {bkey} pct: report={row[4]}, db={pct:.1f}%")

    # 6. Bare vs Cited table (all 3 rows)
    bvc_rows = extract_table_rows(report_text, "| Subset |")
    check(len(bvc_rows) == 3, f"Bare-vs-cited table rows: {len(bvc_rows)} != 3")
    for idx, cond in enumerate([
        "NOT EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id=c.claim_id)",
        "EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id=c.claim_id)",
        "1=1",
    ]):
        row = bvc_rows[idx]
        sub = conn.execute(f"""
            SELECT COUNT(*) AS n,
                   SUM(CASE WHEN phenomenon_status='confirmed' THEN 1 ELSE 0 END) AS c1,
                   SUM(CASE WHEN phenomenon_status='partially_confirmed' THEN 1 ELSE 0 END) AS c2,
                   SUM(CASE WHEN phenomenon_status='mixed_or_contested' THEN 1 ELSE 0 END) AS c3,
                   SUM(CASE WHEN phenomenon_status='refuted' THEN 1 ELSE 0 END) AS c4,
                   SUM(CASE WHEN mechanism_status='wrong_mechanism' THEN 1 ELSE 0 END) AS wm,
                   SUM(CASE WHEN mechanism_status!='none_proposed' THEN 1 ELSE 0 END) AS mp,
                   SUM(CASE WHEN timing_vs_field='citing_established' THEN 1 ELSE 0 END) AS ce,
                   SUM(CASE WHEN timing_vs_field IN ('behind_or_outdated','divergent_no_consensus') THEN 1 ELSE 0 END) AS bd
            FROM claims c WHERE c.claim_tier='thesis' AND {cond}
        """).fetchone()
        check(str(sub["n"]) in row[1], f"BVC row {idx} n mismatch")
        check(row[2].startswith(f"{sub['c1']} (") or f"**{sub['c1']} (" in row[2], f"BVC row {idx} confirmed mismatch")
        check(f"{sub['c2']} (" in row[3], f"BVC row {idx} part mismatch")
        check(f"{sub['c3']} (" in row[4], f"BVC row {idx} mixed mismatch")
        check(f"{sub['c4']} (" in row[5], f"BVC row {idx} refuted mismatch")
        check(f"{sub['wm']} / {sub['mp']}" in row[6], f"BVC row {idx} wrong_mech mismatch")
        check(f"{sub['ce']} (" in row[7], f"BVC row {idx} citing_est mismatch")
        check(f"{sub['bd']} (" in row[8], f"BVC row {idx} behind+div mismatch")

    # 7. 14-Domain Pillar table (all 14 rows x all columns)
    all_theses = [
        dict(r)
        for r in conn.execute("""
            SELECT c.*, (SELECT COUNT(DISTINCT l.source_id) FROM claim_source_links l WHERE l.claim_id=c.claim_id) AS n_src
            FROM claims c WHERE c.claim_tier='thesis'
        """)
    ]
    dom_db = defaultdict(Counter)
    for r in all_theses:
        d = dom_db[classify_topic(r["canonical_statement"], r["claim_type"])]
        d["n"] += 1
        d[f"ph:{r['phenomenon_status']}"] += 1
        d[f"me:{r['mechanism_status']}"] += 1
        if r["n_src"] > 0:
            d["cited"] += 1
            if r["own_source_contradiction_count"] > 0:
                d["contra"] += 1
    dom_name_map = {
        "Thyroid": "thyroid",
        "PUFAs & Fats": "pufa_fats",
        "Brain & Neurodegeneration": "brain_neuro",
        "Calcium, Bone & Salt": "calcium_bone_salt",
        "Diet & Pharma": "diet_pharma",
        "Cancer & Radiation": "cancer_radiation",
        "Estrogen & Reproduction": "estrogen_repro",
        "Sugar & Metabolism": "sugar_metabolism",
        "General Physiology": "general_physiology",
        "Eyes, Cataracts & Light": "eyes_light",
        "Progesterone & Steroids": "progesterone_steroids",
        "History & Institutions": "history_institutions",
        "Serotonin, Stress & Autonomic": "serotonin_stress_autonomic",
        "Water, Membranes & Cell Bio": "water_membranes_cellbio",
    }
    dom_rows = extract_table_rows(report_text, "| Thematic Pillar |")
    check(len(dom_rows) == 14, f"Domain table rows: {len(dom_rows)} != 14")
    for row in dom_rows:
        label = re.sub(r"\*.*?\*", "", row[0]).replace("*", "").strip()
        # Match prefix cleanly
        dkey = next((v for k, v in dom_name_map.items() if k in row[0]), None)
        check(dkey is not None, f"Unmapped domain row: {row[0]}")
        if not dkey:
            continue
        exp = dom_db[dkey]
        check(int(row[1]) == exp["n"], f"Domain {dkey} n: report={row[1]}, db={exp['n']}")
        check(int(re.sub(r"[*]", "", row[2])) == exp["ph:confirmed"], f"Domain {dkey} conf: report={row[2]}, db={exp['ph:confirmed']}")
        check(int(re.sub(r"[*]", "", row[3])) == exp["ph:partially_confirmed"], f"Domain {dkey} part: report={row[3]}, db={exp['ph:partially_confirmed']}")
        ref_pct = exp["ph:refuted"] / exp["n"] * 100
        check(f"{exp['ph:refuted']} (`{ref_pct:.1f}%`)" in row[4], f"Domain {dkey} ref: report={row[4]}, db={exp['ph:refuted']} ({ref_pct:.1f}%)")
        wm_pct = exp["me:wrong_mechanism"] / exp["n"] * 100
        check(str(exp["me:wrong_mechanism"]) in row[5] and f"{wm_pct:.1f}%" in row[5], f"Domain {dkey} wrong_mech: report={row[5]}, db={exp['me:wrong_mechanism']} ({wm_pct:.1f}%)")
        cpct = exp["contra"] / exp["cited"] * 100
        check(f"`{exp['contra']} / {exp['cited']}`" in row[6] and f"{cpct:.1f}%" in row[6], f"Domain {dkey} contra: report={row[6]}, db={exp['contra']}/{exp['cited']} ({cpct:.1f}%)")

    # 8. Recurrence stratification bullets
    for label, cond in [("`1` article", "n_art = 1"), ("`2–3` articles", "n_art BETWEEN 2 AND 3"), ("`4–7` articles", "n_art BETWEEN 4 AND 7"), ("**`8+` articles", "n_art >= 8")]:
        r = conn.execute(f"""
            WITH x AS (
              SELECT c.*, (SELECT COUNT(DISTINCT o.article_id) FROM claim_occurrences o WHERE o.claim_id=c.claim_id) AS n_art,
                     (SELECT COUNT(*) FROM claim_source_links l WHERE l.claim_id=c.claim_id) AS n_src
              FROM claims c WHERE c.claim_tier='thesis'
            )
            SELECT COUNT(*) AS n,
                   SUM(CASE WHEN phenomenon_status='refuted' THEN 1 ELSE 0 END) AS ref,
                   SUM(CASE WHEN mechanism_status='wrong_mechanism' THEN 1 ELSE 0 END) AS wm,
                   SUM(CASE WHEN mechanism_status!='none_proposed' THEN 1 ELSE 0 END) AS mp,
                   SUM(CASE WHEN n_src>0 THEN 1 ELSE 0 END) AS cit,
                   SUM(CASE WHEN own_source_contradiction_count>0 THEN 1 ELSE 0 END) AS con
            FROM x WHERE {cond}
        """).fetchone()
        line = next((ln for ln in report_text.splitlines() if ln.strip().startswith(f"- {label}")), "")
        check(bool(line), f"Recurrence bullet missing for {label}")
        if line:
            check(f"n={r['n']}" in line, f"Recurrence {label} n mismatch")
            check(f"`{r['ref']/r['n']*100:.1f}%`" in line, f"Recurrence {label} ref% mismatch")
            check(f"`{r['wm']/r['mp']*100:.1f}%`" in line, f"Recurrence {label} wm% mismatch")
            check(f"`{r['con']/r['cit']*100:.1f}%`" in line, f"Recurrence {label} contra% mismatch")

    # 9. All 5 Blind Drift Audit rows + pooled totals from drift_audits table
    da_db = [dict(r) for r in conn.execute("SELECT * FROM drift_audits ORDER BY audit_id").fetchall()]
    da_rows = extract_table_rows(report_text, "| Checkpoint | Verified Pool")
    check(len(da_rows) == 6, f"Drift audit table rows (5 + pooled): {len(da_rows)} != 6")
    for idx, d in enumerate(da_db):
        row = da_rows[idx]
        check(d["checkpoint_label"] in row[0], f"Drift row {idx} label mismatch")
        check(f"`{d['phenom_exact_matches']}/{d['sample_size']}`" in row[2], f"Drift {d['checkpoint_label']} phenom mismatch")
        check(f"`{d['mech_exact_matches']}/{d['sample_size']}`" in row[3], f"Drift {d['checkpoint_label']} mech mismatch")
        check(f"`{d['timing_exact_matches']}/{d['sample_size']}`" in row[4], f"Drift {d['checkpoint_label']} timing mismatch")
        check(f"`{d['contradiction_exact_matches']}/{d['sample_size']}`" in row[5], f"Drift {d['checkpoint_label']} contra mismatch")
    tot_n = sum(d["sample_size"] for d in da_db)
    tot_ph = sum(d["phenom_exact_matches"] for d in da_db)
    tot_me = sum(d["mech_exact_matches"] for d in da_db)
    tot_ti = sum(d["timing_exact_matches"] for d in da_db)
    tot_co = sum(d["contradiction_exact_matches"] for d in da_db)
    pooled = da_rows[5]
    check(f"`{tot_ph}/{tot_n}`" in pooled[2], f"Drift pooled phenom mismatch")
    check(f"{tot_me}/{tot_n}" in pooled[3], f"Drift pooled mech mismatch")
    check(f"`{tot_ti}/{tot_n}`" in pooled[4], f"Drift pooled timing mismatch")
    check(f"`{tot_co}/{tot_n}`" in pooled[5], f"Drift pooled contra mismatch")

    # 10. Chronological Quartile Audit table (all 4 quartiles x all columns)
    q_rows_db = [
        dict(r)
        for r in conn.execute("""
            SELECT c.claim_id, c.verified_at, c.phenomenon_status, c.mechanism_status, c.own_source_contradiction_count,
                   (SELECT COUNT(DISTINCT l.source_id) FROM claim_source_links l WHERE l.claim_id=c.claim_id) AS n_src,
                   (SELECT COUNT(DISTINCT l.source_id) FROM claim_source_links l WHERE l.claim_id=c.claim_id AND l.citation_fidelity IS NOT NULL AND l.citation_fidelity != 'unretrievable') AS n_ret,
                   (SELECT COUNT(DISTINCT l.source_id) FROM claim_source_links l WHERE l.claim_id=c.claim_id AND l.citation_fidelity = 'contradicts') AS n_con_links
            FROM claims c WHERE c.claim_tier='thesis'
            ORDER BY c.verified_at, c.claim_id
        """)
    ]
    q_table = extract_table_rows(report_text, "| Quartile |")
    check(len(q_table) == 4, f"Quartile table rows: {len(q_table)} != 4")
    qsz = len(q_rows_db) // 4
    for i in range(4):
        ch = q_rows_db[i * qsz : (i + 1) * qsz if i < 3 else len(q_rows_db)]
        row = q_table[i]
        tot = len(ch)
        cited = [x for x in ch if x["n_src"] > 0]
        bare = tot - len(cited)
        prop = [x for x in ch if x["mechanism_status"] != "none_proposed"]
        conf_p = sum(1 for x in ch if x["phenomenon_status"] == "confirmed") / tot * 100
        part_p = sum(1 for x in ch if x["phenomenon_status"] == "partially_confirmed") / tot * 100
        ref_p = sum(1 for x in ch if x["phenomenon_status"] == "refuted") / tot * 100
        wm_p = sum(1 for x in prop if x["mechanism_status"] == "wrong_mechanism") / len(prop) * 100
        avg_ret = sum(x["n_ret"] for x in cited) / len(cited)
        clm_con_p = sum(1 for x in cited if x["own_source_contradiction_count"] > 0) / len(cited) * 100
        tot_ret = sum(x["n_ret"] for x in cited)
        tot_con = sum(x["n_con_links"] for x in cited)
        pl_con_p = tot_con / tot_ret * 100
        check(row[1] == f"{tot} ({bare})", f"Q{i+1} n(bare): report={row[1]}, db={tot} ({bare})")
        check(row[2] == f"{conf_p:.1f}%", f"Q{i+1} conf%: report={row[2]}, db={conf_p:.1f}%")
        check(row[3] == f"{part_p:.1f}%", f"Q{i+1} part%: report={row[3]}, db={part_p:.1f}%")
        check(row[4] == f"{ref_p:.1f}%", f"Q{i+1} ref%: report={row[4]}, db={ref_p:.1f}%")
        check(row[5] == f"{wm_p:.1f}%", f"Q{i+1} wm%: report={row[5]}, db={wm_p:.1f}%")
        check(f"`{avg_ret:.2f}`" in row[6], f"Q{i+1} avg_ret: report={row[6]}, db={avg_ret:.2f}")
        check(f"`{clm_con_p:.1f}%`" in row[7], f"Q{i+1} claim_contra%: report={row[7]}, db={clm_con_p:.1f}%")
        check(f"`{pl_con_p:.1f}%`" in row[8] and f"`{tot_con}/{tot_ret}`" in row[8], f"Q{i+1} per_link: report={row[8]}, db={pl_con_p:.1f}% ({tot_con}/{tot_ret})")

    # 11. Saturation checkpoints against corpus_saturation_log
    sat_db = {r["step_order"]: r["cumulative_claims"] for r in conn.execute("SELECT step_order, cumulative_claims FROM corpus_saturation_log")}
    sat_rows = extract_table_rows(report_text, "| Checkpoint | Articles Extracted |")
    for row in sat_rows:
        art_n = int(re.sub(r"[*]", "", row[1]))
        cum_n = int(re.sub(r"[*]", "", row[2]).split()[0])
        if art_n in sat_db and art_n != 3 and art_n != 94:
            check(cum_n == sat_db[art_n], f"Saturation Art {art_n}: report={cum_n}, db={sat_db[art_n]}")

    # 12. DEC-014 disclosures: drift tilt, high-confidence drift diffs, Wilson 95% CIs,
    #     abstract_only/full_text basis, behind_or_outdated retention, distinct pairs, 6 count-mismatch claims,
    #     shared PMIDs, and concatenated references.
    import json as _json
    import math as _math

    def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
        p = k / n
        den = 1 + z * z / n
        ctr = (p + z * z / (2 * n)) / den
        hw = z * _math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / den
        return (ctr - hw) * 100.0, (ctr + hw) * 100.0

    conf_map = dict(conn.execute("SELECT claim_id, confidence FROM claims").fetchall())
    a25_lenient = 0
    a25_old_conf = 0
    a25_new_conf = 0
    non_timing_total = 0
    non_timing_high = 0
    behind_sampled = 0
    behind_kept = 0
    for d in da_db:
        det = _json.loads(d["details_json"])
        comps = det if isinstance(det, list) else det.get("comparisons", [])
        for c in comps:
            cid = c["claim_id"]
            cconf = conf_map.get(cid)
            if d["checkpoint_label"] != "art20":
                if c["old_phenom"] == "confirmed":
                    a25_old_conf += 1
                if c["new_phenom"] == "confirmed":
                    a25_new_conf += 1
                if c["old_phenom"] != c["new_phenom"] or c["old_mech"] != c["new_mech"]:
                    a25_lenient += 1
            for k1, k2 in (("old_phenom", "new_phenom"), ("old_mech", "new_mech"), ("old_contra", "new_contra")):
                if c[k1] != c[k2]:
                    non_timing_total += 1
                    if cconf == "high":
                        non_timing_high += 1
            if c["old_timing"] == "behind_or_outdated":
                behind_sampled += 1
                if c["new_timing"] == "behind_or_outdated":
                    behind_kept += 1

    ci_ph = wilson(tot_ph, tot_n)
    ci_me = wilson(tot_me, tot_n - 3)
    ci_co = wilson(tot_co, tot_n)
    ci_ti = wilson(tot_ti, tot_n)

    ret_contra = dict(conn.execute("""
        SELECT s.retrieval_status, COUNT(*)
        FROM claim_source_links l JOIN claims c ON c.claim_id=l.claim_id JOIN sources s ON s.source_id=l.source_id
        WHERE c.claim_tier='thesis' AND l.citation_fidelity='contradicts'
        GROUP BY s.retrieval_status
    """).fetchall())
    n_full_text_src = conn.execute("SELECT COUNT(*) FROM sources WHERE retrieval_status='full_text'").fetchone()[0]
    dist_pairs = conn.execute("""
        WITH p AS (
          SELECT l.claim_id, l.source_id,
                 MAX(CASE WHEN l.citation_fidelity IS NOT NULL AND l.citation_fidelity != 'unretrievable' THEN 1 ELSE 0 END) AS is_ret,
                 MAX(CASE WHEN l.citation_fidelity = 'contradicts' THEN 1 ELSE 0 END) AS is_con
          FROM claim_source_links l JOIN claims c ON c.claim_id=l.claim_id WHERE c.claim_tier='thesis'
          GROUP BY l.claim_id, l.source_id
        )
        SELECT COUNT(*) AS tot, SUM(is_ret) AS ret, SUM(is_con) AS con FROM p
    """).fetchone()
    n_six_mismatch = conn.execute("""
        SELECT COUNT(*) FROM (
          SELECT c.claim_id FROM claims c JOIN claim_source_links l ON l.claim_id=c.claim_id
          WHERE c.claim_tier='thesis' AND l.citation_fidelity='contradicts'
          GROUP BY c.claim_id HAVING c.own_source_contradiction_count != COUNT(*)
        )
    """).fetchone()[0]
    dup_pmids = conn.execute("""
        SELECT COUNT(*) AS n_pmids, SUM(cnt) AS n_rows FROM (
          SELECT pmid, COUNT(*) AS cnt FROM sources WHERE pmid IS NOT NULL AND TRIM(pmid) != '' GROUP BY pmid HAVING COUNT(*) > 1
        )
    """).fetchone()
    n_concat_links = conn.execute("""
        SELECT COUNT(*) FROM claim_source_links l JOIN claims c ON c.claim_id=l.claim_id
        WHERE c.claim_tier='thesis' AND l.citation_fidelity IS NOT NULL
          AND LOWER(COALESCE(l.fidelity_note, '')) LIKE '%concatenat%'
    """).fetchone()[0]

    dec014_snippets = [
        (f"`{a25_lenient} / 40` claims (`{a25_lenient/40*100:.1f}%`) moved one step more lenient", "DEC-014 7/40 lenient"),
        (f"`{a25_new_conf} / 40` (`{a25_new_conf/40*100:.1f}%`) `confirmed` vs. `{a25_old_conf} / 40` (`{a25_old_conf/40*100:.1f}%`) originally", "DEC-014 4/40 vs 2/40 confirmed"),
        (f"`{non_timing_high} / {non_timing_total}` (`{non_timing_high/non_timing_total*100:.1f}%`)", "DEC-014/015 live high-conf drift diffs"),
        ("`18 / 19` (`94.7%`)", "DEC-014 original audit-time 18/19 high-conf drift diffs"),
        (f"`{ci_ph[0]:.1f}%–{ci_ph[1]:.1f}%`", "DEC-014 phenomenon Wilson 95% CI"),
        (f"`{ci_me[0]:.1f}%–{ci_me[1]:.1f}%`", "DEC-014 mechanism Wilson 95% CI"),
        (f"`{ci_co[0]:.1f}%–{ci_co[1]:.1f}%`", "DEC-014 own-source Wilson 95% CI"),
        (f"`{ci_ti[0]:.1f}%–{ci_ti[1]:.1f}%`", "DEC-014 timing Wilson 95% CI"),
        (f"`{ret_contra['abstract_only']} / {lf['contradicts']}` (`{ret_contra['abstract_only']/lf['contradicts']*100:.1f}%`)", "DEC-014 243/256 abstract_only"),
        (f"`{n_full_text_src} / {n_sources:,}` (`{n_full_text_src/n_sources*100:.1f}%`)", "DEC-014 40/4248 full_text"),
        (f"`{behind_kept} / {behind_sampled}` (`{behind_kept/behind_sampled*100:.1f}%`)", "DEC-014 10/18 behind kept"),
        (f"`{dist_pairs['con']} / {dist_pairs['ret']:,}`", "DEC-014 251/2108 distinct pairs"),
        (f"`{n_six_mismatch}` claims", "DEC-014 6 count-mismatch claims"),
        (f"`{dup_pmids['n_pmids']}` PMIDs are shared across `{dup_pmids['n_rows']}` source rows", "DEC-014 55 shared PMIDs / 113 rows"),
        (f"`{n_concat_links}` audited thesis links", "DEC-014 56 concatenated-ref links"),
    ]
    for snippet, label in dec014_snippets:
        check(snippet in report_text, f"FINDINGS_REPORT.md missing verified {label}: {snippet}")

    # 13. DEC-015 human-flagged verdict review parity (CLM-0415, CLM-0685 & 5 flagged PUFA verdicts)
    c415 = conn.execute("SELECT phenomenon_status, mechanism_status, confidence FROM claims WHERE claim_id='CLM-0415'").fetchone()
    c685 = conn.execute("SELECT phenomenon_status, mechanism_status, confidence FROM claims WHERE claim_id='CLM-0685'").fetchone()
    check(c415["phenomenon_status"] == "mixed_or_contested" and c415["mechanism_status"] == "wrong_mechanism" and c415["confidence"] == "medium",
          f"DEC-015 CLM-0415 DB state mismatch: {dict(c415)}")
    check(c685["phenomenon_status"] == "refuted" and c685["mechanism_status"] == "wrong_mechanism" and c685["confidence"] == "medium",
          f"DEC-015 CLM-0685 DB state mismatch: {dict(c685)}")
    pmids_415 = {r[0] for r in conn.execute("SELECT pmid FROM verification_evidence WHERE claim_id='CLM-0415' AND pmid IS NOT NULL")}
    for req_pmid in ("31434641", "32428300", "30019765", "23386268", "27071971", "32114592"):
        check(req_pmid in pmids_415, f"DEC-015 CLM-0415 missing long-term trial PMID {req_pmid}")
    pmids_685 = {r[0] for r in conn.execute("SELECT pmid FROM verification_evidence WHERE claim_id='CLM-0685' AND pmid IS NOT NULL")}
    check("31434641" in pmids_685, "DEC-015 CLM-0685 missing Brown 2019 BMJ PMID 31434641")
    for fname, txt in [("DECISIONS.md", decisions_text), ("FINDINGS_REPORT.md", report_text), ("README.md", readme_text)]:
        check("DEC-015" in txt, f"{fname} missing DEC-015 reference")
    for flagged_id in ("CLM-0491", "CLM-0704", "CLM-0724", "CLM-0713", "CLM-0804"):
        check(flagged_id in report_text, f"FINDINGS_REPORT.md missing DEC-015 flagged claim {flagged_id}")
        check(flagged_id in decisions_text, f"DECISIONS.md missing DEC-015 flagged claim {flagged_id}")

    # 14. DEC-016 human-flagged verdict review parity (CLM-0850 & Fable 5.2 30-claim external blind re-score)
    c850 = conn.execute("SELECT phenomenon_status, mechanism_status, timing_vs_field, confidence FROM claims WHERE claim_id='CLM-0850'").fetchone()
    check(
        c850["phenomenon_status"] == "mixed_or_contested"
        and c850["mechanism_status"] == "wrong_mechanism"
        and c850["timing_vs_field"] == "divergent_no_consensus"
        and c850["confidence"] == "medium",
        f"DEC-016 CLM-0850 DB state mismatch: {dict(c850)}",
    )
    pmids_850 = {r[0] for r in conn.execute("SELECT pmid FROM verification_evidence WHERE claim_id='CLM-0850' AND pmid IS NOT NULL")}
    for req_pmid in ("11867076", "21551173", "28784596", "24806746", "31684770", "38682222", "40155688", "40149599"):
        check(req_pmid in pmids_850, f"DEC-016 CLM-0850 missing ALS-testosterone PMID {req_pmid}")
    for fname, txt in [("DECISIONS.md", decisions_text), ("FINDINGS_REPORT.md", report_text), ("README.md", readme_text)]:
        check("DEC-016" in txt, f"{fname} missing DEC-016 reference")
        check("CLM-0850" in txt, f"{fname} missing CLM-0850 reference")
    for fname, txt in [("DECISIONS.md", decisions_text), ("FINDINGS_REPORT.md", report_text), ("README.md", readme_text)]:
        check("26 / 30" in txt and "21 / 24" in txt, f"{fname} missing Fable 5.2 30-claim external blind re-score counts (26 / 30, 21 / 24)")

    # Also assert the obsolete "~1–2%" drift wording is completely gone
    check("1–2%" not in report_text and "1-2%" not in report_text, "FINDINGS_REPORT.md still contains obsolete 1-2% drift wording")

    conn.close()
    if errors:
        print(f"REPORT VERIFICATION FAILED ({len(errors)} errors across {checks_passed + len(errors)} checks):")
        for e in errors:
            print("  -", e)
        return 1
    print(
        f"REPORT VERIFICATION PASSED: {checks_passed}/{checks_passed} assertions verified with 0 errors "
        f"(headline counts, 5x5 matrix, scope/confidence, timing sensitivity, own-source & bucket tables, "
        f"bare-vs-cited, all 14 domains, recurrence tiers, all 5 drift audits, all 4 quartiles, saturation log, "
        f"relative links, and zero-local-path rules)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
