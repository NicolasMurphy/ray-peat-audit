from __future__ import annotations

import argparse
import json
import pathlib
import sys
from datetime import datetime, timezone

from export_obsidian import export_all
from init_db import get_conn
from qa_linter import lint_claim_verdict


def commit_source_audits(path: pathlib.Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    records = data if isinstance(data, list) else data.get("sources", [data])
    now = datetime.now(timezone.utc).isoformat()
    conn = get_conn()
    try:
        for s in records:
            sid = s["source_id"]
            ret_status = s["retrieval_status"]
            if ret_status not in ("full_text", "abstract_only", "metadata_only", "unretrievable"):
                raise ValueError(f"{sid}: invalid retrieval_status {ret_status!r}")
            search_logs = s.get("search_logs") or []
            if ret_status == "unretrievable" and not search_logs:
                raise ValueError(f"{sid}: unretrievable source MUST include search_logs")

            conn.execute(
                """
                UPDATE sources SET
                    doi = COALESCE(?, doi),
                    pmid = COALESCE(?, pmid),
                    pmcid = COALESCE(?, pmcid),
                    canonical_url = COALESCE(?, canonical_url),
                    retrieval_status = ?,
                    source_findings_summary = ?,
                    retrieval_search_log = ?,
                    verified_at = ?
                WHERE source_id = ?
                """,
                (
                    s.get("doi"),
                    s.get("pmid"),
                    s.get("pmcid"),
                    s.get("canonical_url"),
                    ret_status,
                    s.get("source_findings_summary"),
                    json.dumps(search_logs, ensure_ascii=False) if search_logs else None,
                    now,
                    sid,
                ),
            )
            for lg in search_logs:
                conn.execute(
                    """
                    INSERT INTO search_logs (target_type, target_id, tool_or_db, query, result_count, summary, searched_at)
                    VALUES ('source', ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sid,
                        lg.get("tool_or_db", "unknown"),
                        lg.get("query", ""),
                        lg.get("result_count"),
                        lg.get("summary"),
                        now,
                    ),
                )
            for cf in s.get("claim_fidelities") or []:
                fid = cf["citation_fidelity"]
                axis = cf.get("contradiction_axis", "none")
                if fid == "contradicts" and axis == "none":
                    raise ValueError(f"{sid} -> {cf['claim_id']}: citation_fidelity='contradicts' requires contradiction_axis in ('phenomenon','mechanism','both')")
                conn.execute(
                    """
                    UPDATE claim_source_links
                    SET citation_fidelity = ?, contradiction_axis = ?, fidelity_note = ?
                    WHERE source_id = ? AND claim_id = ?
                    """,
                    (fid, axis, cf.get("fidelity_note"), sid, cf["claim_id"]),
                )
        conn.commit()
        print(f"Committed {len(records)} source audits from {path.name}.")
    finally:
        conn.close()


def _recompute_own_source_contradiction(conn, claim_id: str, explicit_note: str | None = None) -> None:
    links = conn.execute(
        "SELECT source_id, contradiction_axis, fidelity_note FROM claim_source_links WHERE claim_id = ?",
        (claim_id,),
    ).fetchall()
    by_src: dict[str, tuple[str, str | None]] = {}
    for lk in links:
        sid, ax, fn = lk["source_id"], lk["contradiction_axis"], lk["fidelity_note"]
        if sid not in by_src or (by_src[sid][0] == "none" and ax != "none"):
            by_src[sid] = (ax, fn)
    if not by_src:
        status, cnt, note = "not_applicable", 0, None
    else:
        real = [(sid, ax, fn) for sid, (ax, fn) in by_src.items() if ax != "none"]
        if not real:
            status, cnt, note = "no", 0, None
        else:
            axes = {ax for _, ax, _ in real}
            if "both" in axes or ("phenomenon" in axes and "mechanism" in axes):
                status = "contradicts_both"
            elif "phenomenon" in axes:
                status = "contradicts_phenomenon"
            else:
                status = "contradicts_mechanism"
            cnt = len(real)
            note = explicit_note or " ".join(f"[{sid}] {fn}" for sid, _, fn in real if fn)
    conn.execute(
        """
        UPDATE claims
        SET own_source_contradicts = ?,
            own_source_contradiction_count = ?,
            own_source_contradiction_note = COALESCE(?, own_source_contradiction_note)
        WHERE claim_id = ?
        """,
        (status, cnt, note, claim_id),
    )


def commit_claim_verdicts(path: pathlib.Path, export: bool = True) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    records = data if isinstance(data, list) else data.get("verdicts", [data])

    all_errors: list[str] = []
    for rec in records:
        all_errors.extend(lint_claim_verdict(rec))
    if all_errors:
        print(f"QA LINTER REJECTED {path.name} ({len(all_errors)} errors):")
        for e in all_errors:
            print("  -", e)
        sys.exit(1)

    now = datetime.now(timezone.utc).isoformat()
    conn = get_conn()
    try:
        for rec in records:
            cid = rec["claim_id"]
            conn.execute(
                """
                UPDATE claims SET
                    verification_status = 'verified',
                    phenomenon_status = ?,
                    mechanism_status = ?,
                    evidence_scope = ?,
                    confidence = ?,
                    phenomenon_rationale = ?,
                    mechanism_rationale = ?,
                    field_first_primary_year = ?,
                    field_consensus_year = ?,
                    timing_vs_field = ?,
                    timing_rationale = ?,
                    verified_at = ?
                WHERE claim_id = ?
                """,
                (
                    rec["phenomenon_status"],
                    rec["mechanism_status"],
                    rec["evidence_scope"],
                    rec.get("confidence", "medium"),
                    rec["phenomenon_rationale"],
                    rec["mechanism_rationale"],
                    rec.get("field_first_primary_year"),
                    rec.get("field_consensus_year"),
                    rec["timing_vs_field"],
                    rec["timing_rationale"],
                    now,
                    cid,
                ),
            )
            _recompute_own_source_contradiction(conn, cid, rec.get("own_source_contradiction_note"))
            conn.execute("DELETE FROM verification_evidence WHERE claim_id = ?", (cid,))
            for ev in rec.get("evidence") or []:
                conn.execute(
                    """
                    INSERT INTO verification_evidence
                        (claim_id, citation_label, url, doi, pmid, pub_year, source_tier, stance, doi_pmid_validated, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cid,
                        ev["citation_label"],
                        ev["url"],
                        ev.get("doi"),
                        ev.get("pmid"),
                        ev.get("pub_year"),
                        ev["source_tier"],
                        ev["stance"],
                        1 if ev.get("doi_pmid_validated") else 0,
                        ev.get("notes"),
                    ),
                )
            conn.execute(
                "DELETE FROM search_logs WHERE target_type = 'claim' AND target_id = ?",
                (cid,),
            )
            for lg in rec.get("search_logs") or []:
                conn.execute(
                    """
                    INSERT INTO search_logs (target_type, target_id, tool_or_db, query, result_count, summary, searched_at)
                    VALUES ('claim', ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cid,
                        lg["tool_or_db"],
                        lg["query"],
                        lg.get("result_count"),
                        lg.get("summary"),
                        now,
                    ),
                )
        conn.commit()
        print(f"Committed {len(records)} QA-verified claim verdicts from {path.name}.")
    finally:
        conn.close()

    if export:
        export_all()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Validate and commit staged source audits or claim verdicts")
    ap.add_argument("--sources", help="Path to staged source audits JSON")
    ap.add_argument("--claims", help="Path to staged claim verdicts JSON")
    ap.add_argument("--no-export", action="store_true")
    args = ap.parse_args()
    if args.sources:
        commit_source_audits(pathlib.Path(args.sources))
    if args.claims:
        commit_claim_verdicts(pathlib.Path(args.claims), export=not args.no_export)
