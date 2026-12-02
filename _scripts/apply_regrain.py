from __future__ import annotations

import json
import math
import pathlib
from datetime import datetime, timezone
from typing import Any

from build_citation_graph import compute_citation_rollup, compute_claim_date
from export_obsidian import export_all
from init_db import ROOT, get_conn

FIDELITY_RANK = {
    "contradicts": 6,
    "misrepresents": 5,
    "extrapolates": 4,
    "supports": 3,
    "tangential": 2,
    "unretrievable": 1,
    None: 0,
}

AXIS_COMBINE = {
    ("none", "none"): "none",
    ("none", "phenomenon"): "phenomenon",
    ("phenomenon", "none"): "phenomenon",
    ("none", "mechanism"): "mechanism",
    ("mechanism", "none"): "mechanism",
    ("none", "both"): "both",
    ("both", "none"): "both",
    ("phenomenon", "phenomenon"): "phenomenon",
    ("mechanism", "mechanism"): "mechanism",
    ("phenomenon", "mechanism"): "both",
    ("mechanism", "phenomenon"): "both",
    ("both", "phenomenon"): "both",
    ("phenomenon", "both"): "both",
    ("both", "mechanism"): "both",
    ("mechanism", "both"): "both",
    ("both", "both"): "both",
}


def ensure_regrain_columns(conn) -> None:
    cols_c = {r[1] for r in conn.execute("PRAGMA table_info(claims)").fetchall()}
    if "claim_tier" not in cols_c:
        conn.execute(
            """
            ALTER TABLE claims ADD COLUMN claim_tier TEXT NOT NULL DEFAULT 'thesis'
                CHECK(claim_tier IN ('thesis', 'background_trivia'))
            """
        )
    cols_o = {r[1] for r in conn.execute("PRAGMA table_info(claim_occurrences)").fetchall()}
    if "occurrence_role" not in cols_o:
        conn.execute(
            """
            ALTER TABLE claim_occurrences ADD COLUMN occurrence_role TEXT NOT NULL DEFAULT 'thesis_assertion'
                CHECK(occurrence_role IN ('thesis_assertion', 'adduced_evidence', 'background_setup'))
            """
        )
    if "origin_claim_id" not in cols_o:
        conn.execute("ALTER TABLE claim_occurrences ADD COLUMN origin_claim_id TEXT")

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS dropped_claims (
            original_claim_id TEXT PRIMARY KEY,
            canonical_statement TEXT NOT NULL,
            claim_type TEXT,
            articles_json TEXT,
            verbatim_quotes_json TEXT,
            drop_rationale TEXT NOT NULL,
            dropped_at TEXT NOT NULL
        )
        """
    )


def merge_child_into_target(conn, child_id: str, target_id: str, occ_role: str, rationale: str) -> None:
    # 1. Move claim_occurrences
    conn.execute(
        """
        UPDATE claim_occurrences
        SET claim_id = ?,
            occurrence_role = ?,
            origin_claim_id = COALESCE(origin_claim_id, ?),
            merge_rationale = CASE
                WHEN merge_rationale IS NULL OR merge_rationale = '' THEN ?
                ELSE merge_rationale || ' | Re-grained: ' || ?
            END
        WHERE claim_id = ?
        """,
        (target_id, occ_role, child_id, f"Re-grained from {child_id}: {rationale}", rationale, child_id),
    )

    # 2. Move claim_source_links cleanly (resolving (target_id, source_id, article_id) conflicts losslessly)
    child_links = conn.execute("SELECT * FROM claim_source_links WHERE claim_id = ?", (child_id,)).fetchall()
    for lk in child_links:
        existing = conn.execute(
            "SELECT * FROM claim_source_links WHERE claim_id = ? AND source_id = ? AND article_id = ?",
            (target_id, lk["source_id"], lk["article_id"]),
        ).fetchone()
        if existing:
            new_attr = (
                "explicitly_cited"
                if ("explicitly_cited" in (existing["attribution_type"], lk["attribution_type"]))
                else "bibliography_inferred"
            )
            ef, cf = existing["citation_fidelity"], lk["citation_fidelity"]
            new_fid = cf if FIDELITY_RANK.get(cf, 0) > FIDELITY_RANK.get(ef, 0) else ef
            new_ax = AXIS_COMBINE.get(
                (existing["contradiction_axis"] or "none", lk["contradiction_axis"] or "none"), "both"
            )
            notes = [n for n in (existing["fidelity_note"], lk["fidelity_note"]) if n]
            merged_note = notes[0] if len(notes) == 1 else (" | ".join(dict.fromkeys(notes)) if notes else None)
            conn.execute(
                """
                UPDATE claim_source_links
                SET attribution_type = ?, citation_fidelity = ?, contradiction_axis = ?, fidelity_note = ?
                WHERE link_id = ?
                """,
                (new_attr, new_fid, new_ax, merged_note, existing["link_id"]),
            )
            conn.execute("DELETE FROM claim_source_links WHERE link_id = ?", (lk["link_id"],))
        else:
            conn.execute(
                "UPDATE claim_source_links SET claim_id = ? WHERE link_id = ?",
                (target_id, lk["link_id"]),
            )

    # 3. Preserve verification_evidence (dedup by url) and search_logs if child was verified
    existing_urls = {
        r[0] for r in conn.execute("SELECT url FROM verification_evidence WHERE claim_id = ?", (target_id,)).fetchall()
    }
    for ev in conn.execute("SELECT * FROM verification_evidence WHERE claim_id = ?", (child_id,)).fetchall():
        if ev["url"] not in existing_urls:
            conn.execute("UPDATE verification_evidence SET claim_id = ? WHERE evidence_id = ?", (target_id, ev["evidence_id"]))
            existing_urls.add(ev["url"])
        else:
            conn.execute("DELETE FROM verification_evidence WHERE evidence_id = ?", (ev["evidence_id"],))

    conn.execute(
        "UPDATE search_logs SET target_id = ? WHERE target_type = 'claim' AND target_id = ?",
        (target_id, child_id),
    )

    # 4. Remap claim_relations (avoiding self-loops and duplicate PKs)
    rels = conn.execute(
        "SELECT * FROM claim_relations WHERE from_claim_id = ? OR to_claim_id = ?",
        (child_id, child_id),
    ).fetchall()
    for r in rels:
        nf = target_id if r["from_claim_id"] == child_id else r["from_claim_id"]
        nt = target_id if r["to_claim_id"] == child_id else r["to_claim_id"]
        conn.execute(
            "DELETE FROM claim_relations WHERE from_claim_id = ? AND to_claim_id = ? AND relation_type = ?",
            (r["from_claim_id"], r["to_claim_id"], r["relation_type"]),
        )
        if nf != nt:
            conn.execute(
                "INSERT OR IGNORE INTO claim_relations (from_claim_id, to_claim_id, relation_type, note) VALUES (?, ?, ?, ?)",
                (nf, nt, r["relation_type"], r["note"]),
            )

    # 5. Delete merged child row
    conn.execute("DELETE FROM claims WHERE claim_id = ?", (child_id,))


def apply_regrain(plan_path: pathlib.Path) -> None:
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    decisions = plan["decisions"]
    dec_by_id = {d["claim_id"]: d for d in decisions}

    conn = get_conn()
    try:
        conn.execute("PRAGMA foreign_keys = OFF;")
        ensure_regrain_columns(conn)

        db_cids = {r[0] for r in conn.execute("SELECT claim_id FROM claims").fetchall()}
        if set(dec_by_id.keys()) != db_cids:
            missing = db_cids - set(dec_by_id.keys())
            extra = set(dec_by_id.keys()) - db_cids
            raise ValueError(f"Decision set mismatch! missing={len(missing)} {sorted(missing)[:5]}, extra={len(extra)}")

        # Validate targets
        keep_ids = {d["claim_id"] for d in decisions if d["action"] == "KEEP_THESIS"}
        for d in decisions:
            act = d["action"]
            if act in ("MERGE_AS_VARIANT", "COLLAPSE_AS_EVIDENCE"):
                tgt = d.get("target_claim_id")
                if tgt not in keep_ids or tgt == d["claim_id"]:
                    raise ValueError(f"Invalid target {tgt!r} for {d['claim_id']} ({act})")

        now = datetime.now(timezone.utc).isoformat()
        counts = {"KEEP_THESIS": 0, "MERGE_AS_VARIANT": 0, "COLLAPSE_AS_EVIDENCE": 0, "TAG_BACKGROUND": 0, "DROP": 0}
        verified_children_merged: list[tuple[str, str, str]] = []

        # Pass 1: Update KEEP_THESIS & TAG_BACKGROUND
        for d in decisions:
            cid = d["claim_id"]
            act = d["action"]
            counts[act] += 1
            if act == "KEEP_THESIS":
                conn.execute("UPDATE claims SET claim_tier = 'thesis' WHERE claim_id = ?", (cid,))
                if d.get("updated_canonical_statement"):
                    conn.execute(
                        "UPDATE claims SET canonical_statement = ? WHERE claim_id = ?",
                        (d["updated_canonical_statement"], cid),
                    )
                if d.get("updated_proposed_mechanism") is not None:
                    conn.execute(
                        "UPDATE claims SET proposed_mechanism = ? WHERE claim_id = ?",
                        (d["updated_proposed_mechanism"], cid),
                    )
            elif act == "TAG_BACKGROUND":
                conn.execute("UPDATE claims SET claim_tier = 'background_trivia' WHERE claim_id = ?", (cid,))
                conn.execute("UPDATE claim_occurrences SET occurrence_role = 'background_setup' WHERE claim_id = ?", (cid,))

        # Pass 2: Merge variants & collapse evidence children into parent KEEP_THESIS claims
        for d in decisions:
            act = d["action"]
            if act in ("MERGE_AS_VARIANT", "COLLAPSE_AS_EVIDENCE"):
                cid = d["claim_id"]
                tgt = d["target_claim_id"]
                c_ver = conn.execute("SELECT verification_status FROM claims WHERE claim_id = ?", (cid,)).fetchone()[0]
                t_ver = conn.execute("SELECT verification_status FROM claims WHERE claim_id = ?", (tgt,)).fetchone()[0]
                if c_ver == "verified":
                    verified_children_merged.append((cid, tgt, t_ver))
                role = "thesis_assertion" if act == "MERGE_AS_VARIANT" else "adduced_evidence"
                merge_child_into_target(conn, cid, tgt, role, d.get("rationale", ""))

        # Pass 3: Archive & drop DROP items
        for d in decisions:
            if d["action"] == "DROP":
                cid = d["claim_id"]
                crow = conn.execute("SELECT * FROM claims WHERE claim_id = ?", (cid,)).fetchone()
                occs = conn.execute(
                    "SELECT article_id, paragraph_index, verbatim_quote FROM claim_occurrences WHERE claim_id = ?",
                    (cid,),
                ).fetchall()
                arts = sorted({o["article_id"] for o in occs})
                quotes = [dict(o) for o in occs]
                conn.execute(
                    """
                    INSERT OR REPLACE INTO dropped_claims
                        (original_claim_id, canonical_statement, claim_type, articles_json, verbatim_quotes_json, drop_rationale, dropped_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cid,
                        crow["canonical_statement"],
                        crow["claim_type"],
                        json.dumps(arts),
                        json.dumps(quotes, ensure_ascii=False),
                        d.get("rationale", "Dropped during re-graining"),
                        now,
                    ),
                )
                conn.execute("DELETE FROM claim_relations WHERE from_claim_id = ? OR to_claim_id = ?", (cid, cid))
                conn.execute("DELETE FROM claim_source_links WHERE claim_id = ?", (cid,))
                conn.execute("DELETE FROM claim_occurrences WHERE claim_id = ?", (cid,))
                conn.execute("DELETE FROM verification_evidence WHERE claim_id = ?", (cid,))
                conn.execute("DELETE FROM search_logs WHERE target_type = 'claim' AND target_id = ?", (cid,))
                conn.execute("DELETE FROM claims WHERE claim_id = ?", (cid,))

        # Pass 4: Recompute citation_rollup, first_asserted_date, and own_source_contradicts for ALL surviving claims!
        for crow in conn.execute("SELECT claim_id, verification_status, own_source_contradiction_note FROM claims ORDER BY claim_id").fetchall():
            cid = crow["claim_id"]
            is_ver = crow["verification_status"] == "verified"
            occs = conn.execute("SELECT article_id, attribution_status FROM claim_occurrences WHERE claim_id = ?", (cid,)).fetchall()
            art_ids = {o["article_id"] for o in occs}
            rollup = compute_citation_rollup([o["attribution_status"] for o in occs])
            fdate, dprec, dprov = compute_claim_date(art_ids)

            links = conn.execute(
                "SELECT source_id, contradiction_axis, fidelity_note FROM claim_source_links WHERE claim_id = ?",
                (cid,),
            ).fetchall()
            by_src: dict[str, tuple[str, str | None]] = {}
            for lk in links:
                sid, ax, fn = lk["source_id"], lk["contradiction_axis"] or "none", lk["fidelity_note"]
                if sid not in by_src or (by_src[sid][0] == "none" and ax != "none"):
                    by_src[sid] = (ax, fn)
            if not by_src:
                c_stat, c_cnt, c_note = "not_applicable", 0, None
            else:
                real = [(sid, ax, fn) for sid, (ax, fn) in by_src.items() if ax != "none"]
                if not real:
                    c_stat = "no" if is_ver else "unverified"
                    c_cnt = 0
                    c_note = None
                else:
                    axes = {ax for _, ax, _ in real}
                    if "both" in axes or ("phenomenon" in axes and "mechanism" in axes):
                        c_stat = "contradicts_both"
                    elif "phenomenon" in axes:
                        c_stat = "contradicts_phenomenon"
                    else:
                        c_stat = "contradicts_mechanism"
                    c_cnt = len(real)
                    c_note = crow["own_source_contradiction_note"] or " ".join(
                        f"[{sid}] {fn}" for sid, _, fn in real if fn
                    )

            conn.execute(
                """
                UPDATE claims
                SET citation_rollup = ?,
                    first_asserted_date = ?,
                    date_precision = ?,
                    date_provenance = ?,
                    own_source_contradicts = ?,
                    own_source_contradiction_count = ?,
                    own_source_contradiction_note = ?
                WHERE claim_id = ?
                """,
                (rollup, fdate, dprec, dprov, c_stat, c_cnt, c_note, cid),
            )

        # Pass 5: Recompute corpus_saturation_log strictly on claim_tier = 'thesis'!!
        conn.execute("DELETE FROM corpus_saturation_log")
        ordered_arts = [
            "tryptophan-serotonin-aging",
            "serotonin-depression-aggression",
            "serotonin-disease-aging-inflammation",
        ]
        seen: set[str] = set()
        sat_rows = []
        for step, aid in enumerate(ordered_arts, 1):
            occs = conn.execute(
                """
                SELECT COUNT(*) FROM claim_occurrences co
                JOIN claims c ON c.claim_id = co.claim_id
                WHERE co.article_id = ? AND c.claim_tier = 'thesis'
                """,
                (aid,),
            ).fetchone()[0]
            cids = {
                r[0]
                for r in conn.execute(
                    """
                    SELECT DISTINCT co.claim_id FROM claim_occurrences co
                    JOIN claims c ON c.claim_id = co.claim_id
                    WHERE co.article_id = ? AND c.claim_tier = 'thesis'
                    """,
                    (aid,),
                )
            }
            new_c = len(cids - seen)
            dup_c = len(cids & seen)
            seen |= cids
            rate = round(dup_c / max(1, len(cids)), 4)
            conn.execute(
                """
                INSERT INTO corpus_saturation_log
                    (step_order, article_id, raw_occurrences, distinct_claims, new_claims, duplicate_claims, cumulative_claims, article_collapse_rate, recorded_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (step, aid, occs, len(cids), new_c, dup_c, len(seen), rate, now),
            )
            sat_rows.append((step, aid, occs, len(cids), new_c, dup_c, len(seen), rate))

        conn.execute("PRAGMA foreign_keys = ON;")
        conn.commit()

        # Report comprehensive re-graining & saturation stats!
        print("=" * 72)
        print("RE-GRAINING APPLIED SUCCESSFULLY")
        print("=" * 72)
        print("Action breakdown (372 -> re-grained):", counts)
        n_theses = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier='thesis'").fetchone()[0]
        n_bg = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier='background_trivia'").fetchone()[0]
        n_drop = conn.execute("SELECT COUNT(*) FROM dropped_claims").fetchone()[0]
        n_ver_theses = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier='thesis' AND verification_status='verified'").fetchone()[0]
        n_ver_bg = conn.execute("SELECT COUNT(*) FROM claims WHERE claim_tier='background_trivia' AND verification_status='verified'").fetchone()[0]
        n_cross = conn.execute(
            """
            SELECT COUNT(*) FROM (
                SELECT co.claim_id FROM claim_occurrences co
                JOIN claims c ON c.claim_id = co.claim_id
                WHERE c.claim_tier = 'thesis'
                GROUP BY co.claim_id HAVING COUNT(DISTINCT co.article_id) > 1
            )
            """
        ).fetchone()[0]
        n_multi_occ = conn.execute(
            """
            SELECT COUNT(*) FROM (
                SELECT co.claim_id FROM claim_occurrences co
                JOIN claims c ON c.claim_id = co.claim_id
                WHERE c.claim_tier = 'thesis'
                GROUP BY co.claim_id HAVING COUNT(*) > 1
            )
            """
        ).fetchone()[0]
        print(f"Surviving Canonical Theses      : {n_theses} ({n_ver_theses} verified; {n_multi_occ} multi-occurrence; {n_cross} cross-article)")
        print(f"Tagged Background Trivia        : {n_bg} ({n_ver_bg} previously verified)")
        print(f"Archived Dropped Rhetoric       : {n_drop}")
        if verified_children_merged:
            print(f"Verified children absorbed into parent theses: {len(verified_children_merged)}")
            for cid, tgt, tver in verified_children_merged:
                print(f"  - {cid} -> {tgt} (target status: {tver})")

        print("\n=== RE-GRAINED THESIS SATURATION CURVE (3 ARTICLES) ===")
        for step, aid, occs, dist, new_c, dup_c, cum, rate in sat_rows:
            print(
                f"  Art {step} ({aid:40s}): occs={occs:3d} | theses={dist:2d} | "
                f"new={new_c:2d} | dup={dup_c:2d} ({rate*100:4.1f}% collapse) | cum={cum:3d}"
            )
        xs = [math.log(r[0]) for r in sat_rows]
        ys = [math.log(r[6]) for r in sat_rows]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        c_coef = math.exp(my - beta * mx)
        print(f"\nRe-grained Heaps' law fit: N(k) = {c_coef:.1f} * k^{beta:.3f}")
        for k in (10, 40, 94, 99):
            print(f"  Projected canonical theses at {k:2d} articles: ~{int(round(c_coef * (k ** beta))):,}")

        # Also check all permutations of article order (3! = 6) so order bias is transparent!
        print("\nOrder-invariance check (average collapse % on 2nd and 3rd article across all 6 orderings):")
        import itertools
        by_art = {}
        for aid in ordered_arts:
            by_art[aid] = {
                r[0]
                for r in conn.execute(
                    "SELECT DISTINCT co.claim_id FROM claim_occurrences co JOIN claims c ON c.claim_id=co.claim_id WHERE co.article_id=? AND c.claim_tier='thesis'",
                    (aid,),
                )
            }
        art2_rates, art3_rates = [], []
        for perm in itertools.permutations(ordered_arts):
            s1 = by_art[perm[0]]
            s2 = by_art[perm[1]]
            s3 = by_art[perm[2]]
            art2_rates.append(len(s2 & s1) / max(1, len(s2)))
            art3_rates.append(len(s3 & (s1 | s2)) / max(1, len(s3)))
        print(f"  2nd article overlap: mean={sum(art2_rates)/6*100:.1f}% (range {min(art2_rates)*100:.1f}%–{max(art2_rates)*100:.1f}%)")
        print(f"  3rd article overlap: mean={sum(art3_rates)/6*100:.1f}% (range {min(art3_rates)*100:.1f}%–{max(art3_rates)*100:.1f}%)")

        # Own-source contradiction summary after re-graining
        print("\nOwn-source contradictions across re-grained theses:")
        for r in conn.execute(
            "SELECT claim_id, verification_status, own_source_contradicts, own_source_contradiction_count, canonical_statement FROM claims WHERE claim_tier='thesis' AND own_source_contradiction_count > 0 ORDER BY claim_id"
        ):
            print(f"  {r[0]} ({r[1][:3]}) | {r[2]} (n={r[3]}) | {r[4][:80]}")
    finally:
        conn.close()

    export_all()


if __name__ == "__main__":
    apply_regrain(ROOT / "_data" / "staging" / "regrain_plan.json")
