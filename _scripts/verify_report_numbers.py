from __future__ import annotations

import pathlib
import re
import sqlite3
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB = ROOT / "_data" / "audit.sqlite"


def parse_bounds(s: str | None) -> tuple[int | None, int | None]:
    if not s:
        return (None, None)
    yrs = [int(x) for x in re.findall(r"(19\d\d|20\d\d)", s)]
    return (min(yrs), max(yrs)) if yrs else (None, None)


def main() -> int:
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    errors: list[str] = []

    report_text = (ROOT / "FINDINGS_REPORT.md").read_text(encoding="utf-8")
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    decisions_text = (ROOT / "DECISIONS.md").read_text(encoding="utf-8")

    # 1. Zero local absolute paths or file:// links in public repo markdown
    for fname, txt in [("FINDINGS_REPORT.md", report_text), ("README.md", readme_text), ("DECISIONS.md", decisions_text)]:
        if "file://" in txt:
            errors.append(f"{fname}: contains forbidden local 'file://' URI")
        if "/Users/" in txt:
            errors.append(f"{fname}: leaks local '/Users/' path")

    # 2. Every relative markdown link in FINDINGS_REPORT.md and README.md resolves to an existing repo file
    for fname, txt in [("FINDINGS_REPORT.md", report_text), ("README.md", readme_text)]:
        links = re.findall(r"\]\(([^)]+)\)", txt)
        for target in links:
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = urllib.parse.unquote(target.split("#")[0])
            fp = ROOT / rel
            if not fp.exists():
                errors.append(f"{fname}: broken relative link -> {target}")

    # 3. Verify all core DB counts appear accurately in FINDINGS_REPORT.md
    ph = dict(conn.execute("SELECT phenomenon_status, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY phenomenon_status").fetchall())
    me = dict(conn.execute("SELECT mechanism_status, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY mechanism_status").fetchall())
    ti = dict(conn.execute("SELECT timing_vs_field, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY timing_vs_field").fetchall())
    sc = dict(conn.execute("SELECT evidence_scope, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY evidence_scope").fetchall())
    cf = dict(conn.execute("SELECT confidence, COUNT(*) FROM claims WHERE claim_tier='thesis' GROUP BY confidence").fetchall())

    n_theses = sum(ph.values())
    n_pmids = conn.execute("SELECT COUNT(DISTINCT pmid) FROM verification_evidence WHERE pmid IS NOT NULL AND TRIM(pmid) != ''").fetchone()[0]
    n_dois = conn.execute("SELECT COUNT(DISTINCT doi) FROM verification_evidence WHERE doi IS NOT NULL AND TRIM(doi) != ''").fetchone()[0]
    n_reg = conn.execute("SELECT COUNT(*) FROM verification_evidence WHERE source_tier='regulator_document'").fetchone()[0]
    n_ev = conn.execute("SELECT COUNT(*) FROM verification_evidence").fetchone()[0]
    n_logs = conn.execute("SELECT COUNT(*) FROM search_logs").fetchone()[0]
    n_pending_src = conn.execute("SELECT COUNT(*) FROM sources WHERE retrieval_status='pending'").fetchone()[0]
    n_unk_src = conn.execute("SELECT COUNT(*) FROM sources WHERE first_author IS NULL OR TRIM(first_author)='' OR LOWER(TRIM(first_author))='unknown'").fetchone()[0]

    behind = conn.execute("SELECT first_asserted_date, field_consensus_year FROM claims WHERE claim_tier='thesis' AND timing_vs_field='behind_or_outdated'").fetchall()
    strict_behind = sum(1 for r in behind if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and r["field_consensus_year"] < parse_bounds(r["first_asserted_date"])[0])
    ge_earliest_behind = sum(1 for r in behind if r["field_consensus_year"] is not None and parse_bounds(r["first_asserted_date"])[0] is not None and r["field_consensus_year"] >= parse_bounds(r["first_asserted_date"])[0])

    required_snippets = [
        (f"`{n_theses} / {n_theses}`", "verified theses"),
        (f"`{n_ev:,}` verification evidence", "evidence rows"),
        (f"`{n_pmids:,}` unique live-verified PMIDs", "unique PMIDs"),
        (f"`{n_dois:,}` unique live-verified DOIs", "unique DOIs"),
        (f"`{n_reg}` regulator documents", "regulator docs"),
        (f"`{n_logs:,}` logged searches", "search logs"),
        (f"`{sc['human_rct_or_regulator']} / {n_theses}` (`{sc['human_rct_or_regulator']/n_theses*100:.1f}%`)** of verdicts rest on `human_rct_or_regulator`", "human_rct_or_regulator scope"),
        (f"**`{sc['human_observational']}` (`{sc['human_observational']/n_theses*100:.1f}%`)** on `human_observational`", "human_observational scope"),
        (f"**`{sc['animal_in_vivo']}` (`{sc['animal_in_vivo']/n_theses*100:.1f}%`)** on `animal_in_vivo`", "animal_in_vivo scope"),
        (f"**`{sc['in_vitro_only']}` (`{sc['in_vitro_only']/n_theses*100:.1f}%`)** on `in_vitro_only`", "in_vitro_only scope"),
        (f"**`{cf['high']} / {n_theses}` (`{cf['high']/n_theses*100:.1f}%`)** are rated `high` confidence", "high confidence"),
        (f"**`{cf['medium']}` (`{cf['medium']/n_theses*100:.1f}%`)** `medium`", "medium confidence"),
        (f"**`{cf.get('low', 0)}` (`0.0%`)** `low`", "low confidence"),
        (f"`{strict_behind} / {ti['behind_or_outdated']}`", "strict behind count"),
        (f"`{ge_earliest_behind} / {ti['behind_or_outdated']}`", "consensus >= earliest count"),
        (f"`{n_pending_src:,}` `pending`", "pending sources count"),
        (f"`{n_unk_src} / 4,248`", "unknown sources count"),
    ]
    for snippet, label in required_snippets:
        if snippet not in report_text:
            errors.append(f"FINDINGS_REPORT.md missing verified {label} snippet: {snippet}")

    # 4. Verify phenomenon x mechanism matrix cells against DB
    matrix_db = {
        (r["phenomenon_status"], r["mechanism_status"]): r["n"]
        for r in conn.execute("SELECT phenomenon_status, mechanism_status, COUNT(*) AS n FROM claims WHERE claim_tier='thesis' GROUP BY phenomenon_status, mechanism_status")
    }
    cols = ["confirmed", "partially_right", "wrong_mechanism", "plausible_untested", "none_proposed"]
    for ph_k in ["confirmed", "partially_confirmed", "mixed_or_contested", "refuted", "unverifiable"]:
        m = re.search(rf"\|\s*\*\*`{ph_k}`\*\*\s*\|([^\n]+)\|", report_text)
        if not m:
            errors.append(f"Matrix row missing for {ph_k}")
            continue
        cells = [re.sub(r"[*\s]", "", c) for c in m.group(1).split("|")]
        for idx, me_k in enumerate(cols):
            expected = matrix_db.get((ph_k, me_k), 0)
            got = int(cells[idx])
            if got != expected:
                errors.append(f"Matrix mismatch ({ph_k}, {me_k}): report={got}, db={expected}")

    conn.close()
    if errors:
        print(f"REPORT VERIFICATION FAILED ({len(errors)} errors):")
        for e in errors:
            print("  -", e)
        return 1
    print("REPORT VERIFICATION PASSED: 0 errors (all DB counts, matrix cells, relative links, and zero-local-path checks verified).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
