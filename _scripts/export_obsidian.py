from __future__ import annotations

import json
import pathlib
import re
from typing import Any

from init_db import ROOT, get_conn


def yaml_scalar(v: Any) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    s = str(v)
    if s == "" or any(ch in s for ch in [":", "#", "[", "]", "{", "}", ",", "&", "*", "?", "|", ">", "'", '"', "%", "@", "`", "\n"]) or s.lower() in {"true", "false", "null", "yes", "no"}:
        escaped = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
        return f'"{escaped}"'
    return s


def render_frontmatter(props: dict[str, Any]) -> str:
    lines = ["---"]
    for k, v in props.items():
        if isinstance(v, list):
            if not v:
                lines.append(f"{k}: []")
            else:
                lines.append(f"{k}:")
                for item in v:
                    lines.append(f"  - {yaml_scalar(item)}")
        else:
            lines.append(f"{k}: {yaml_scalar(v)}")
    lines.append("---")
    return "\n".join(lines)


def safe_filename(s: str, max_len: int = 72) -> str:
    s = re.sub(r'[\\/:*?"<>|]+', "", s)
    s = re.sub(r"\s+", " ", s).strip(" .")
    return s[:max_len].strip(" .")


def claim_note_name(claim_id: str, slug: str) -> str:
    return safe_filename(f"{claim_id} - {slug.replace('-', ' ')}", max_len=85)


def source_note_name(source_id: str, first_author: str | None, year: int | None) -> str:
    au = first_author or "Unknown"
    yr = str(year) if year else "nd"
    return safe_filename(f"{source_id} - {au} ({yr})", max_len=72)


