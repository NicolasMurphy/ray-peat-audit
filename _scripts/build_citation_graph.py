from __future__ import annotations

import collections
import json
import pathlib
import re
from typing import Any

from export_obsidian import export_all
from init_db import ROOT, get_conn

# Verified article date intervals: (lower_bound_str, upper_bound_wayback_str, copyright_year, provenance_note)
ARTICLE_DATE_PROVENANCE: dict[str, dict[str, Any]] = {
    "tryptophan-serotonin-aging": {
        "sort_key": "2006-07-16",
        "display_date": "2001–2006",
        "precision": "date_range",
        "provenance": "Latest cited ref Oct 2001 (hard floor); Wayback first capture 2006-07-16 & ©2006 (hard ceiling).",
    },
    "serotonin-depression-aggression": {
        "sort_key": "2012-06-13",
        "display_date": "2000–2012",
        "precision": "date_range",
        "provenance": "Cites Boston Globe May 2000 & FDA Sarafem approval Jul 2000 (hard floor, likely ~2000 newsletter); posted ©2012, Wayback first capture 2012-06-13 (hard web ceiling).",
    },
    "serotonin-disease-aging-inflammation": {
        "sort_key": "2015-10-17",
        "display_date": "2011–2015",
        "precision": "date_range",
        "provenance": "Latest cited ref Mar 2011 (hard floor); posted ©2015, Wayback first capture 2015-10-17 (hard ceiling).",
    },
}

