from __future__ import annotations

import argparse
import json
import pathlib
import random
from datetime import datetime, timezone
from typing import Any

from init_db import ROOT, get_conn

PHENOM_ORDER = {"refuted": 0, "mixed_or_contested": 1, "partially_confirmed": 2, "confirmed": 3}
MECH_ORDER = {"wrong_mechanism": 0, "plausible_untested": 1, "partially_right": 2, "confirmed": 3}


def ensure_drift_table(conn) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS drift_audits (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            checkpoint_label TEXT NOT NULL,
            articles_extracted INTEGER NOT NULL,
            sample_size INTEGER NOT NULL,
            phenom_exact_matches INTEGER NOT NULL,
            mech_exact_matches INTEGER NOT NULL,
            timing_exact_matches INTEGER NOT NULL,
            contradiction_exact_matches INTEGER NOT NULL,
            phenom_direction TEXT NOT NULL,
            mech_direction TEXT NOT NULL,
            needs_rescoring INTEGER NOT NULL DEFAULT 0,
            details_json TEXT NOT NULL,
            audited_at TEXT NOT NULL
        )
        """
    )


def build_blind_pack(checkpoint: str, sample_size: int = 10, seed: int = 42) -> pathlib.Path:
    """Export a strictly BLIND pack of verified theses (NO old verdicts, NO old rationales, NO old evidence!)."""
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT claim_id, canonical_statement, claim_type, biological_context,
                   proposed_mechanism, citation_rollup, first_asserted_date, date_precision, date_provenance
            FROM claims
            WHERE claim_tier = 'thesis' AND verification_status = 'verified'
            ORDER BY claim_id
            """
        ).fetchall()
        if not rows:
            raise RuntimeError("No verified theses available for blind drift audit.")
        rng = random.Random(seed)
        sampled = rng.sample(rows, min(sample_size, len(rows)))

        pack_claims = []
        for c in sampled:
            cid = c["claim_id"]
            occs = [
                dict(r)
                for r in conn.execute(
                    """
                    SELECT article_id, paragraph_index, occurrence_role, verbatim_quote,
                           local_proposed_mechanism, attribution_status, attribution_note
                    FROM claim_occurrences WHERE claim_id = ?
                    """,
                    (cid,),
                ).fetchall()
            ]
            # Include ONLY bibliographic metadata of Peat's cited sources — strip old citation_fidelity & contradiction_axis!
            peat_srcs = [
                dict(r)
                for r in conn.execute(
                    """
                    SELECT csl.source_id, csl.article_id, csl.attribution_type,
                           s.canonical_citation, s.pmid, s.doi, s.canonical_url, s.retrieval_status, s.source_findings_summary
                    FROM claim_source_links csl JOIN sources s ON s.source_id = csl.source_id
                    WHERE csl.claim_id = ?
                    """,
                    (cid,),
                ).fetchall()
            ]
            pack_claims.append(
                {
                    "claim_id": cid,
                    "canonical_statement": c["canonical_statement"],
                    "claim_type": c["claim_type"],
                    "biological_context": c["biological_context"],
                    "proposed_mechanism": c["proposed_mechanism"],
                    "citation_rollup": c["citation_rollup"],
                    "first_asserted_date": c["first_asserted_date"],
                    "date_precision": c["date_precision"],
                    "date_provenance": c["date_provenance"],
                    "occurrences": occs,
                    "peat_cited_sources": peat_srcs,
                }
            )

        out_dir = ROOT / "_data" / "staging" / "drift_audits"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"blind_input_{checkpoint}.json"
        out_path.write_text(
            json.dumps(
                {
                    "checkpoint": checkpoint,
                    "blind_mode": True,
                    "instructions": "Score these theses from scratch using fresh live searches without inspecting existing database verdicts or Claims/*.md notes.",
                    "sample_size": len(pack_claims),
                    "claims": pack_claims,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        print(f"Created blind drift pack ({len(pack_claims)} claims): {out_path}")
        return out_path
    finally:
        conn.close()


def compare_blind_results(checkpoint: str, rescore_path: pathlib.Path, append_decisions: bool = True) -> dict[str, Any]:
    res = json.loads(rescore_path.read_text(encoding="utf-8"))
    verdicts = res if isinstance(res, list) else res.get("verdicts", [])

    conn = get_conn()
    try:
        ensure_drift_table(conn)
        n_arts = conn.execute("SELECT COUNT(*) FROM corpus_saturation_log").fetchone()[0]
        comparisons = []
        p_match = m_match = t_match = c_match = 0
        p_deltas: list[int] = []
        m_deltas: list[int] = []

        for nv in verdicts:
            cid = nv["claim_id"]
            old = conn.execute("SELECT * FROM claims WHERE claim_id = ?", (cid,)).fetchone()
            if not old:
                continue
            op, np_ = old["phenomenon_status"], nv["phenomenon_status"]
            om, nm = old["mechanism_status"], nv["mechanism_status"]
            ot, nt = old["timing_vs_field"], nv["timing_vs_field"]
            oc = old["own_source_contradicts"]
            nc = nv.get("own_source_contradicts", oc)

            if op == np_:
                p_match += 1
            elif op in PHENOM_ORDER and np_ in PHENOM_ORDER:
                # positive delta = new score MORE lenient (higher confirmation); negative = STRICTER
                p_deltas.append(PHENOM_ORDER[np_] - PHENOM_ORDER[op])

            if om == nm:
                m_match += 1
            elif om in MECH_ORDER and nm in MECH_ORDER:
                m_deltas.append(MECH_ORDER[nm] - MECH_ORDER[om])

            if ot == nt:
                t_match += 1
            if oc == nc:
                c_match += 1

            comparisons.append(
                {
                    "claim_id": cid,
                    "old_phenom": op,
                    "new_phenom": np_,
                    "old_mech": om,
                    "new_mech": nm,
                    "old_timing": ot,
                    "new_timing": nt,
                    "old_contra": oc,
                    "new_contra": nc,
                }
            )

        def summarize_dir(deltas: list[int]) -> tuple[str, bool]:
            if not deltas:
                return "no_shift", False
            stricter = sum(1 for d in deltas if d < 0)
            lenient = sum(1 for d in deltas if d > 0)
            if stricter >= 4 and stricter > lenient:
                return f"drifted_stricter ({stricter} stricter vs {lenient} lenient)", True
            if lenient >= 4 and lenient > stricter:
                return f"drifted_lenient ({lenient} lenient vs {stricter} stricter)", True
            if stricter > lenient:
                return f"slight_stricter ({stricter} stricter, {lenient} lenient)", False
            if lenient > stricter:
                return f"slight_lenient ({lenient} lenient, {stricter} stricter)", False
            return f"symmetric_noise ({stricter} stricter, {lenient} lenient)", False

        p_dir, p_flag = summarize_dir(p_deltas)
        m_dir, m_flag = summarize_dir(m_deltas)
        needs_rescore = p_flag or m_flag
        n = len(comparisons)
        now = datetime.now(timezone.utc).isoformat()

        conn.execute(
            """
            INSERT INTO drift_audits (
                checkpoint_label, articles_extracted, sample_size,
                phenom_exact_matches, mech_exact_matches, timing_exact_matches, contradiction_exact_matches,
                phenom_direction, mech_direction, needs_rescoring, details_json, audited_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                checkpoint,
                n_arts,
                n,
                p_match,
                m_match,
                t_match,
                c_match,
                p_dir,
                m_dir,
                1 if needs_rescore else 0,
                json.dumps(comparisons, ensure_ascii=False),
                now,
            ),
        )
        conn.commit()

        report = {
            "checkpoint": checkpoint,
            "sample_size": n,
            "phenom_match": f"{p_match}/{n}",
            "mech_match": f"{m_match}/{n}",
            "timing_match": f"{t_match}/{n}",
            "contra_match": f"{c_match}/{n}",
            "phenom_direction": p_dir,
            "mech_direction": m_dir,
            "needs_rescoring": needs_rescore,
            "comparisons": comparisons,
        }
        print(json.dumps(report, indent=2))

        if append_decisions:
            dec_path = ROOT / "DECISIONS.md"
            lines = [
                "",
                f"## DRIFT AUDIT — `{checkpoint}` (Articles Extracted: {n_arts}, Sample: n={n})",
                f"- **Exact match rates:** Phenomenon `{p_match}/{n}` ({p_dir}) · Mechanism `{m_match}/{n}` ({m_dir}) · Timing `{t_match}/{n}` · Own-Source Contradicts `{c_match}/{n}`",
                f"- **Re-scoring triggered?** `{'YES — directional drift >=4/10; earlier waves flagged for recalibration' if needs_rescore else 'NO — within calibration threshold'}`",
                "",
                "| Claim | Old → New Phenomenon | Old → New Mechanism | Old → New Timing |",
                "|---|---|---|---|",
            ]
            for cp in comparisons:
                p_mark = "✓" if cp["old_phenom"] == cp["new_phenom"] else "**DIFF**"
                m_mark = "✓" if cp["old_mech"] == cp["new_mech"] else "**DIFF**"
                t_mark = "✓" if cp["old_timing"] == cp["new_timing"] else "**DIFF**"
                lines.append(
                    f"| `{cp['claim_id']}` | `{cp['old_phenom']}` → `{cp['new_phenom']}` ({p_mark}) "
                    f"| `{cp['old_mech']}` → `{cp['new_mech']}` ({m_mark}) "
                    f"| `{cp['old_timing']}` → `{cp['new_timing']}` ({t_mark}) |"
                )
            lines.append("")
            with dec_path.open("a", encoding="utf-8") as fh:
                fh.write("\n".join(lines))
            print(f"Appended drift audit results to {dec_path}")
        return report
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Blind 10-claim calibration drift auditor")
    ap.add_argument("--build", help="Checkpoint label to build a blind pack for (e.g. art20)")
    ap.add_argument("--compare", help="Checkpoint label to compare")
    ap.add_argument("--rescore-file", help="Path to blind rescore JSON file")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--sample-size", type=int, default=10)
    args = ap.parse_args()
    if args.build:
        build_blind_pack(args.build, sample_size=args.sample_size, seed=args.seed)
    elif args.compare and args.rescore_file:
        compare_blind_results(args.compare, pathlib.Path(args.rescore_file))
    else:
        raise SystemExit("Provide --build <label> or --compare <label> --rescore-file <path>")