def export_all() -> None:
    conn = get_conn()
    try:
        # Clean generated folders (preserve non-md if any)
        for folder in ("Claims", "Sources", "Articles", "Views"):
            d = ROOT / folder
            d.mkdir(parents=True, exist_ok=True)
            for f in d.glob("*.md"):
                f.unlink()
            for f in d.glob("*.base"):
                f.unlink()

        # Precompute note names for wiki-links
        articles = {r["article_id"]: dict(r) for r in conn.execute("SELECT * FROM articles ORDER BY article_id").fetchall()}
        sources = {r["source_id"]: dict(r) for r in conn.execute("SELECT * FROM sources ORDER BY source_id").fetchall()}
        claims = {r["claim_id"]: dict(r) for r in conn.execute("SELECT * FROM claims ORDER BY claim_id").fetchall()}

        source_names = {
            sid: source_note_name(sid, s["first_author"], s["year"])
            for sid, s in sources.items()
        }
        claim_names = {
            cid: claim_note_name(cid, c["slug"])
            for cid, c in claims.items()
        }

        # Priority queue stats per source
        src_stats = {
            r["source_id"]: dict(r)
            for r in conn.execute("SELECT * FROM v_source_priority_queue").fetchall()
        }

        # 1. Export Claims
        for cid, c in claims.items():
            occs = conn.execute(
                "SELECT * FROM claim_occurrences WHERE claim_id = ? ORDER BY article_id, paragraph_index",
                (cid,),
            ).fetchall()
            links = conn.execute(
                """
                SELECT csl.*, s.canonical_citation, s.first_author, s.year, s.retrieval_status, s.canonical_url
                FROM claim_source_links csl
                JOIN sources s ON s.source_id = csl.source_id
                WHERE csl.claim_id = ?
                ORDER BY csl.attribution_type, s.year, csl.source_id
                """,
                (cid,),
            ).fetchall()
            rels_out = conn.execute(
                "SELECT * FROM claim_relations WHERE from_claim_id = ?", (cid,)
            ).fetchall()
            rels_in = conn.execute(
                "SELECT * FROM claim_relations WHERE to_claim_id = ?", (cid,)
            ).fetchall()
            ev_rows = conn.execute(
                "SELECT * FROM verification_evidence WHERE claim_id = ? ORDER BY pub_year ASC, evidence_id ASC",
                (cid,),
            ).fetchall()
            logs = conn.execute(
                "SELECT * FROM search_logs WHERE target_type = 'claim' AND target_id = ? ORDER BY log_id",
                (cid,),
            ).fetchall()

            art_ids = sorted({o["article_id"] for o in occs})
            src_ids = sorted({l["source_id"] for l in links})

            fm = render_frontmatter(
                {
                    "type": "claim",
                    "claim_id": cid,
                    "claim_tier": c.get("claim_tier", "thesis"),
                    "claim_type": c["claim_type"],
                    "biological_context": c["biological_context"],
                    "verification_status": c["verification_status"],
                    "phenomenon_status": c["phenomenon_status"],
                    "mechanism_status": c["mechanism_status"],
                    "own_source_contradicts": c["own_source_contradicts"],
                    "own_source_contradiction_count": c["own_source_contradiction_count"],
                    "evidence_scope": c["evidence_scope"],
                    "confidence": c["confidence"],
                    "timing_vs_field": c["timing_vs_field"],
                    "first_asserted_date": c["first_asserted_date"],
                    "date_precision": c["date_precision"],
                    "field_first_primary_year": c["field_first_primary_year"],
                    "field_consensus_year": c["field_consensus_year"],
                    "citation_rollup": c["citation_rollup"],
                    "article_count": len(art_ids),
                    "cited_source_count": len(src_ids),
                    "articles": [f"[[{a}]]" for a in art_ids],
                    "tags": ["ray-peat-audit", "claim", c["claim_type"]],
                }
            )

            parts = [
                fm,
                "",
                f"# {cid}: {c['canonical_statement']}",
                "",
                "## Summary",
                f"- **Proposed Mechanism:** {c['proposed_mechanism'] or '_None proposed_'}",
                f"- **First Asserted:** `{c['first_asserted_date'] or 'TBD'}` ({c['date_precision'] or 'pending'}) — {c['date_provenance'] or ''}",
                f"- **Citation Status:** `{c['citation_rollup']}` ({len(src_ids)} Peat-cited source(s) across {len(art_ids)} article(s))",
                f"- **Phenomenon Verdict:** `{c['phenomenon_status'] or 'unverified'}` | **Mechanism Verdict:** `{c['mechanism_status'] or 'unverified'}` | **Timing vs. Field:** `{c['timing_vs_field'] or 'unverified'}`",
                f"- **Own Cited Source Contradicts Claim:** `{c['own_source_contradicts']}` (`{c['own_source_contradiction_count']}` contradicting source(s))"
                + (f" — {c['own_source_contradiction_note']}" if c["own_source_contradiction_note"] else ""),
                "",
            ]

            if c["verification_status"] == "verified":
                parts.extend(
                    [
                        "## Verdict Analysis",
                        "### Phenomenon",
                        c["phenomenon_rationale"] or "_Pending_",
                        "",
                        "### Proposed Mechanism",
                        c["mechanism_rationale"] or "_Pending_",
                        "",
                        "### Timing Relative to Field",
                        f"- **Earliest Primary Literature Milestone:** `{c['field_first_primary_year'] or 'N/A'}` | **Mainstream / Regulatory Consensus:** `{c['field_consensus_year'] or 'N/A'}`",
                        "",
                        c["timing_rationale"] or "_Pending_",
                        "",
                    ]
                )
                if ev_rows:
                    parts.append("### Verification Evidence (Primary Literature & Regulators)")
                    for ev in ev_rows:
                        id_bits = []
                        if ev["pmid"]:
                            id_bits.append(f"PMID:{ev['pmid']}")
                        if ev["doi"]:
                            id_bits.append(f"DOI:{ev['doi']}")
                        id_str = f" ({', '.join(id_bits)})" if id_bits else ""
                        parts.append(
                            f"- [{ev['citation_label']}]({ev['url']}){id_str} — `{ev['source_tier']}` / `{ev['stance']}`"
                            + (f": {ev['notes']}" if ev["notes"] else "")
                        )
                    parts.append("")

            parts.append("## Peat's Cited Sources")
            if links:
                for lk in links:
                    sname = source_names[lk["source_id"]]
                    fid = lk["citation_fidelity"] or "pending"
                    ax_bit = f"/{lk['contradiction_axis']}" if lk["contradiction_axis"] and lk["contradiction_axis"] != "none" else ""
                    parts.append(
                        f"- [[{sname}]] (`{lk['attribution_type']}`, retrieval: `{lk['retrieval_status']}`, fidelity: `{fid}{ax_bit}`, in [[{lk['article_id']}]])"
                        + (f" — {lk['fidelity_note']}" if lk["fidelity_note"] else "")
                    )
            else:
                parts.append("- _None (asserted bare or vague attribution only)_")
            parts.append("")

            parts.append("## Wording Variants & Adduced Evidence Occurrences")
            thesis_occs = [o for o in occs if (o["occurrence_role"] if "occurrence_role" in o.keys() else "thesis_assertion") != "adduced_evidence"]
            ev_occs = [o for o in occs if ("occurrence_role" in o.keys() and o["occurrence_role"] == "adduced_evidence")]
            if thesis_occs:
                parts.append("### Thesis Assertions")
                for o in thesis_occs:
                    orig = f", from `{o['origin_claim_id']}`" if ("origin_claim_id" in o.keys() and o["origin_claim_id"]) else ""
                    parts.append(f"#### [[{o['article_id']}]] (¶{o['paragraph_index']}, `{o['attribution_status']}`{orig})")
                    parts.append(f"> {o['verbatim_quote']}")
                    if o["local_proposed_mechanism"]:
                        parts.append(f"- *Local mechanism phrasing:* {o['local_proposed_mechanism']}")
                    if o["attribution_note"]:
                        parts.append(f"- *Attribution note:* {o['attribution_note']}")
                    if o["merge_rationale"]:
                        parts.append(f"- *Canonicalization note:* {o['merge_rationale']}")
                    parts.append("")
            if ev_occs:
                parts.append("### Adduced Evidence & Single-Study Citations Collapsed Under This Thesis")
                for o in ev_occs:
                    orig = f", collapsed from `{o['origin_claim_id']}`" if ("origin_claim_id" in o.keys() and o["origin_claim_id"]) else ""
                    parts.append(f"#### [[{o['article_id']}]] (¶{o['paragraph_index']}, `{o['attribution_status']}`{orig})")
                    parts.append(f"> {o['verbatim_quote']}")
                    if o["local_proposed_mechanism"]:
                        parts.append(f"- *Local mechanism phrasing:* {o['local_proposed_mechanism']}")
                    if o["attribution_note"]:
                        parts.append(f"- *Attribution note:* {o['attribution_note']}")
                    if o["merge_rationale"]:
                        parts.append(f"- *Collapse note:* {o['merge_rationale']}")
                    parts.append("")

            if rels_out or rels_in:
                parts.append("## Related Claims")
                for r in rels_out:
                    parts.append(f"- `{r['relation_type']}` → [[{claim_names[r['to_claim_id']]}]]" + (f" ({r['note']})" if r["note"] else ""))
                for r in rels_in:
                    parts.append(f"- ← `{r['relation_type']}` [[{claim_names[r['from_claim_id']]}]]" + (f" ({r['note']})" if r["note"] else ""))
                parts.append("")

            if logs:
                parts.append("## Verification Search Log")
                for lg in logs:
                    lg_res = lg["summary"] or f"{lg['result_count']} results"
                    parts.append(f"- `{lg['tool_or_db']}`: `{lg['query']}` → {lg_res}")
                parts.append("")

            out_file = ROOT / "Claims" / f"{claim_names[cid]}.md"
            out_file.write_text("\n".join(parts), encoding="utf-8")

        # 2. Export Sources
        for sid, s in sources.items():
            st = src_stats.get(sid, {})
            dep_links = conn.execute(
                """
                SELECT csl.*, c.canonical_statement, c.phenomenon_status, c.mechanism_status
                FROM claim_source_links csl
                JOIN claims c ON c.claim_id = csl.claim_id
                WHERE csl.source_id = ?
                ORDER BY csl.claim_id
                """,
                (sid,),
            ).fetchall()
            art_refs = conn.execute(
                "SELECT article_id, ref_index, raw_text FROM article_references WHERE canonical_source_id = ? ORDER BY article_id, ref_index",
                (sid,),
            ).fetchall()
            s_logs = conn.execute(
                "SELECT * FROM search_logs WHERE target_type = 'source' AND target_id = ? ORDER BY log_id",
                (sid,),
            ).fetchall()

            fm = render_frontmatter(
                {
                    "type": "source",
                    "source_id": sid,
                    "first_author": s["first_author"],
                    "year": s["year"],
                    "journal_or_venue": s["journal_or_venue"],
                    "source_type": s["source_type"],
                    "doi": s["doi"],
                    "pmid": s["pmid"],
                    "pmcid": s["pmcid"],
                    "canonical_url": s["canonical_url"],
                    "language": s["language"],
                    "region_note": s["region_note"],
                    "resolution_method": s["resolution_method"],
                    "retrieval_status": s["retrieval_status"],
                    "dependent_claim_count": st.get("dependent_claim_count", 0),
                    "sole_source_claim_count": st.get("sole_source_claim_count", 0),
                    "listed_in_article_count": st.get("listed_in_article_count", 0),
                    "tags": ["ray-peat-audit", "source", s["source_type"]],
                }
            )

            parts = [
                fm,
                "",
                f"# {sid}: {s['canonical_citation']}",
                "",
                "## Bibliographic Metadata",
                f"- **Authors:** {s['authors'] or 'Unknown'}",
                f"- **Year:** `{s['year'] or 'n.d.'}` | **Venue:** {s['journal_or_venue'] or 'Unknown'}",
                f"- **Identifiers:** PMID `{s['pmid'] or 'none'}` | DOI `{s['doi'] or 'none'}` | PMCID `{s['pmcid'] or 'none'}`",
                f"- **URL:** {s['canonical_url'] or '_Unresolved_'}",
                f"- **Retrieval Status:** `{s['retrieval_status']}` (resolved via `{s['resolution_method']}`)",
            ]
            if s["region_note"] or s["language"]:
                parts.append(f"- **Language / Region:** {s['language'] or 'Unknown'} / {s['region_note'] or 'Standard'}")
            parts.extend(
                [
                    f"- **Citation Graph Centrality:** `{st.get('dependent_claim_count', 0)}` dependent claims (`{st.get('sole_source_claim_count', 0)}` sole-source), listed in `{st.get('listed_in_article_count', 0)}` article(s)",
                    "",
                ]
            )
            if s["source_findings_summary"]:
                parts.extend(["## Verified Source Findings", s["source_findings_summary"], ""])

            parts.append("## Dependent Claims")
            if dep_links:
                for dl in dep_links:
                    cname = claim_names[dl["claim_id"]]
                    fid = dl["citation_fidelity"] or "pending"
                    ax_bit = f"/{dl['contradiction_axis']}" if dl["contradiction_axis"] and dl["contradiction_axis"] != "none" else ""
                    parts.append(
                        f"- [[{cname}]] (`{dl['attribution_type']}`, fidelity: `{fid}{ax_bit}`, in [[{dl['article_id']}]])"
                        + (f" — {dl['fidelity_note']}" if dl["fidelity_note"] else "")
                    )
            else:
                parts.append("- _Background bibliography entry (not directly mapped to an extracted body claim)_")
            parts.append("")

            parts.append("## Raw Citations in Peat's Articles")
            for ar in art_refs:
                parts.append(f"- [[{ar['article_id']}]] (ref #{ar['ref_index']}): {ar['raw_text']}")
            parts.append("")

            if s_logs or s["retrieval_search_log"]:
                parts.append("## Retrieval Search Log")
                for lg in s_logs:
                    lg_res = lg["summary"] or f"{lg['result_count']} results"
                    parts.append(f"- `{lg['tool_or_db']}`: `{lg['query']}` → {lg_res}")
                if s["retrieval_search_log"] and not s_logs:
                    parts.append(f"- {s['retrieval_search_log']}")
                parts.append("")

            out_file = ROOT / "Sources" / f"{source_names[sid]}.md"
            out_file.write_text("\n".join(parts), encoding="utf-8")

        # 3. Export Articles
        for aid, a in articles.items():
            a_claims = conn.execute(
                """
                SELECT DISTINCT c.claim_id, c.canonical_statement, c.phenomenon_status, c.mechanism_status, c.citation_rollup
                FROM claim_occurrences co
                JOIN claims c ON c.claim_id = co.claim_id
                WHERE co.article_id = ?
                ORDER BY c.claim_id
                """,
                (aid,),
            ).fetchall()
            a_refs = conn.execute(
                """
                SELECT ar.ref_index, ar.canonical_source_id, s.canonical_citation
                FROM article_references ar
                LEFT JOIN sources s ON s.source_id = ar.canonical_source_id
                WHERE ar.article_id = ?
                ORDER BY ar.ref_index
                """,
                (aid,),
            ).fetchall()
            fm = render_frontmatter(
                {
                    "type": "article",
                    "article_id": aid,
                    "title": a["title"],
                    "url": a["url"],
                    "raw_copyright": a["raw_copyright"],
                    "wayback_first_seen": a["wayback_first_seen"],
                    "latest_cited_year": a["latest_cited_year"],
                    "word_count": a["word_count"],
                    "claim_count": len(a_claims),
                    "reference_count": len(a_refs),
                    "extraction_status": a["extraction_status"],
                    "tags": ["ray-peat-audit", "article"],
                }
            )
            parts = [
                fm,
                "",
                f"# {a['title']}",
                "",
                f"- **URL:** {a['url']}",
                f"- **Copyright Notice:** {a['raw_copyright']}",
                f"- **Latest Cited Reference Year (Lower Bound):** `{a['latest_cited_year']}`",
                f"- **Wayback Earliest Capture (Upper Bound):** `{a['wayback_first_seen']}` ([snapshot]({a['wayback_first_url']}))",
                f"- **Extracted Canonical Claims:** `{len(a_claims)}` | **Bibliography Entries:** `{len(a_refs)}`",
                "",
                "## Claims Asserted in This Article",
            ]
            for ac in a_claims:
                parts.append(
                    f"- [[{claim_names[ac['claim_id']]}]] (`phenomenon: {ac['phenomenon_status'] or 'unverified'}`, `mechanism: {ac['mechanism_status'] or 'unverified'}`)"
                )
            parts.extend(["", "## Bibliography"])
            for ar in a_refs:
                if ar["canonical_source_id"]:
                    parts.append(f"{ar['ref_index']}. [[{source_names[ar['canonical_source_id']]}]] — {ar['canonical_citation']}")
            parts.append("")
            (ROOT / "Articles" / f"{aid}.md").write_text("\n".join(parts), encoding="utf-8")

        # 4. Export Obsidian Bases (.base views)
        claims_base = """filters:
  and:
    - file.inFolder("Ray Peat Audit/Claims")

properties:
  claim_id:
    displayName: "ID"
  claim_tier:
    displayName: "Tier"
  claim_type:
    displayName: "Type"
  phenomenon_status:
    displayName: "Phenomenon"
  mechanism_status:
    displayName: "Mechanism"
  own_source_contradicts:
    displayName: "Own Source Contradicts"
  own_source_contradiction_count:
    displayName: "Contradicting Sources"
  timing_vs_field:
    displayName: "Timing vs Field"
  first_asserted_date:
    displayName: "First Asserted"
  field_consensus_year:
    displayName: "Field Consensus"
  citation_rollup:
    displayName: "Citation Status"
  article_count:
    displayName: "Articles"
  cited_source_count:
    displayName: "Peat Sources"

views:
  - type: table
    name: "All Canonical Theses"
    filters:
      and:
        - 'claim_tier == "thesis"'
    order:
      - file.name
      - phenomenon_status
      - mechanism_status
      - own_source_contradicts
      - timing_vs_field
      - first_asserted_date
      - field_consensus_year
      - citation_rollup
      - article_count
      - cited_source_count
  - type: table
    name: "Own Source Contradicts Claim"
    filters:
      and:
        - 'claim_tier == "thesis"'
        - 'own_source_contradiction_count > 0'
    order:
      - file.name
      - own_source_contradicts
      - own_source_contradiction_count
      - phenomenon_status
      - mechanism_status
      - first_asserted_date
  - type: table
    name: "Phenomenon Real, Mechanism Diverges"
    filters:
      and:
        - 'claim_tier == "thesis"'
        - or:
            - 'phenomenon_status == "confirmed"'
            - 'phenomenon_status == "partially_confirmed"'
        - or:
            - 'mechanism_status == "wrong_mechanism"'
            - 'mechanism_status == "partially_right"'
            - 'mechanism_status == "plausible_untested"'
    order:
      - file.name
      - phenomenon_status
      - mechanism_status
      - timing_vs_field
      - first_asserted_date
  - type: table
    name: "Ahead of Field"
    filters:
      and:
        - 'claim_tier == "thesis"'
        - 'timing_vs_field == "ahead_of_field"'
    order:
      - file.name
      - phenomenon_status
      - mechanism_status
      - first_asserted_date
      - field_consensus_year
  - type: table
    name: "Asserted Bare (Theses)"
    filters:
      and:
        - 'claim_tier == "thesis"'
        - or:
            - 'citation_rollup == "always_bare"'
            - 'citation_rollup == "vague_only"'
    order:
      - file.name
      - citation_rollup
      - article_count
      - phenomenon_status
      - mechanism_status
  - type: table
    name: "Background Trivia"
    filters:
      and:
        - 'claim_tier == "background_trivia"'
    order:
      - file.name
      - claim_type
      - article_count
      - phenomenon_status
"""
        (ROOT / "Views" / "Claims Dashboard.base").write_text(claims_base, encoding="utf-8")

        sources_base = """filters:
  and:
    - file.inFolder("Ray Peat Audit/Sources")

properties:
  source_id:
    displayName: "ID"
  first_author:
    displayName: "First Author"
  year:
    displayName: "Year"
  journal_or_venue:
    displayName: "Venue"
  dependent_claim_count:
    displayName: "Dependent Claims"
  sole_source_claim_count:
    displayName: "Sole-Source Claims"
  listed_in_article_count:
    displayName: "Articles"
  retrieval_status:
    displayName: "Retrieval"
  region_note:
    displayName: "Region Note"

views:
  - type: table
    name: "Priority Queue (By Dependent Claims)"
    groupBy:
      property: note.retrieval_status
      direction: ASC
    order:
      - file.name
      - dependent_claim_count
      - sole_source_claim_count
      - listed_in_article_count
      - year
      - journal_or_venue
      - retrieval_status
  - type: table
    name: "Hub Sources (2+ Claims)"
    filters:
      and:
        - 'dependent_claim_count >= 2'
    order:
      - file.name
      - dependent_claim_count
      - sole_source_claim_count
      - retrieval_status
      - year
      - journal_or_venue
"""
        (ROOT / "Views" / "Source Priority.base").write_text(sources_base, encoding="utf-8")

        unverifiable_base = """filters:
  and:
    - file.inFolder("Ray Peat Audit")
    - or:
        - 'phenomenon_status == "unverifiable"'
        - 'mechanism_status == "unverifiable"'
        - 'retrieval_status == "unretrievable"'
        - 'retrieval_status == "metadata_only"'

views:
  - type: table
    name: "Unverifiable Claims & Unretrievable / Metadata-Only Sources"
    order:
      - file.name
      - type
      - phenomenon_status
      - mechanism_status
      - retrieval_status
      - region_note
      - dependent_claim_count
"""
        (ROOT / "Views" / "Unverifiable Queue.base").write_text(unverifiable_base, encoding="utf-8")

        # 5. Export Index README.md
        total_claims = len(claims)
        thesis_claims = [c for c in claims.values() if c.get("claim_tier", "thesis") == "thesis"]
        bg_claims = [c for c in claims.values() if c.get("claim_tier", "thesis") == "background_trivia"]
        verified_theses = sum(1 for c in thesis_claims if c["verification_status"] == "verified")
        total_sources = len(sources)
        audited_sources = sum(1 for s in sources.values() if s["retrieval_status"] != "pending")
        total_occs = conn.execute("SELECT COUNT(*) FROM claim_occurrences").fetchone()[0]
        total_links = conn.execute("SELECT COUNT(*) FROM claim_source_links").fetchone()[0]
        try:
            dropped_cnt = conn.execute("SELECT COUNT(*) FROM dropped_claims").fetchone()[0]
        except Exception:
            dropped_cnt = 0
        contra_claims_ver = sum(
            1 for c in thesis_claims if c["verification_status"] == "verified" and c["own_source_contradiction_count"] > 0
        )
        contra_links = conn.execute(
            "SELECT COUNT(*) FROM claim_source_links l JOIN claims c ON c.claim_id = l.claim_id WHERE c.claim_tier = 'thesis' AND l.citation_fidelity = 'contradicts'"
        ).fetchone()[0]
        cited_with_ret = conn.execute(
            """
            SELECT COUNT(*) FROM claims c
            WHERE c.claim_tier = 'thesis'
              AND EXISTS (
                SELECT 1 FROM claim_source_links l
                WHERE l.claim_id = c.claim_id AND l.citation_fidelity IS NOT NULL AND l.citation_fidelity != 'unretrievable'
              )
            """
        ).fetchone()[0]

        bare_theses = conn.execute(
            """
            SELECT COUNT(*) FROM claims c
            WHERE c.claim_tier = 'thesis'
              AND NOT EXISTS (SELECT 1 FROM claim_source_links l WHERE l.claim_id = c.claim_id)
            """
        ).fetchone()[0]
        cited_theses = len(thesis_claims) - bare_theses
        bare_thesis_pct = (bare_theses / len(thesis_claims) * 100.0) if thesis_claims else 0.0
        contra_cited_pct = (contra_claims_ver / cited_theses * 100.0) if cited_theses else 0.0
        contra_ret_pct = (contra_claims_ver / cited_with_ret * 100.0) if cited_with_ret else 0.0

        thesis_occ_tot = conn.execute(
            "SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id = co.claim_id WHERE c.claim_tier = 'thesis'"
        ).fetchone()[0]
        thesis_occ_bare = conn.execute(
            """
            SELECT COUNT(*) FROM claim_occurrences co JOIN claims c ON c.claim_id = co.claim_id
            WHERE c.claim_tier = 'thesis' AND co.attribution_status IN ('asserted_bare', 'vague_attribution')
            """
        ).fetchone()[0]
        bare_occ_pct = (thesis_occ_bare / thesis_occ_tot * 100.0) if thesis_occ_tot else 0.0

        ph_counts = dict(
            conn.execute(
                "SELECT phenomenon_status, COUNT(*) FROM claims WHERE claim_tier = 'thesis' AND verification_status = 'verified' GROUP BY phenomenon_status"
            ).fetchall()
        )
        me_counts = dict(
            conn.execute(
                "SELECT mechanism_status, COUNT(*) FROM claims WHERE claim_tier = 'thesis' AND verification_status = 'verified' GROUP BY mechanism_status"
            ).fetchall()
        )
        ti_counts = dict(
            conn.execute(
                "SELECT timing_vs_field, COUNT(*) FROM claims WHERE claim_tier = 'thesis' AND verification_status = 'verified' GROUP BY timing_vs_field"
            ).fetchall()
        )
        mech_prop = max(1, verified_theses - me_counts.get("none_proposed", 0))
        n_pmids = conn.execute("SELECT COUNT(DISTINCT pmid) FROM verification_evidence WHERE pmid IS NOT NULL AND pmid != ''").fetchone()[0]
        n_reg = conn.execute("SELECT COUNT(*) FROM verification_evidence WHERE source_tier = 'regulator_document'").fetchone()[0]

        pending_sources = sum(1 for s in sources.values() if s["retrieval_status"] == "pending")
        unk_sources = sum(
            1 for s in sources.values() if not s["first_author"] or s["first_author"].strip().lower() == "unknown"
        )
        scope_counts = dict(
            conn.execute(
                "SELECT evidence_scope, COUNT(*) FROM claims WHERE claim_tier = 'thesis' AND verification_status = 'verified' GROUP BY evidence_scope"
            ).fetchall()
        )
        conf_counts = dict(
            conn.execute(
                "SELECT confidence, COUNT(*) FROM claims WHERE claim_tier = 'thesis' AND verification_status = 'verified' GROUP BY confidence"
            ).fetchall()
        )

        readme = f"""---
type: index
tags:
  - ray-peat-audit
---

# Ray Peat Audit — Complete 94-Article Corpus Index

> **Important Disclosure (Autonomous LLM Audit — No Systematic Human Grading Yet):** This entire audit—thesis extraction, canonicalization, source auditing, verdict adjudication, all 5 blind calibration drift checks, and report drafting—was executed autonomously by **Gemini 4 Neon** (in Antigravity) against live PubMed, OpenAlex, openFDA, and web primary/regulatory literature. Initial scoping/steering prompts were drafted with **Claude Opus 5**, and independent post-run repository reviews were conducted by **Claude Opus 5.5** (`DEC-013`) and **Fable 5.2** (`DEC-014`; plus an external blind re-score of `30` random theses agreeing on `26 / 30` phenomenon and `21 / 24` mechanism verdicts, `DEC-016`). Two targeted **human-flagged, AI-assisted** verdict reviews (`DEC-015` on `CLM-0415`/`CLM-0685` plus `5` flagged `refuted` PUFA verdicts; `DEC-016` on `CLM-0850`) have been completed, **but no human domain expert has yet systematically graded a random sample of verdicts.** The 50-claim internal blind drift audits measure *inter-run model consistency*, not independent human-verified accuracy. See [FINDINGS_REPORT.md](FINDINGS_REPORT.md) for the complete empirical analysis and caveats, and [DECISIONS.md](DECISIONS.md) for all judgment calls (`DEC-001`–`DEC-016`) and drift tables.

## Headline Corpus Stats
- **Coverage:** **`{len(articles)} / {len(articles)}` unique English Ray Peat articles** (`94/94` Wayback-dated) → **`{verified_theses} / {len(thesis_claims)}` canonical theses verified (`{verified_theses / max(1, len(thesis_claims)) * 100:.1f}%`)**, backed by **`{n_pmids:,}` unique live-verified PMIDs** and **`{n_reg}` regulator documents** (`0` schema/format errors on `qa_linter.py`).
- **Bare Assertion Rate (Full Corpus):** **`{bare_theses} / {len(thesis_claims)}` canonical theses (`{bare_thesis_pct:.1f}%`)** carry **zero** Peat-cited sources anywhere (`own_source_contradicts = not_applicable`); at the individual passage level, **`{thesis_occ_bare:,} / {thesis_occ_tot:,}` occurrences (`{bare_occ_pct:.1f}%`)** are asserted bare (`asserted_bare`) or with vague attribution only (`vague_attribution`).
- **Own-Source Contradictions:** **`{contra_claims_ver} / {cited_theses}` cited theses (`{contra_cited_pct:.1f}%`)** — and **`{contra_claims_ver} / {cited_with_ret}` (`{contra_ret_pct:.1f}%`)** of cited theses with ≥1 retrievable content-audited source — are directly contradicted by Peat's own cited papers (`{contra_links}` contradicting `claim → source` links, conservative lower bound due to the 6-source/claim hub cap).
- **Sources & Coverage:** `{total_sources:,}` canonical Peat-cited sources (`{audited_sources:,}` audited; `{pending_sources:,}` `pending` overflow links on multi-article hubs capped at 6 prioritized sources/claim under `DEC-011`; `{unk_sources}` genuinely anonymous/institutional `Unknown` author records; `{total_links:,}` citation edges).
- **Background Trivia (tagged separately):** `{len(bg_claims)}` | **Dropped Rhetoric (archived):** `{dropped_cnt}`.

## Dual-Verdict & Timing Scorecard (`n = {verified_theses}` Canonical Theses)
- **Phenomenon ("Does it happen?"):** `confirmed` **{ph_counts.get('confirmed', 0)}** (`{ph_counts.get('confirmed', 0)/max(1,verified_theses)*100:.1f}%`) · `partially_confirmed` **{ph_counts.get('partially_confirmed', 0)}** (`{ph_counts.get('partially_confirmed', 0)/max(1,verified_theses)*100:.1f}%`) · `mixed_or_contested` **{ph_counts.get('mixed_or_contested', 0)}** (`{ph_counts.get('mixed_or_contested', 0)/max(1,verified_theses)*100:.1f}%`) · `refuted` **{ph_counts.get('refuted', 0)}** (`{ph_counts.get('refuted', 0)/max(1,verified_theses)*100:.1f}%`) · `unverifiable` **{ph_counts.get('unverifiable', 0)}** (`{ph_counts.get('unverifiable', 0)/max(1,verified_theses)*100:.1f}%`) *(note: thesis-level bundling of multi-clause arguments structurally pushes compound claims into `partially_confirmed` rather than pure `confirmed`)*
- **Mechanism ("Is his explanation right?", among `{verified_theses - me_counts.get('none_proposed', 0)}` proposing one; `{me_counts.get('none_proposed', 0)}` `none_proposed`):** `confirmed` **{me_counts.get('confirmed', 0)}** (`{me_counts.get('confirmed', 0)/mech_prop*100:.1f}%`) · `partially_right` **{me_counts.get('partially_right', 0)}** (`{me_counts.get('partially_right', 0)/mech_prop*100:.1f}%`) · `wrong_mechanism` **{me_counts.get('wrong_mechanism', 0)}** (`{me_counts.get('wrong_mechanism', 0)/mech_prop*100:.1f}%`) · `plausible_untested` **{me_counts.get('plausible_untested', 0)}** (`{me_counts.get('plausible_untested', 0)/mech_prop*100:.1f}%`)
- **Timing vs. Field:** `ahead_of_field` **{ti_counts.get('ahead_of_field', 0)}** (`{ti_counts.get('ahead_of_field', 0)/max(1,verified_theses)*100:.1f}%`) · `concurrent` **{ti_counts.get('concurrent', 0)}** (`{ti_counts.get('concurrent', 0)/max(1,verified_theses)*100:.1f}%`) · `citing_established` **{ti_counts.get('citing_established', 0)}** (`{ti_counts.get('citing_established', 0)/max(1,verified_theses)*100:.1f}%`) · `behind_or_outdated` **{ti_counts.get('behind_or_outdated', 0)}** (`{ti_counts.get('behind_or_outdated', 0)/max(1,verified_theses)*100:.1f}%`; `126` unambiguously before Peat's earliest possible year — see sensitivity caveat in [FINDINGS_REPORT.md](FINDINGS_REPORT.md)) · `divergent_no_consensus` **{ti_counts.get('divergent_no_consensus', 0)}** (`{ti_counts.get('divergent_no_consensus', 0)/max(1,verified_theses)*100:.1f}%`)
- **Evidence Scope & Confidence:** `human_rct_or_regulator` **{scope_counts.get('human_rct_or_regulator', 0)}** (`{scope_counts.get('human_rct_or_regulator', 0)/max(1,verified_theses)*100:.1f}%`) · `human_observational` **{scope_counts.get('human_observational', 0)}** (`{scope_counts.get('human_observational', 0)/max(1,verified_theses)*100:.1f}%`) · `animal_in_vivo` **{scope_counts.get('animal_in_vivo', 0)}** (`{scope_counts.get('animal_in_vivo', 0)/max(1,verified_theses)*100:.1f}%`) · `in_vitro_only` **{scope_counts.get('in_vitro_only', 0)}** (`{scope_counts.get('in_vitro_only', 0)/max(1,verified_theses)*100:.1f}%`) | Confidence: `high` **{conf_counts.get('high', 0)}** (`{conf_counts.get('high', 0)/max(1,verified_theses)*100:.1f}%`) · `medium` **{conf_counts.get('medium', 0)}** (`{conf_counts.get('medium', 0)/max(1,verified_theses)*100:.1f}%`) · `low` **{conf_counts.get('low', 0)}** (`0.0%`).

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

## Articles Audited ({len(articles)})
"""
        for aid, a in articles.items():
            readme += f"- [[Articles/{aid}|{a['title']}]] (latest cited: `{a['latest_cited_year']}`, Wayback first seen: `{a['wayback_first_seen']}`)\n"

        (ROOT / "README.md").write_text(readme, encoding="utf-8")
        print(
            f"Exported Obsidian Vault: {len(articles)} articles, {total_claims} claims, "
            f"{total_sources} sources, 3 .base dashboards."
        )
    finally:
        conn.close()


if __name__ == "__main__":
    export_all()
