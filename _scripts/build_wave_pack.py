from __future__ import annotations

import argparse
import json
import pathlib
from typing import Any

from init_db import ROOT, get_conn
from plan_wave import plan_interleaved_wave


def build_wave(wave_name: str, wave_size: int = 36, n_batches: int = 4) -> list[pathlib.Path]:
    plan = plan_interleaved_wave(wave_size=wave_size, bare_ratio=None)
    claims = plan["claims"]
    if not claims:
        print("No unverified theses remaining!")
        return []

    conn = get_conn()
    dossiers_dir = ROOT / "_data" / "source_dossiers"
    out_dir = ROOT / "_data" / "staging" / f"{wave_name}_inputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "_data" / "staging" / f"{wave_name}_outputs").mkdir(parents=True, exist_ok=True)

    try:
        # Split claims evenly into n_batches preserving proportional bare/cited balance in every batch
        buckets: list[list[dict[str, Any]]] = [[] for _ in range(n_batches)]
        for i, c in enumerate(claims):
            buckets[i % n_batches].append(c)

        paths: list[pathlib.Path] = []
        for bidx, bclaims in enumerate(buckets, 1):
            if not bclaims:
                continue
            cids = [c["claim_id"] for c in bclaims]
            # Gather all unaudited sources attached to this batch's claims
            ph = ",".join("?" for _ in cids)
            src_rows = conn.execute(
                f"""
                SELECT DISTINCT s.*
                FROM claim_source_links csl
                JOIN sources s ON s.source_id = csl.source_id
                WHERE csl.claim_id IN ({ph}) AND s.retrieval_status = 'pending'
                ORDER BY s.source_id
                """,
                cids,
            ).fetchall()

            src_pack = []
            for sr in src_rows:
                sid = sr["source_id"]
                dpath = dossiers_dir / f"{sid}.json"
                if dpath.exists():
                    src_pack.append(json.loads(dpath.read_text(encoding="utf-8")))
                else:
                    dep = [
                        dict(r)
                        for r in conn.execute(
                            """
                            SELECT csl.claim_id, csl.article_id, csl.attribution_type, c.canonical_statement, c.proposed_mechanism
                            FROM claim_source_links csl JOIN claims c ON c.claim_id = csl.claim_id
                            WHERE csl.source_id = ?
                            """,
                            (sid,),
                        ).fetchall()
                    ]
                    raw_refs = [
                        dict(r)
                        for r in conn.execute(
                            "SELECT article_id, ref_index, raw_text FROM article_references WHERE canonical_source_id = ?",
                            (sid,),
                        ).fetchall()
                    ]
                    item = dict(sr)
                    item["dependent_claims"] = dep
                    item["raw_peat_refs"] = raw_refs
                    src_pack.append(item)

            clm_pack = []
            for cid in cids:
                crow = conn.execute("SELECT * FROM claims WHERE claim_id = ?", (cid,)).fetchone()
                occs = [
                    dict(r)
                    for r in conn.execute(
                        """
                        SELECT article_id, paragraph_index, occurrence_role, verbatim_quote,
                               local_proposed_mechanism, attribution_status, attribution_note
                        FROM claim_occurrences WHERE claim_id = ?
                        ORDER BY article_id, paragraph_index
                        """,
                        (cid,),
                    ).fetchall()
                ]
                links = [
                    dict(r)
                    for r in conn.execute(
                        """
                        SELECT csl.source_id, csl.article_id, csl.attribution_type, csl.citation_fidelity,
                               csl.contradiction_axis, csl.fidelity_note,
                               s.canonical_citation, s.pmid, s.doi, s.retrieval_status, s.source_findings_summary
                        FROM claim_source_links csl JOIN sources s ON s.source_id = csl.source_id
                        WHERE csl.claim_id = ?
                        """,
                        (cid,),
                    ).fetchall()
                ]
                clm_pack.append(
                    {
                        "claim_id": cid,
                        "canonical_statement": crow["canonical_statement"],
                        "claim_type": crow["claim_type"],
                        "biological_context": crow["biological_context"],
                        "proposed_mechanism": crow["proposed_mechanism"],
                        "citation_rollup": crow["citation_rollup"],
                        "first_asserted_date": crow["first_asserted_date"],
                        "date_precision": crow["date_precision"],
                        "date_provenance": crow["date_provenance"],
                        "occurrences": occs,
                        "peat_cited_sources": links,
                    }
                )

            out_p = out_dir / f"batch_{bidx}.json"
            out_p.write_text(
                json.dumps(
                    {
                        "wave_name": wave_name,
                        "batch_index": bidx,
                        "weighting_mode": plan["weighting_mode"],
                        "effective_bare_ratio": plan["effective_bare_ratio"],
                        "source_count": len(src_pack),
                        "claim_count": len(clm_pack),
                        "sources": src_pack,
                        "claims": clm_pack,
                    },
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            paths.append(out_p)
            print(f"  {out_p.name}: {len(clm_pack)} claims, {len(src_pack)} unaudited sources")
        return paths
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build proportional interleaved verification wave input packs")
    ap.add_argument("--wave", required=True)
    ap.add_argument("--size", type=int, default=36)
    ap.add_argument("--batches", type=int, default=4)
    args = ap.parse_args()
    build_wave(args.wave, wave_size=args.size, n_batches=args.batches)
