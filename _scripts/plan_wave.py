from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
from typing import Any

from init_db import ROOT, get_conn


def plan_interleaved_wave(wave_size: int = 30, bare_ratio: float | None = None) -> dict[str, Any]:
    """
    Build a stratified, interleaved verification wave mixing bare/vague claims and cited claims
    proportionally to the remaining unverified pool (when bare_ratio is None) and balanced
    across claim_type and asserting articles.
    """
    conn = get_conn()
    try:
        rows = [
            dict(r)
            for r in conn.execute(
                """
                SELECT c.claim_id, c.canonical_statement, c.claim_type, c.citation_rollup,
                       c.first_asserted_date, c.proposed_mechanism,
                       COUNT(DISTINCT co.article_id) AS article_count,
                       COUNT(DISTINCT csl.source_id) AS cited_source_count,
                       MIN(co.article_id) AS primary_article
                FROM claims c
                LEFT JOIN claim_occurrences co ON co.claim_id = c.claim_id
                LEFT JOIN claim_source_links csl ON csl.claim_id = c.claim_id
                WHERE c.verification_status = 'unverified' AND c.claim_tier = 'thesis'
                GROUP BY c.claim_id
                ORDER BY article_count DESC, c.claim_id ASC
                """
            ).fetchall()
        ]
        bare_pool = [r for r in rows if r["cited_source_count"] == 0]
        cited_pool = [r for r in rows if r["cited_source_count"] > 0]

        def round_robin_by_type_and_article(pool: list[dict[str, Any]], target_n: int) -> list[dict[str, Any]]:
            # Partition by (claim_type, primary_article) and cycle across both dimensions evenly
            type_art: dict[str, dict[str, list[dict[str, Any]]]] = collections.defaultdict(
                lambda: collections.defaultdict(list)
            )
            for item in pool:
                type_art[item["claim_type"]][item["primary_article"]].append(item)
            for ct in type_art:
                for aid in type_art[ct]:
                    type_art[ct][aid].sort(key=lambda x: (-x["article_count"], x["claim_id"]))

            type_order = sorted(type_art.keys(), key=lambda k: -sum(len(v) for v in type_art[k].values()))
            art_cursors: dict[str, int] = {ct: 0 for ct in type_order}
            all_arts = sorted({item["primary_article"] for item in pool})
            picked: list[dict[str, Any]] = []
            while len(picked) < target_n:
                progressed = False
                for ct in type_order:
                    if len(picked) >= target_n:
                        break
                    # Pick next non-empty article bucket for this claim_type in round-robin order
                    for offset in range(len(all_arts)):
                        aid = all_arts[(art_cursors[ct] + offset) % len(all_arts)]
                        if type_art[ct].get(aid):
                            picked.append(type_art[ct][aid].pop(0))
                            art_cursors[ct] = (art_cursors[ct] + offset + 1) % len(all_arts)
                            progressed = True
                            break
                if not progressed:
                    break
            return picked

        effective_bare_ratio = (
            bare_ratio if bare_ratio is not None else (len(bare_pool) / len(rows) if rows else 0.0)
        )
        target_bare = min(len(bare_pool), int(round(wave_size * effective_bare_ratio)))
        target_cited = min(len(cited_pool), wave_size - target_bare)
        if target_bare + target_cited < wave_size:
            rem = wave_size - (target_bare + target_cited)
            if len(bare_pool) > target_bare:
                target_bare = min(len(bare_pool), target_bare + rem)
            elif len(cited_pool) > target_cited:
                target_cited = min(len(cited_pool), target_cited + rem)

        sel_bare = round_robin_by_type_and_article(bare_pool, target_bare)
        sel_cited = round_robin_by_type_and_article(cited_pool, target_cited)

        # Interleave 1-for-1 (bare, cited, bare, cited...)
        interleaved: list[dict[str, Any]] = []
        for i in range(max(len(sel_bare), len(sel_cited))):
            if i < len(sel_bare):
                interleaved.append(sel_bare[i])
            if i < len(sel_cited):
                interleaved.append(sel_cited[i])

        # Also list which unaudited Peat sources are attached to the selected cited claims
        sel_cids = [c["claim_id"] for c in sel_cited]
        needed_sources = []
        if sel_cids:
            ph = ",".join("?" for _ in sel_cids)
            needed_sources = [
                dict(r)
                for r in conn.execute(
                    f"""
                    SELECT DISTINCT s.source_id, s.canonical_citation, s.retrieval_status
                    FROM claim_source_links csl
                    JOIN sources s ON s.source_id = csl.source_id
                    WHERE csl.claim_id IN ({ph}) AND s.retrieval_status = 'pending'
                    ORDER BY s.source_id
                    """,
                    sel_cids,
                ).fetchall()
            ]

        return {
            "wave_size": len(interleaved),
            "weighting_mode": "proportional_to_remaining_pool" if bare_ratio is None else f"fixed_{bare_ratio:.2f}",
            "effective_bare_ratio": round(effective_bare_ratio, 4),
            "bare_count": len(sel_bare),
            "cited_count": len(sel_cited),
            "remaining_unverified_total": len(rows),
            "remaining_bare": len(bare_pool),
            "remaining_cited": len(cited_pool),
            "type_mix": dict(collections.Counter(c["claim_type"] for c in interleaved)),
            "article_mix": dict(collections.Counter(c["primary_article"] for c in interleaved)),
            "unaudited_sources_needed": len(needed_sources),
            "claims": interleaved,
        }
    finally:
        conn.close()