# Normalize inline-only citations into clean canonical descriptors (deduplicating aliases)
INLINE_SOURCE_CATALOG: dict[str, dict[str, Any]] = {
    "The Boston Globe (2000)": {
        "canonical_citation": "The Boston Globe (2000). Report on Eli Lilly Prozac clinical trial data, German BGA refusal, and Dr. David Healy.",
        "first_author": "Boston Globe",
        "year": 2000,
        "title": "Report on Eli Lilly Prozac clinical trial data, German BGA refusal, and Dr. David Healy",
        "journal_or_venue": "The Boston Globe",
        "source_type": "news_or_press",
    },
    "Dr. David Healy (quoted in The Boston Globe, 2000)": {
        "alias_of": "The Boston Globe (2000)",
    },
    "Eli Lilly studies (cited via German BGA in The Boston Globe, 2000)": {
        "alias_of": "The Boston Globe (2000)",
    },
    "Chase, et al., 1976": {
        "canonical_citation": "Chase et al. (1976). Serotonergic dysfunction / CSF 5-HIAA in Parkinson's disease (cited inline).",
        "first_author": "Chase",
        "year": 1976,
        "title": "Serotonin metabolism in Parkinson's disease (inline citation: Chase et al., 1976)",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Kish, et al., 1987": {
        "canonical_citation": "Kish et al. (1987). Brain serotonin in neurological disease (inline citation).",
        "first_author": "Kish",
        "year": 1987,
        "title": "Brain serotonin in neurological disease (inline citation: Kish et al., 1987)",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Agnoli, et al., 1977": {
        "canonical_citation": "Agnoli et al. (1977). Serotonin and Parkinson's/extrapyramidal symptoms (inline citation).",
        "first_author": "Agnoli",
        "year": 1977,
        "title": "Serotonin and extrapyramidal/neurological function (inline citation: Agnoli et al., 1977)",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Wu, et al., 2000": {
        "canonical_citation": "Wu et al. (2000). Brain energy metabolism / serotonin (inline citation).",
        "first_author": "Wu",
        "year": 2000,
        "title": "Inline citation: Wu et al., 2000",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Bennett & Whitney, 1966": {
        "canonical_citation": "Bennett & Whitney (1966). Serotonin / gut motility (inline citation).",
        "first_author": "Bennett",
        "year": 1966,
        "title": "Inline citation: Bennett & Whitney, 1966",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Russo, et al., 2004": {
        "canonical_citation": "Russo et al. (2004). Serotonin and intestinal/carcinoid physiology (inline citation).",
        "first_author": "Russo",
        "year": 2004,
        "title": "Inline citation: Russo et al., 2004",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "George, et al., 2005": {
        "canonical_citation": "George et al. (2005). Serotonin and behavior/aggression/stress (inline citation).",
        "first_author": "George",
        "year": 2005,
        "title": "Inline citation: George et al., 2005",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Erspamer (Renic. sc. farmital. 1, 1, 1954)": {
        "canonical_citation": "Erspamer V (1954). Pharmacology of indolealkylamines / enteramine. Rendiconti Scientifici Farmitalia 1:1.",
        "first_author": "Erspamer",
        "year": 1954,
        "title": "Il sistema cellulare enterocromaffine e l'enteramina (5-idrossitriptamina)",
        "journal_or_venue": "Rendiconti Scientifici Farmitalia",
        "source_type": "journal_article",
    },
    "Vittorio Erspamer (1930s)": {
        "canonical_citation": "Erspamer V (1937). Discovery of enteramine in enterochromaffin cells of the gut.",
        "first_author": "Erspamer",
        "year": 1937,
        "title": "Discovery and isolation of enteramine in gut enterochromaffin cells (1930s)",
        "journal_or_venue": "Historical physiological literature",
        "source_type": "journal_article",
    },
    "Woolley and Shaw (Rockefeller Institute)": {
        "canonical_citation": "Woolley DW & Shaw E (1954). A biochemical and pharmacological suggestion about certain mental disorders. PNAS / Science.",
        "first_author": "Woolley",
        "year": 1954,
        "title": "A biochemical and pharmacological suggestion about certain mental disorders",
        "journal_or_venue": "Proc Natl Acad Sci U S A",
        "source_type": "journal_article",
    },
    "Ashley and Curzon, 1981": {
        "canonical_citation": "Ashley DV & Curzon G (1981). Effects of long-term low dietary tryptophan intake on determinants of 5-hydroxytryptamine metabolism in rat brain. J Neurochem.",
        "first_author": "Ashley",
        "year": 1981,
        "title": "Effects of long-term low dietary tryptophan intake on determinants of 5-hydroxytryptamine metabolism in the brains of young rats",
        "journal_or_venue": "Journal of Neurochemistry",
        "source_type": "journal_article",
    },
    "Narukami, et al., 1991": {
        "canonical_citation": "Narukami et al. (1991). Serotonin-induced experimental myopathy / muscular dystrophy (inline citation).",
        "first_author": "Narukami",
        "year": 1991,
        "title": "Inline citation: Narukami et al., 1991 (serotonin and muscular dystrophy/myopathy)",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Sapolsky and Donnelly, 1985": {
        "canonical_citation": "Sapolsky RM & Donnelly TM (1985). Vulnerability to stress-induced tumor growth increases with age in rats: role of glucocorticoids. Endocrinology.",
        "first_author": "Sapolsky",
        "year": 1985,
        "title": "Vulnerability to stress-induced tumor growth increases with age in rats: role of glucocorticoids",
        "journal_or_venue": "Endocrinology",
        "source_type": "journal_article",
    },
    "Segall and Timiras, 1975": {
        "canonical_citation": "Segall PE & Timiras PS (1975). Age-related changes in thermoregulatory capacity of tryptophan-deficient rats. Fed Proc.",
        "first_author": "Segall",
        "year": 1975,
        "title": "Age-related changes in thermoregulatory capacity of tryptophan-deficient rats",
        "journal_or_venue": "Federation Proceedings",
        "source_type": "journal_article",
    },
    "Henley, et al., 1998": {
        "canonical_citation": "Henley WN et al. (1998). Hypothyroidism and central serotonergic activity (inline citation).",
        "first_author": "Henley",
        "year": 1998,
        "title": "Hypothyroidism and serotonergic activity (inline citation: Henley et al., 1998)",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "Albert Szent-Györgyi": {
        "canonical_citation": "Szent-Györgyi A (1960s). Electronic biology / charge-transfer complexes of indoleamines and LSD (inline mention).",
        "first_author": "Szent-Györgyi",
        "year": 1960,
        "title": "Introduction to a Submolecular Biology / electronic charge-transfer studies of serotonin and LSD",
        "journal_or_venue": "Academic Press",
        "source_type": "book",
    },
    "R.L. Veech": {
        "canonical_citation": "Veech RL. Redox state and bioenergetics (inline mention).",
        "first_author": "Veech",
        "year": None,
        "title": "Cellular redox state and bioenergetic metabolism (inline mention)",
        "journal_or_venue": None,
        "source_type": "other",
    },
    "Montanari and Tonini": {
        "canonical_citation": "Montanari & Tonini (1950s). Early clinical/experimental study of serotonin/LSD (inline mention).",
        "first_author": "Montanari",
        "year": 1955,
        "title": "Inline citation: Montanari and Tonini",
        "journal_or_venue": None,
        "source_type": "journal_article",
    },
    "the Pullmans": {
        "canonical_citation": "Pullman B & Pullman A (1963). Quantum Biochemistry (electron donor properties of indoles/LSD).",
        "first_author": "Pullman",
        "year": 1963,
        "title": "Quantum Biochemistry",
        "journal_or_venue": "Interscience Publishers",
        "source_type": "book",
    },
}


def compute_citation_rollup(statuses: list[str]) -> str:
    s = set(statuses)
    if not s:
        return "always_bare"
    if s == {"explicitly_cited"}:
        return "always_cited"
    if s == {"bibliography_inferred"}:
        return "inferred_only"
    if s == {"vague_attribution"}:
        return "vague_only"
    if s == {"asserted_bare"}:
        return "always_bare"
    if s <= {"explicitly_cited", "bibliography_inferred"}:
        return "mixed"
    if s <= {"vague_attribution", "asserted_bare"}:
        return "vague_only" if "vague_attribution" in s else "always_bare"
    return "mixed"


def compute_claim_date(article_ids: set[str]) -> tuple[str, str, str]:
    infos = [ARTICLE_DATE_PROVENANCE[a] for a in article_ids if a in ARTICLE_DATE_PROVENANCE]
    if not infos:
        return "indeterminate", "indeterminate", "No article date provenance found."
    # Sort by earliest verified Wayback upper bound, but note if SDA (2000-2012) has an earlier lower bound!
    infos_sorted = sorted(infos, key=lambda x: x["sort_key"])
    earliest = infos_sorted[0]
    if len(article_ids) == 1:
        return earliest["display_date"], earliest["precision"], earliest["provenance"]
    # Multi-article claim: combine clearest earliest bound across asserting articles
    # If SDA (floor Jul 2000) + TSA (ceiling Jul 2006), earliest verified web ceiling is 2006-07-16 while SDA floor is Jul 2000
    art_list = sorted(article_ids)
    if "serotonin-depression-aggression" in article_ids and "tryptophan-serotonin-aging" in article_ids:
        return (
            "2000–2006",
            "date_range",
            "Asserted in both serotonin-depression-aggression (floor Jul 2000, web 2012-06-13) and tryptophan-serotonin-aging (floor Oct 2001, Wayback verified 2006-07-16).",
        )
    if "tryptophan-serotonin-aging" in article_ids:
        return (
            "2001–2006",
            "date_range",
            f"Earliest verified in tryptophan-serotonin-aging (floor Oct 2001, Wayback 2006-07-16); repeated in {', '.join(a for a in art_list if a != 'tryptophan-serotonin-aging')}.",
        )
    if "serotonin-depression-aggression" in article_ids:
        return (
            "2000–2012",
            "date_range",
            f"Earliest in serotonin-depression-aggression (floor Jul 2000, Wayback 2012-06-13); repeated in {', '.join(a for a in art_list if a != 'serotonin-depression-aggression')}.",
        )
    return earliest["display_date"], earliest["precision"], earliest["provenance"]


def build_graph() -> None:
    sdir = ROOT / "_data" / "staging"
    canon_path = sdir / "canonical_claims.json"
    if not canon_path.exists():
        raise FileNotFoundError(f"Missing {canon_path}")

    canon_data = json.loads(canon_path.read_text(encoding="utf-8"))

    # Load all raw extracted occurrences keyed by local_id
    raw_by_id: dict[str, dict[str, Any]] = {}
    for p in sorted(sdir.glob("extract_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        aid = d["article_id"]
        for c in d["claims"]:
            c["_article_id"] = aid
            raw_by_id[c["local_id"]] = c

    conn = get_conn()
    try:
        # Clear previous claim/graph tables cleanly (keep articles, article_references, and resolved sources!)
        conn.execute("DELETE FROM verification_evidence")
        conn.execute("DELETE FROM search_logs WHERE target_type = 'claim'")
        conn.execute("DELETE FROM claim_relations")
        conn.execute("DELETE FROM claim_source_links")
        conn.execute("DELETE FROM claim_occurrences")
        conn.execute("DELETE FROM claims")

        # Map (article_id, ref_index) -> canonical_source_id
        ref_to_src: dict[tuple[str, int], str] = {}
        for r in conn.execute("SELECT article_id, ref_index, canonical_source_id FROM article_references").fetchall():
            if r["canonical_source_id"]:
                ref_to_src[(r["article_id"], r["ref_index"])] = r["canonical_source_id"]

        # Create/lookup SRC-* entries for inline-only citations + 2 embedded sub-citations (McCullough 1965 & Ruegg 1997)
        existing_sids = [r[0] for r in conn.execute("SELECT source_id FROM sources").fetchall()]
        next_src_num = max((int(s.split("-")[1]) for s in existing_sids if re.match(r"SRC-\d+", s)), default=0) + 1

        # Index existing sources by canonical_citation to stay idempotent
        by_canon_cite = {
            r["canonical_citation"]: r["source_id"]
            for r in conn.execute("SELECT source_id, canonical_citation FROM sources").fetchall()
        }

        def ensure_extra_source(spec: dict[str, Any]) -> str:
            nonlocal next_src_num
            cc = spec["canonical_citation"]
            if cc in by_canon_cite:
                return by_canon_cite[cc]
            sid = f"SRC-{next_src_num:04d}"
            next_src_num += 1
            conn.execute(
                """
                INSERT INTO sources (
                    source_id, canonical_citation, first_author, authors, year, title,
                    journal_or_venue, source_type, resolution_method, retrieval_status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'inline_extracted', 'pending')
                """,
                (
                    sid,
                    cc,
                    spec.get("first_author", "Unknown"),
                    spec.get("first_author", "Unknown"),
                    spec.get("year"),
                    spec.get("title"),
                    spec.get("journal_or_venue"),
                    spec.get("source_type", "journal_article"),
                ),
            )
            by_canon_cite[cc] = sid
            return sid

        inline_sid_map: dict[str, str] = {}
        for key, spec in INLINE_SOURCE_CATALOG.items():
            if "alias_of" in spec:
                continue
            inline_sid_map[key] = ensure_extra_source(spec)
        for key, spec in INLINE_SOURCE_CATALOG.items():
            if "alias_of" in spec:
                inline_sid_map[key] = inline_sid_map[spec["alias_of"]]

        # Also add the 2 split embedded citations from SDAI refs 47 and 59 cleanly
        mccullough_sid = ensure_extra_source(
            {
                "canonical_citation": "McCullough & Myers (1965). Serotonin / hypothermia or metabolic action (in Garattini, Adv in Pharmacol 6:131-2).",
                "first_author": "McCullough",
                "year": 1965,
                "title": "Cited in Garattini, Advances in Pharmacology 6, pp. 131-2 (embedded in SDAI ref #47)",
                "journal_or_venue": "Advances in Pharmacology",
                "source_type": "book",
            }
        )
        ruegg_sid = ensure_extra_source(
            {
                "canonical_citation": "Ruegg RG et al. (1997). Clomipramine challenge responses covary with Tridimensional Personality Questionnaire scores in healthy subjects. Biol Psychiatry 42:1123-1129.",
                "first_author": "Ruegg",
                "year": 1997,
                "title": "Clomipramine challenge responses covary with Tridimensional Personality Questionnaire scores in healthy subjects",
                "journal_or_venue": "Biological Psychiatry",
                "source_type": "journal_article",
            }
        )

        # Insert canonical claims, occurrences, and claim_source_links
        seen_local_ids: set[str] = set()
        link_count = 0
        for clm in canon_data["canonical_claims"]:
            cid = clm["claim_id"]
            members = clm["member_local_ids"]
            member_objs = [raw_by_id[lid] for lid in members]
            for lid in members:
                if lid in seen_local_ids:
                    raise ValueError(f"Duplicate local_id {lid} in canonical_claims.json")
                seen_local_ids.add(lid)

            art_ids = {m["_article_id"] for m in member_objs}
            rollup = compute_citation_rollup([m["attribution_status"] for m in member_objs])
            first_date, date_prec, date_prov = compute_claim_date(art_ids)

            conn.execute(
                """
                INSERT INTO claims (
                    claim_id, slug, canonical_statement, claim_type,
                    subject_entity, object_entity, biological_context,
                    proposed_mechanism, citation_rollup,
                    first_asserted_date, date_precision, date_provenance,
                    verification_status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'unverified')
                """,
                (
                    cid,
                    clm["slug"],
                    clm["canonical_statement"],
                    clm["claim_type"],
                    clm.get("subject_entity"),
                    clm.get("object_entity"),
                    clm.get("biological_context"),
                    clm.get("proposed_mechanism"),
                    rollup,
                    first_date,
                    date_prec,
                    date_prov,
                ),
            )

            for m in member_objs:
                aid = m["_article_id"]
                wb_date = ARTICLE_DATE_PROVENANCE.get(aid, {}).get("sort_key")
                cur = conn.execute(
                    """
                    INSERT INTO claim_occurrences (
                        claim_id, article_id, paragraph_index, verbatim_quote,
                        local_proposed_mechanism, attribution_status, attribution_note,
                        wayback_earliest_seen, merge_rationale
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cid,
                        aid,
                        m["paragraph_index"],
                        m["verbatim_quote"],
                        m.get("proposed_mechanism"),
                        m["attribution_status"],
                        m.get("attribution_note"),
                        wb_date,
                        clm.get("merge_rationale"),
                    ),
                )
                occ_id = cur.lastrowid

                # Create citation graph edges for bottom bibliography matches
                attr_type = "explicitly_cited" if m["attribution_status"] == "explicitly_cited" else "bibliography_inferred"
                for ridx in m.get("matched_ref_indices") or []:
                    # Handle the two embedded split citations cleanly
                    if aid == "serotonin-disease-aging-inflammation" and ridx == 47 and "McCullough" in (m.get("verbatim_quote", "") + " " + (m.get("attribution_note") or "")):
                        sid = mccullough_sid
                    elif aid == "serotonin-disease-aging-inflammation" and ridx == 59 and "Ruegg" in (m.get("verbatim_quote", "") + " " + (m.get("attribution_note") or "")):
                        sid = ruegg_sid
                    else:
                        sid = ref_to_src.get((aid, ridx))
                    if not sid:
                        continue
                    conn.execute(
                        """
                        INSERT INTO claim_source_links (claim_id, source_id, article_id, occurrence_id, attribution_type)
                        VALUES (?, ?, ?, ?, ?)
                        ON CONFLICT(claim_id, source_id, article_id) DO UPDATE SET
                            attribution_type = CASE
                                WHEN claim_source_links.attribution_type = 'explicitly_cited' OR excluded.attribution_type = 'explicitly_cited'
                                THEN 'explicitly_cited' ELSE 'bibliography_inferred' END
                        """,
                        (cid, sid, aid, occ_id, attr_type),
                    )
                    link_count += 1

                # Create citation graph edges for scholarly inline-only citations
                for ic in m.get("inline_only_citations") or []:
                    sid = inline_sid_map.get(ic)
                    if not sid:
                        continue
                    conn.execute(
                        """
                        INSERT INTO claim_source_links (claim_id, source_id, article_id, occurrence_id, attribution_type)
                        VALUES (?, ?, ?, ?, 'explicitly_cited')
                        ON CONFLICT(claim_id, source_id, article_id) DO UPDATE SET attribution_type = 'explicitly_cited'
                        """,
                        (cid, sid, aid, occ_id),
                    )
                    link_count += 1

        if seen_local_ids != set(raw_by_id.keys()):
            missing = set(raw_by_id.keys()) - seen_local_ids
            extra = seen_local_ids - set(raw_by_id.keys())
            raise ValueError(f"Partition mismatch! missing={len(missing)} {sorted(missing)[:5]}, extra={len(extra)}")

        # Insert inter-claim relations (canonicalized + deduped)
        rel_cnt = 0
        for rel in canon_data.get("relations") or []:
            f_id, t_id, rtype = rel["from_claim_id"], rel["to_claim_id"], rel["relation_type"]
            if f_id == t_id:
                continue
            conn.execute(
                """
                INSERT OR IGNORE INTO claim_relations (from_claim_id, to_claim_id, relation_type, note)
                VALUES (?, ?, ?, ?)
                """,
                (f_id, t_id, rtype, rel.get("note")),
            )
            rel_cnt += 1

        conn.execute("UPDATE articles SET extraction_status = 'canonicalized'")
        conn.commit()

        # Print comprehensive Phase 3 Citation Graph Checkpoint Stats!
        n_claims = conn.execute("SELECT COUNT(*) FROM claims").fetchone()[0]
        n_occs = conn.execute("SELECT COUNT(*) FROM claim_occurrences").fetchone()[0]
        n_multi_occ = conn.execute(
            "SELECT COUNT(*) FROM (SELECT claim_id FROM claim_occurrences GROUP BY claim_id HAVING COUNT(*) > 1)"
        ).fetchone()[0]
        n_cross_art = conn.execute(
            "SELECT COUNT(*) FROM (SELECT claim_id FROM claim_occurrences GROUP BY claim_id HAVING COUNT(DISTINCT article_id) > 1)"
        ).fetchone()[0]
        n_sources = conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0]
        n_linked_sources = conn.execute("SELECT COUNT(DISTINCT source_id) FROM claim_source_links").fetchone()[0]
        n_edges = conn.execute("SELECT COUNT(*) FROM claim_source_links").fetchone()[0]
        n_bare = conn.execute("SELECT COUNT(*) FROM v_bare_claim_queue").fetchone()[0]

        print("=" * 72)
        print("PHASE 3 CITATION GRAPH FROZEN (ZERO VERIFICATIONS RUN YET)")
        print("=" * 72)
        print(f"Raw claim occurrences collapsed : {n_occs} -> {n_claims} canonical claims ({n_multi_occ} multi-occurrence, {n_cross_art} cross-article)")
        print(f"Canonical sources (SRC-*)       : {n_sources} total ({n_linked_sources} linked to >=1 claim; {n_edges} claim->source edges)")
        print(f"Inter-claim argument relations  : {rel_cnt}")
        print(f"Bare/vague claims (0 sources)   : {n_bare} / {n_claims}")
        print("\nCitation rollup breakdown:")
        for row in conn.execute("SELECT citation_rollup, COUNT(*) c FROM claims GROUP BY citation_rollup ORDER BY c DESC"):
            print(f"  {row[0]:20s}: {row[1]}")

        print("\nTop 20 Hub Sources in Verification Priority Queue:")
        for row in conn.execute("SELECT * FROM v_source_priority_queue WHERE dependent_claim_count > 0 LIMIT 20"):
            print(
                f"  {row['source_id']} | claims={row['dependent_claim_count']:2d} (sole={row['sole_source_claim_count']:2d}) "
                f"| arts={row['listed_in_article_count']} | {row['canonical_citation'][:85]}"
            )

        print("\nTop 15 Bare Claims (0 cited sources, ranked by article count + downstream centrality):")
        for row in conn.execute("SELECT * FROM v_bare_claim_queue LIMIT 15"):
            print(
                f"  {row['claim_id']} | arts={row['article_count']} | down={row['downstream_claim_count']} "
                f"| {row['citation_rollup']:11s} | {row['canonical_statement'][:80]}"
            )
    finally:
        conn.close()

    # Export Obsidian notes + .base dashboards immediately so the frozen citation graph is browsable!
    export_all()


if __name__ == "__main__":
    build_graph()
