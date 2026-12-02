from __future__ import annotations

import json
import math
import pathlib
from typing import Any

from init_db import ROOT, get_conn


def generate_disk_audit() -> dict[str, Any]:
    """Read 100% directly from audit.sqlite on disk — never rely on conversation memory."""
    conn = get_conn()
    try:
        n_articles_total = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
        n_articles_extracted = conn.execute("SELECT COUNT(*) FROM corpus_saturation_log").fetchone()[0]
        n_theses = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier = 'thesis'").fetchone()[0]
        n_ver = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier = 'thesis' AND verification_status = 'verified'").fetchone()[0]
        n_bg = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier = 'background_trivia'").fetchone()[0]
        n_dropped = conn.execute("SELECT COUNT(*) FROM dropped_claims").fetchone()[0]

        n_bare_theses = conn.execute(
            """
            SELECT COUNT(*) FROM claims c
            WHERE c.claim_tier = 'thesis'
              AND NOT EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id = c.claim_id)
            """
        ).fetchone()[0]
        n_occ_tot = conn.execute(
            "SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id = co.claim_id WHERE c.claim_tier = 'thesis'"
        ).fetchone()[0]
        n_occ_bare = conn.execute(
            """
            SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id = co.claim_id
            WHERE c.claim_tier = 'thesis' AND co.attribution_status IN ('asserted_bare', 'vague_attribution')
            """
        ).fetchone()[0]

        # Dual verdict matrix across all verified theses
        matrix = [
            dict(r)
            for r in conn.execute(
                """
                SELECT phenomenon_status, mechanism_status, COUNT(*) AS n
                FROM claims
                WHERE claim_tier = 'thesis' AND verification_status = 'verified'
                GROUP BY phenomenon_status, mechanism_status
                ORDER BY n DESC
                """
            ).fetchall()
        ]
        phenom_dist = dict(
            conn.execute(
                "SELECT phenomenon_status, COUNT(*) FROM claims WHERE claim_tier='thesis' AND verification_status='verified' GROUP BY phenomenon_status"
            ).fetchall()
        )
        mech_dist = dict(
            conn.execute(
                "SELECT mechanism_status, COUNT(*) FROM claims WHERE claim_tier='thesis' AND verification_status='verified' GROUP BY mechanism_status"
            ).fetchall()
        )
        timing_dist = dict(
            conn.execute(
                "SELECT timing_vs_field, COUNT(*) FROM claims WHERE claim_tier='thesis' AND verification_status='verified' GROUP BY timing_vs_field"
            ).fetchall()
        )
        contra_dist = dict(
            conn.execute(
                "SELECT own_source_contradicts, COUNT(*) FROM claims WHERE claim_tier='thesis' AND verification_status='verified' GROUP BY own_source_contradicts"
            ).fetchall()
        )
        fidelity_dist = dict(
            conn.execute(
                "SELECT citation_fidelity, COUNT(*) FROM claim_source_links WHERE citation_fidelity IS NOT NULL GROUP BY citation_fidelity"
            ).fetchall()
        )

        # Compare verdicts for BARE vs CITED verified theses (crucial anti-bias check!)
        bare_vs_cited = {}
        for label, cond in [
            ("bare_zero_sources", "NOT EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id = c.claim_id)"),
            ("cited_gte1_source", "EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id = c.claim_id)"),
        ]:
            rows = conn.execute(
                f"""
                SELECT phenomenon_status, COUNT(*) FROM claims c
                WHERE c.claim_tier = 'thesis' AND c.verification_status = 'verified' AND {cond}
                GROUP BY phenomenon_status
                """
            ).fetchall()
            bare_vs_cited[label] = dict(rows)

        # Saturation curve + Heaps' law fit
        sat = [dict(r) for r in conn.execute("SELECT * FROM corpus_saturation_log ORDER BY step_order").fetchall()]
        heaps = None
        if len(sat) >= 3:
            xs = [math.log(r["step_order"]) for r in sat]
            ys = [math.log(max(1, r["cumulative_claims"])) for r in sat]
            mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
            den = sum((x - mx) ** 2 for x in xs)
            beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else 1.0
            c_coef = math.exp(my - beta * mx)
            heaps = {
                "c": round(c_coef, 2),
                "beta": round(beta, 3),
                "proj_94": int(round(c_coef * (94 ** beta))),
            }

        # Drift audits
        drift = []
        try:
            drift = [dict(r) for r in conn.execute("SELECT * FROM drift_audits ORDER BY audit_id").fetchall()]
        except Exception:
            pass

        # Evidence counts
        n_ev = conn.execute("SELECT COUNT(*) FROM verification_evidence").fetchone()[0]
        n_pmids = conn.execute("SELECT COUNT(DISTINCT pmid) FROM verification_evidence WHERE pmid IS NOT NULL").fetchone()[0]
        n_dois = conn.execute("SELECT COUNT(DISTINCT doi) FROM verification_evidence WHERE doi IS NOT NULL").fetchone()[0]
        n_reg = conn.execute("SELECT COUNT(*) FROM verification_evidence WHERE source_tier = 'regulator_document'").fetchone()[0]
        n_logs = conn.execute("SELECT COUNT(*) FROM search_logs").fetchone()[0]

        # Best calls (confirmed + ahead_of_field or concurrent) & Worst calls (refuted or own_source_contradicts)
        best_calls = [
            dict(r)
            for r in conn.execute(
                """
                SELECT claim_id, canonical_statement, phenomenon_status, mechanism_status, timing_vs_field,
                       first_asserted_date, field_first_primary_year, field_consensus_year
                FROM claims
                WHERE claim_tier='thesis' AND verification_status='verified'
                  AND phenomenon_status IN ('confirmed', 'partially_confirmed')
                  AND timing_vs_field IN ('ahead_of_field', 'concurrent')
                ORDER BY CASE timing_vs_field WHEN 'ahead_of_field' THEN 0 ELSE 1 END,
                         CASE phenomenon_status WHEN 'confirmed' THEN 0 ELSE 1 END,
                         CASE mechanism_status WHEN 'confirmed' THEN 0 WHEN 'partially_right' THEN 1 ELSE 2 END
                LIMIT 25
                """
            ).fetchall()
        ]
        worst_calls = [
            dict(r)
            for r in conn.execute(
                """
                SELECT claim_id, canonical_statement, phenomenon_status, mechanism_status,
                       own_source_contradicts, own_source_contradiction_count, timing_vs_field, first_asserted_date
                FROM claims
                WHERE claim_tier='thesis' AND verification_status='verified'
                  AND (phenomenon_status = 'refuted' OR mechanism_status = 'wrong_mechanism' OR own_source_contradiction_count > 0)
                ORDER BY own_source_contradiction_count DESC,
                         CASE phenomenon_status WHEN 'refuted' THEN 0 ELSE 1 END,
                         CASE mechanism_status WHEN 'wrong_mechanism' THEN 0 ELSE 1 END
                LIMIT 30
                """
            ).fetchall()
        ]

        return {
            "corpus": {
                "articles_total": n_articles_total,
                "articles_extracted": n_articles_extracted,
                "canonical_theses": n_theses,
                "verified_theses": n_ver,
                "background_trivia": n_bg,
                "dropped_rhetoric": n_dropped,
                "bare_theses": n_bare_theses,
                "bare_thesis_pct": round(n_bare_theses / max(1, n_theses) * 100, 1),
                "thesis_occurrences": n_occ_tot,
                "bare_occurrences": n_occ_bare,
                "bare_occ_pct": round(n_occ_bare / max(1, n_occ_tot) * 100, 1),
            },
            "evidence": {
                "total_rows": n_ev,
                "unique_pmids": n_pmids,
                "unique_dois": n_dois,
                "regulator_docs": n_reg,
                "search_logs": n_logs,
            },
            "verdicts": {
                "phenomenon": phenom_dist,
                "mechanism": mech_dist,
                "matrix": matrix,
                "timing": timing_dist,
                "own_source_contradicts": contra_dist,
                "citation_fidelity": fidelity_dist,
                "bare_vs_cited_phenomenon": bare_vs_cited,
            },
            "saturation": {"heaps": heaps, "steps": sat},
            "drift_audits": drift,
            "best_calls": best_calls,
            "worst_calls": worst_calls,
        }
    finally:
        conn.close()


if __name__ == "__main__":
    print(json.dumps(generate_disk_audit(), indent=2, ensure_ascii=False))