def saturation_report() -> None:
    conn = get_conn()
    try:
        rows = conn.execute("SELECT * FROM corpus_saturation_log ORDER BY step_order").fetchall()
        print("=== CORPUS CLAIM SATURATION CURVE ===")
        for r in rows:
            print(
                f"  Art {r['step_order']:2d} ({r['article_id']:40s}): "
                f"distinct={r['distinct_claims']:3d} | new={r['new_claims']:3d} | dup={r['duplicate_claims']:3d} "
                f"({r['article_collapse_rate']*100:4.1f}% collapse) | cum={r['cumulative_claims']:4d}"
            )
        if len(rows) >= 2:
            # Fit simple Heaps' law N(k) = c * k^beta on log-log
            xs = [math.log(r["step_order"]) for r in rows]
            ys = [math.log(r["cumulative_claims"]) for r in rows]
            mx = sum(xs) / len(xs)
            my = sum(ys) / len(ys)
            num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            den = sum((x - mx) ** 2 for x in xs)
            beta = num / den if den > 0 else 1.0
            c = math.exp(my - beta * mx)
            print(f"\nHeaps' law fit across {len(rows)} articles: N(k) = {c:.1f} * k^{beta:.3f}")
            for k in (10, 40, 95, 99):
                print(f"  Projected cumulative canonical claims at {k:2d} articles: ~{int(round(c * (k ** beta))):,}")
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Stratified interleaved wave planner & saturation tracker")
    ap.add_argument("--wave-size", type=int, default=30)
    ap.add_argument("--bare-ratio", type=float, default=None, help="Optional fixed bare ratio; defaults to proportional to remaining unverified pool")
    ap.add_argument("--saturation", action="store_true")
    args = ap.parse_args()
    if args.saturation:
        saturation_report()
    else:
        plan = plan_interleaved_wave(args.wave_size, args.bare_ratio)
        print(
            f"Interleaved wave preview ({plan['weighting_mode']}, bare_ratio={plan['effective_bare_ratio']*100:.1f}%): "
            f"{plan['wave_size']} claims (bare={plan['bare_count']}, cited={plan['cited_count']}, "
            f"unaudited_sources_needed={plan['unaudited_sources_needed']})"
        )
        print("  type_mix:", plan["type_mix"])
        print("  article_mix:", plan["article_mix"])
        print(f"  remaining unverified pool: {plan['remaining_unverified_total']} (bare={plan['remaining_bare']}, cited={plan['remaining_cited']})")
