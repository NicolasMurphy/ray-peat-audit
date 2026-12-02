from __future__ import annotations

import argparse
import difflib
import json
import math
import pathlib
import re
from datetime import datetime, timezone
from typing import Any

from build_citation_graph import compute_citation_rollup
from export_obsidian import export_all
from init_db import ROOT, get_conn


def export_thesis_registry() -> pathlib.Path:
    """Write a compact registry of all existing canonical theses so extractors map duplicates upfront."""
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT c.claim_id, c.claim_type, c.canonical_statement, c.proposed_mechanism,
                   COUNT(DISTINCT co.article_id) AS art_cnt
            FROM claims c
            LEFT JOIN claim_occurrences co ON co.claim_id = c.claim_id
            WHERE c.claim_tier = 'thesis'
            GROUP BY c.claim_id
            ORDER BY art_cnt DESC, c.claim_id ASC
            """
        ).fetchall()
        reg = [
            {
                "claim_id": r["claim_id"],
                "type": r["claim_type"],
                "statement": r["canonical_statement"],
                "mechanism": r["proposed_mechanism"],
                "articles": r["art_cnt"],
            }
            for r in rows
        ]
        out = ROOT / "_data" / "staging" / "thesis_registry.json"
        out.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
        tsv_out = ROOT / "_data" / "staging" / "thesis_registry.tsv"
        tsv_lines = ["claim_id\ttype\tarticles\tstatement"]
        for r in reg:
            st = (r["statement"] or "").replace("\t", " ").replace("\n", " ").strip()
            tsv_lines.append(f"{r['claim_id']}\t{r['type']}\t{r['articles']}\t{st}")
        tsv_out.write_text("\n".join(tsv_lines) + "\n", encoding="utf-8")
        print(
            f"Exported thesis_registry.json ({len(reg)} theses, {out.stat().st_size // 1024} KB) "
            f"and thesis_registry.tsv ({tsv_out.stat().st_size // 1024} KB)"
        )
        return out
    finally:
        conn.close()


def slugify(text: str, max_len: int = 58) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:max_len].strip("-") or "claim"


def article_date_bounds(conn, article_id: str) -> tuple[int | None, str | None, str]:
    row = conn.execute(
        "SELECT raw_copyright, wayback_first_seen, latest_cited_year FROM articles WHERE article_id = ?",
        (article_id,),
    ).fetchone()
    if not row:
        return None, None, f"No date record for {article_id}"
    lcy = row["latest_cited_year"]
    wb = row["wayback_first_seen"]
    # Also inspect article-level copyright year if distinct from site-wide 2006-2025
    cr = row["raw_copyright"] or ""
    cr_years = [int(y) for y in re.findall(r"(?:©|Copyright)[^;]{0,30}?\b((?:199|200|201|202)\d)\b", cr) if y != "2025"]
    cr_year = min(cr_years) if cr_years else None
    wb_year = int(wb[:4]) if wb and len(wb) >= 4 else None
    # Effective floor = latest_cited_year (if plausible <= wb_year); ceiling = wayback_first_seen
    floor_yr = lcy if (lcy and (not wb_year or lcy <= wb_year)) else cr_year
    return floor_yr, wb, f"{article_id} (latest ref: {lcy or 'none'}, copyright: {cr_year or 'site-only'}, Wayback: {wb or 'none'})"


def compute_dynamic_claim_date(conn, article_ids: set[str]) -> tuple[str, str, str]:
    if not article_ids:
        return "indeterminate", "indeterminate", "No asserting articles."
    infos = []
    for aid in sorted(article_ids):
        floor_yr, wb, desc = article_date_bounds(conn, aid)
        infos.append((wb or "9999-99-99", floor_yr, wb, aid, desc))
    infos.sort(key=lambda x: x[0])
    earliest_wb_sort, floor_yr, wb, earliest_aid, desc = infos[0]
    wb_yr = int(wb[:4]) if wb and len(wb) >= 4 else None
    # Also check if another asserting article has an even earlier hard floor (like SDA 2000 vs TSA 2001)
    all_floors = [x[1] for x in infos if x[1] is not None]
    min_floor = min(all_floors) if all_floors else None

    if wb_yr and min_floor and min_floor < wb_yr:
        disp = f"{min_floor}–{wb_yr}"
        prec = "date_range"
    elif wb_yr:
        disp = str(wb_yr)
        prec = "wayback_upper_bound"
    elif min_floor:
        disp = str(min_floor)
        prec = "citation_lower_bound"
    else:
        disp = "indeterminate"
        prec = "indeterminate"
    prov = f"Earliest Wayback verified in {desc}" + (
        f"; also asserted in {len(article_ids)-1} other article(s)." if len(article_ids) > 1 else "."
    )
    return disp, prec, prov


def ensure_source_for_ref(conn, article_id: str, ref_index: int, next_src_box: list[int]) -> str | None:
    row = conn.execute(
        "SELECT ref_id, raw_text, parsed_authors, parsed_year, parsed_journal, parsed_title, canonical_source_id FROM article_references WHERE article_id = ? AND ref_index = ?",
        (article_id, ref_index),
    ).fetchone()
    if not row:
        return None
    if row["canonical_source_id"]:
        return row["canonical_source_id"]

    # Check lightweight title+year match against existing sources before allocating a new SRC-*
    pt = (row["parsed_title"] or row["raw_text"][:140]).strip()
    py = row["parsed_year"]
    nt = re.sub(r"[^a-z0-9]+", " ", pt.lower()).strip()[:85]
    if nt and len(nt) >= 18:
        cand = conn.execute("SELECT source_id, title, year FROM sources WHERE year = ? OR ? IS NULL", (py, py)).fetchall()
        for c in cand:
            ct = re.sub(r"[^a-z0-9]+", " ", (c["title"] or "").lower()).strip()[:85]
            if ct and difflib.SequenceMatcher(None, nt, ct).ratio() >= 0.90:
                conn.execute("UPDATE article_references SET canonical_source_id = ? WHERE ref_id = ?", (c["source_id"], row["ref_id"]))
                return c["source_id"]

    sid = f"SRC-{next_src_box[0]:04d}"
    next_src_box[0] += 1
    raw = row["raw_text"]
    au = "Unknown"
    if row["parsed_authors"]:
        m = re.match(r"([A-Za-z'\-]+)", row["parsed_authors"].strip())
        if m:
            au = m.group(1)
    yr_s = str(py) if py else "n.d."
    jn = row["parsed_journal"]
    canon = f"{au} ({yr_s}). {pt.rstrip('.')}.{f' {jn}.' if jn else ''}"
    conn.execute(
        """
        INSERT INTO sources (
            source_id, canonical_citation, first_author, authors, year, title,
            journal_or_venue, source_type, resolution_method, retrieval_status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, 'journal_article', 'unresolved', 'pending')
        """,
        (sid, canon, au, row["parsed_authors"] or au, py, pt[:240], jn),
    )
    conn.execute("UPDATE article_references SET canonical_source_id = ? WHERE ref_id = ?", (sid, row["ref_id"]))
    return sid


def ensure_inline_source(conn, inline_str: str, next_src_box: list[int]) -> str:
    clean = inline_str.strip()
    existing = conn.execute("SELECT source_id FROM sources WHERE canonical_citation = ? OR title = ?", (clean, clean)).fetchone()
    if existing:
        return existing["source_id"]
    sid = f"SRC-{next_src_box[0]:04d}"
    next_src_box[0] += 1
    m_yr = re.search(r"\b(18|19|20)\d{2}\b", clean)
    yr = int(m_yr.group(0)) if m_yr else None
    m_au = re.match(r"([A-Za-z'\-]+)", clean)
    au = m_au.group(1) if m_au else "Unknown"
    conn.execute(
        """
        INSERT INTO sources (
            source_id, canonical_citation, first_author, authors, year, title,
            source_type, resolution_method, retrieval_status
        ) VALUES (?, ?, ?, ?, ?, ?, 'journal_article', 'inline_extracted', 'pending')
        """,
        (sid, clean, au, au, yr, clean),
    )
    return sid


def ingest_files(files: list[pathlib.Path], do_export: bool = False) -> None:
    conn = get_conn()
    try:
        max_clm = max(
            (int(r[0].split("-")[1]) for r in conn.execute("SELECT claim_id FROM claims").fetchall() if re.match(r"CLM-\d+", r[0])),
            default=0,
        )
        max_src = max(
            (int(r[0].split("-")[1]) for r in conn.execute("SELECT source_id FROM sources").fetchall() if re.match(r"SRC-\d+", r[0])),
            default=0,
        )
        next_src_box = [max_src + 1]
        existing_slugs = {r[0] for r in conn.execute("SELECT slug FROM claims").fetchall()}
        existing_theses = {
            r["claim_id"]: r["canonical_statement"]
            for r in conn.execute("SELECT claim_id, canonical_statement FROM claims WHERE claim_tier = 'thesis'").fetchall()
        }
        seen_theses_ever = set(existing_theses.keys())
        max_step = conn.execute("SELECT COALESCE(MAX(step_order), 0) FROM corpus_saturation_log").fetchone()[0]
        now = datetime.now(timezone.utc).isoformat()

        # Track newly created theses within this batch to dedup parallel workers creating the exact same thesis
        batch_new_theses: list[tuple[str, str]] = []  # (claim_id, norm_statement)

        def unique_slug(base: str) -> str:
            s = slugify(base)
            if s not in existing_slugs:
                existing_slugs.add(s)
                return s
            i = 2
            while f"{s}-{i}" in existing_slugs:
                i += 1
            out = f"{s}-{i}"
            existing_slugs.add(out)
            return out

        def find_near_dup_thesis(stmt: str) -> str | None:
            ns = re.sub(r"[^a-z0-9]+", " ", stmt.lower()).strip()
            for cid, estmt in list(existing_theses.items()) + batch_new_theses:
                es = re.sub(r"[^a-z0-9]+", " ", estmt.lower()).strip()
                if difflib.SequenceMatcher(None, ns, es).ratio() >= 0.84:
                    return cid
            return None

        touched_claims: set[str] = set()

        for fp in files:
            data = json.loads(fp.read_text(encoding="utf-8"))
            articles_payload = data.get("articles", [data])
            for art in articles_payload:
                aid = art["article_id"]
                already_logged = conn.execute("SELECT 1 FROM corpus_saturation_log WHERE article_id = ?", (aid,)).fetchone()
                if already_logged:
                    print(f"  [skip] {aid} already ingested in corpus_saturation_log")
                    continue

                wb_date = conn.execute("SELECT wayback_first_seen FROM articles WHERE article_id = ?", (aid,)).fetchone()
                wb_str = wb_date[0] if wb_date else None

                art_thesis_ids: set[str] = set()
                art_occ_count = 0
                valid_types = {"physiological", "mechanistic", "clinical_outcome", "pharmacological", "dietary", "historical_institutional"}

                for th in art.get("theses") or []:
                    match_id = th.get("match_claim_id")
                    stmt = (th.get("canonical_statement") or "").strip()
                    if match_id and match_id not in existing_theses:
                        match_id = None
                    if not match_id and stmt:
                        match_id = find_near_dup_thesis(stmt)

                    if match_id:
                        cid = match_id
                    else:
                        max_clm += 1
                        cid = f"CLM-{max_clm:04d}"
                        ctype = th.get("claim_type", "physiological")
                        if ctype not in valid_types:
                            ctype = "physiological"
                        slug = unique_slug(th.get("slug") or stmt)
                        conn.execute(
                            """
                            INSERT INTO claims (
                                claim_id, slug, canonical_statement, claim_tier, claim_type,
                                subject_entity, object_entity, biological_context, proposed_mechanism,
                                verification_status, own_source_contradicts
                            ) VALUES (?, ?, ?, 'thesis', ?, ?, ?, ?, ?, 'unverified', 'unverified')
                            """,
                            (
                                cid,
                                slug,
                                stmt,
                                ctype,
                                th.get("subject_entity"),
                                th.get("object_entity"),
                                th.get("biological_context", "mammalian_general"),
                                th.get("proposed_mechanism"),
                            ),
                        )
                        existing_theses[cid] = stmt
                        batch_new_theses.append((cid, stmt))

                    art_thesis_ids.add(cid)
                    touched_claims.add(cid)

                    # Insert primary thesis assertion occurrence(s) + any bundled adduced_evidence occurrences!
                    occ_items = []
                    if th.get("verbatim_quote"):
                        occ_items.append(
                            {
                                "role": th.get("occurrence_role", "thesis_assertion"),
                                "paragraph_index": th.get("paragraph_index", 0),
                                "verbatim_quote": th["verbatim_quote"],
                                "local_proposed_mechanism": th.get("proposed_mechanism"),
                                "attribution_status": th.get("attribution_status", "asserted_bare"),
                                "attribution_note": th.get("attribution_note"),
                                "matched_ref_indices": th.get("matched_ref_indices") or [],
                                "inline_only_citations": th.get("inline_only_citations") or [],
                            }
                        )
                    for ev in th.get("adduced_evidence") or []:
                        if not ev.get("verbatim_quote"):
                            continue
                        occ_items.append(
                            {
                                "role": "adduced_evidence",
                                "paragraph_index": ev.get("paragraph_index", th.get("paragraph_index", 0)),
                                "verbatim_quote": ev["verbatim_quote"],
                                "local_proposed_mechanism": ev.get("local_proposed_mechanism"),
                                "attribution_status": ev.get("attribution_status", "bibliography_inferred"),
                                "attribution_note": ev.get("attribution_note") or ev.get("summary"),
                                "matched_ref_indices": ev.get("matched_ref_indices") or [],
                                "inline_only_citations": ev.get("inline_only_citations") or [],
                            }
                        )

                    for oi in occ_items:
                        attr = oi["attribution_status"]
                        if attr not in ("explicitly_cited", "bibliography_inferred", "vague_attribution", "asserted_bare"):
                            attr = "asserted_bare"
                        role = oi["role"] if oi["role"] in ("thesis_assertion", "adduced_evidence", "background_setup") else "thesis_assertion"
                        cur = conn.execute(
                            """
                            INSERT INTO claim_occurrences (
                                claim_id, article_id, paragraph_index, verbatim_quote,
                                local_proposed_mechanism, attribution_status, attribution_note,
                                wayback_earliest_seen, occurrence_role
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                cid,
                                aid,
                                oi["paragraph_index"],
                                oi["verbatim_quote"],
                                oi["local_proposed_mechanism"],
                                attr,
                                oi["attribution_note"],
                                wb_str,
                                role,
                            ),
                        )
                        occ_id = cur.lastrowid
                        art_occ_count += 1
                        link_attr = "explicitly_cited" if attr == "explicitly_cited" else "bibliography_inferred"
                        for ridx in oi["matched_ref_indices"]:
                            if not isinstance(ridx, int):
                                continue
                            sid = ensure_source_for_ref(conn, aid, ridx, next_src_box)
                            if sid:
                                conn.execute(
                                    """
                                    INSERT INTO claim_source_links (claim_id, source_id, article_id, occurrence_id, attribution_type)
                                    VALUES (?, ?, ?, ?, ?)
                                    ON CONFLICT(claim_id, source_id, article_id) DO UPDATE SET
                                        attribution_type = CASE
                                            WHEN claim_source_links.attribution_type = 'explicitly_cited' OR excluded.attribution_type = 'explicitly_cited'
                                            THEN 'explicitly_cited' ELSE 'bibliography_inferred' END
                                    """,
                                    (cid, sid, aid, occ_id, link_attr),
                                )
                        for ic in oi["inline_only_citations"]:
                            if not ic or len(str(ic).strip()) < 4:
                                continue
                            sid = ensure_inline_source(conn, str(ic), next_src_box)
                            conn.execute(
                                """
                                INSERT INTO claim_source_links (claim_id, source_id, article_id, occurrence_id, attribution_type)
                                VALUES (?, ?, ?, ?, 'explicitly_cited')
                                ON CONFLICT(claim_id, source_id, article_id) DO UPDATE SET attribution_type = 'explicitly_cited'
                                """,
                                (cid, sid, aid, occ_id),
                            )

                # Update article status & saturation log
                new_cnt = len(art_thesis_ids - seen_theses_ever)
                dup_cnt = len(art_thesis_ids & seen_theses_ever)
                seen_theses_ever |= art_thesis_ids
                max_step += 1
                collapse = round(dup_cnt / max(1, len(art_thesis_ids)), 4) if art_thesis_ids else 0.0
                conn.execute(
                    """
                    INSERT INTO corpus_saturation_log
                        (step_order, article_id, raw_occurrences, distinct_claims, new_claims, duplicate_claims, cumulative_claims, article_collapse_rate, recorded_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (max_step, aid, art_occ_count, len(art_thesis_ids), new_cnt, dup_cnt, len(seen_theses_ever), collapse, now),
                )
                conn.execute("UPDATE articles SET extraction_status = 'canonicalized' WHERE article_id = ?", (aid,))
                print(
                    f"  Art {max_step:2d} ({aid:40s}): occs={art_occ_count:3d} | theses={len(art_thesis_ids):2d} "
                    f"| new={new_cnt:2d} | dup={dup_cnt:2d} ({collapse*100:4.1f}%) | cum={len(seen_theses_ever)}"
                )

        # Recompute citation_rollup, dynamic dates, and own_source_contradicts for touched claims
        for cid in touched_claims:
            occs = conn.execute("SELECT article_id, attribution_status FROM claim_occurrences WHERE claim_id = ?", (cid,)).fetchall()
            arts = {o["article_id"] for o in occs}
            rollup = compute_citation_rollup([o["attribution_status"] for o in occs])
            fdate, dprec, dprov = compute_dynamic_claim_date(conn, arts)
            n_src = conn.execute("SELECT COUNT(DISTINCT source_id) FROM claim_source_links WHERE claim_id = ?", (cid,)).fetchone()[0]
            ver = conn.execute("SELECT verification_status FROM claims WHERE claim_id = ?", (cid,)).fetchone()[0]
            if n_src == 0:
                osc = "not_applicable"
            elif ver != "verified":
                osc = "unverified"
            else:
                # Preserve existing verified value; do NOT silently convert 'not_applicable' -> 'no'
                # when a later article adds unchecked sources (mark 'unverified' so QA catches it for link reconciliation).
                cur_osc = conn.execute("SELECT own_source_contradicts FROM claims WHERE claim_id = ?", (cid,)).fetchone()[0]
                osc = "unverified" if cur_osc == "not_applicable" else cur_osc
            conn.execute(
                """
                UPDATE claims
                SET citation_rollup = ?, first_asserted_date = ?, date_precision = ?, date_provenance = ?, own_source_contradicts = ?
                WHERE claim_id = ?
                """,
                (rollup, fdate, dprec, dprov, osc, cid),
            )

        conn.commit()
        export_thesis_registry()
        if do_export:
            export_all()
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Ingest thesis-level article extraction JSON files into SQLite")
    ap.add_argument("--export-registry", action="store_true")
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--export-obsidian", action="store_true")
    args = ap.parse_args()
    if args.export_registry:
        export_thesis_registry()
    if args.files:
        ingest_files([pathlib.Path(f) for f in args.files], do_export=args.export_obsidian)
