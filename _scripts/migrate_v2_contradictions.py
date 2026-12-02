from __future__ import annotations

import json
import pathlib
from init_db import ROOT, get_conn

# Explicit, auditable Wave 1 backfill of Peat's own cited sources that DIRECTLY CONTRADICT the attached claim
# (distinct from 'extrapolates', where a study supports a narrower slice without directly negating the claim/mechanism).
CONTRADICTIONS: list[dict[str, str]] = [
    {
        "claim_id": "CLM-0001",
        "source_id": "SRC-0009",
        "contradiction_axis": "mechanism",
        "note": "Mahler & Humoller (1968): MAO blockade completely abolished respiratory/P:O inhibition and 3-indole-acetaldehyde reproduced it, directly contradicting Peat's direct intact-serotonin respiratory enzyme inhibition mechanism.",
    },
    {
        "claim_id": "CLM-0001",
        "source_id": "SRC-0079",
        "contradiction_axis": "mechanism",
        "note": "Medvedev & Gorkin (1991), explicitly cited inline by Peat for direct ETC enzyme inhibition, showed MAO inhibitors (clorgyline + deprenyl) completely prevented inhibition, proving MAO-generated reactive aldehyde mediation rather than direct inhibition by serotonin.",
    },
    {
        "claim_id": "CLM-0001",
        "source_id": "SRC-0008",
        "contradiction_axis": "both",
        "note": "Watanabe et al. (1969) showed serotonin-induced rat liver mitochondrial swelling REQUIRED active NAD-linked electron transport (prevented by rotenone, amytal, antimycin A, cyanide, and DNP) and prevented ascorbate lysis—directly contradicting inhibition of mitochondrial respiration.",
    },
    {
        "claim_id": "CLM-0114",
        "source_id": "SRC-0025",
        "contradiction_axis": "phenomenon",
        "note": "Ieni & Thurmond (1985), explicitly cited by Peat for elevated serotonin increasing aggressiveness, actually found that elevating serotonin with 5-HTP (100 mg/kg) INHIBITED maternal fighting (increasing attack latency and reducing attack frequency).",
    },
    # Also backfill already-audited Wave 1 hub source links on not-yet-verified claims:
    {
        "claim_id": "CLM-0004",
        "source_id": "SRC-0034",
        "contradiction_axis": "phenomenon",
        "note": "Bethea et al. (2000), explicitly cited by Peat to show progesterone counters estrogen-promoted serotonin, found the opposite for bioidentical progesterone: low-dose progesterone alone increased macaque dorsal raphe TPH protein 2-fold and adding progesterone to estradiol did not attenuate estradiol's 4- to 6-fold TPH increase.",
    },
    {
        "claim_id": "CLM-0252",
        "source_id": "SRC-0149",
        "contradiction_axis": "mechanism",
        "note": "Segall et al. (1978) found that caloric restriction delayed aging while INCREASING cerebral hemisphere serotonin—directly undermining Peat's purely low-serotonin mechanism for lifespan/aging delay.",
    },
]


def rollup_contradiction_status(axes: list[str], total_cited_sources: int, is_verified: bool) -> tuple[str, int]:
    real = [a for a in axes if a != "none"]
    if total_cited_sources == 0:
        return ("not_applicable" if is_verified else "not_applicable"), 0
    if not real:
        return ("no" if is_verified else "unverified"), 0
    s = set(real)
    if "both" in s or ("phenomenon" in s and "mechanism" in s):
        return "contradicts_both", len(real)
    if "phenomenon" in s:
        return "contradicts_phenomenon", len(real)
    return "contradicts_mechanism", len(real)


def migrate() -> None:
    conn = get_conn()
    try:
        conn.execute("PRAGMA foreign_keys = OFF;")

        # 1. Check & migrate claim_source_links to add 'contradicts' fidelity + contradiction_axis column
        cols_csl = {r[1] for r in conn.execute("PRAGMA table_info(claim_source_links)").fetchall()}
        if "contradiction_axis" not in cols_csl:
            conn.executescript(
                """
                CREATE TABLE claim_source_links_new (
                    link_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    claim_id TEXT NOT NULL REFERENCES claims(claim_id) ON DELETE CASCADE,
                    source_id TEXT NOT NULL REFERENCES sources(source_id) ON DELETE CASCADE,
                    article_id TEXT NOT NULL REFERENCES articles(article_id) ON DELETE CASCADE,
                    occurrence_id INTEGER REFERENCES claim_occurrences(occurrence_id) ON DELETE SET NULL,
                    attribution_type TEXT NOT NULL
                        CHECK(attribution_type IN ('explicitly_cited', 'bibliography_inferred')),
                    citation_fidelity TEXT
                        CHECK(citation_fidelity IN ('supports', 'extrapolates', 'contradicts', 'misrepresents', 'tangential', 'unretrievable')),
                    contradiction_axis TEXT NOT NULL DEFAULT 'none'
                        CHECK(contradiction_axis IN ('none', 'phenomenon', 'mechanism', 'both')),
                    fidelity_note TEXT,
                    UNIQUE(claim_id, source_id, article_id)
                );
                INSERT INTO claim_source_links_new
                    (link_id, claim_id, source_id, article_id, occurrence_id, attribution_type, citation_fidelity, contradiction_axis, fidelity_note)
                SELECT
                    link_id, claim_id, source_id, article_id, occurrence_id, attribution_type, citation_fidelity, 'none', fidelity_note
                FROM claim_source_links;
                DROP TABLE claim_source_links;
                ALTER TABLE claim_source_links_new RENAME TO claim_source_links;
                CREATE INDEX IF NOT EXISTS idx_csl_claim ON claim_source_links(claim_id);
                CREATE INDEX IF NOT EXISTS idx_csl_source ON claim_source_links(source_id);
                """
            )
            print("Migrated claim_source_links (added 'contradicts' fidelity + contradiction_axis).")

        # 2. Check & migrate claims table to add own_source_contradicts rollup columns
        cols_clm = {r[1] for r in conn.execute("PRAGMA table_info(claims)").fetchall()}
        if "own_source_contradicts" not in cols_clm:
            conn.execute(
                """
                ALTER TABLE claims ADD COLUMN own_source_contradicts TEXT NOT NULL DEFAULT 'unverified'
                    CHECK(own_source_contradicts IN ('unverified', 'not_applicable', 'no', 'contradicts_phenomenon', 'contradicts_mechanism', 'contradicts_both'))
                """
            )
            conn.execute("ALTER TABLE claims ADD COLUMN own_source_contradiction_count INTEGER NOT NULL DEFAULT 0")
            conn.execute("ALTER TABLE claims ADD COLUMN own_source_contradiction_note TEXT")
            print("Migrated claims (added own_source_contradicts, own_source_contradiction_count, own_source_contradiction_note).")

        # 3. Add corpus_saturation_log table for Adjustment 3 (10-article & 99-article collapse tracking)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS corpus_saturation_log (
                step_order INTEGER PRIMARY KEY,
                article_id TEXT NOT NULL UNIQUE REFERENCES articles(article_id) ON DELETE CASCADE,
                raw_occurrences INTEGER NOT NULL,
                distinct_claims INTEGER NOT NULL,
                new_claims INTEGER NOT NULL,
                duplicate_claims INTEGER NOT NULL,
                cumulative_claims INTEGER NOT NULL,
                article_collapse_rate REAL NOT NULL,
                recorded_at TEXT NOT NULL
            )
            """
        )

        # 4. Apply exact Wave 1 backfill on claim_source_links
        for item in CONTRADICTIONS:
            cur = conn.execute(
                """
                UPDATE claim_source_links
                SET citation_fidelity = 'contradicts',
                    contradiction_axis = ?
                WHERE claim_id = ? AND source_id = ?
                """,
                (item["contradiction_axis"], item["claim_id"], item["source_id"]),
            )
            print(
                f"  Backfilled link {item['claim_id']} <- {item['source_id']} "
                f"[contradicts/{item['contradiction_axis']}] (rows={cur.rowcount})"
            )

        # 5. Roll up own_source_contradicts across ALL claims in DB
        all_claims = conn.execute("SELECT claim_id, verification_status FROM claims ORDER BY claim_id").fetchall()
        note_by_claim: dict[str, list[str]] = {}
        for item in CONTRADICTIONS:
            note_by_claim.setdefault(item["claim_id"], []).append(item["note"])

        for row in all_claims:
            cid = row["claim_id"]
            is_ver = row["verification_status"] == "verified"
            links = conn.execute(
                "SELECT source_id, contradiction_axis, citation_fidelity, fidelity_note FROM claim_source_links WHERE claim_id = ?",
                (cid,),
            ).fetchall()
            # Count distinct contradicting sources (a source cited in 2 articles counts once per claim!)
            by_src: dict[str, str] = {}
            for lk in links:
                sid = lk["source_id"]
                ax = lk["contradiction_axis"]
                if sid not in by_src or (by_src[sid] == "none" and ax != "none"):
                    by_src[sid] = ax
            status, cnt = rollup_contradiction_status(list(by_src.values()), len(by_src), is_ver)
            note = " ".join(note_by_claim.get(cid, [])) or None
            conn.execute(
                """
                UPDATE claims
                SET own_source_contradicts = ?,
                    own_source_contradiction_count = ?,
                    own_source_contradiction_note = ?
                WHERE claim_id = ?
                """,
                (status, cnt, note, cid),
            )

        # 6. Populate initial 3-article saturation log
        from datetime import datetime, timezone
        now = datetime.now(timezone.utc).isoformat()
        conn.execute("DELETE FROM corpus_saturation_log")
        ordered_arts = [
            "tryptophan-serotonin-aging",
            "serotonin-depression-aggression",
            "serotonin-disease-aging-inflammation",
        ]
        seen: set[str] = set()
        for step, aid in enumerate(ordered_arts, 1):
            occs = conn.execute("SELECT COUNT(*) FROM claim_occurrences WHERE article_id=?", (aid,)).fetchone()[0]
            cids = {r[0] for r in conn.execute("SELECT DISTINCT claim_id FROM claim_occurrences WHERE article_id=?", (aid,))}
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

        conn.execute("PRAGMA foreign_keys = ON;")
        conn.commit()

        # Verify summary
        print("\n=== BACKFILL SUMMARY (39 VERIFIED CLAIMS) ===")
        for r in conn.execute(
            "SELECT own_source_contradicts, COUNT(*) c FROM claims WHERE verification_status='verified' GROUP BY own_source_contradicts ORDER BY c DESC"
        ):
            print(f"  {r[0]:24s}: {r[1]}")
        print("\n=== ALL AUDITED CLAIM->SOURCE LINKS (INCLUDING UNVERIFIED CLAIMS) ===")
        for r in conn.execute(
            "SELECT citation_fidelity, contradiction_axis, COUNT(*) c FROM claim_source_links WHERE citation_fidelity IS NOT NULL GROUP BY citation_fidelity, contradiction_axis ORDER BY c DESC"
        ):
            print(f"  fidelity={r[0]:14s} | axis={r[1]:10s} : {r[2]}")
        print("\n=== ALL CLAIMS WITH OWN-SOURCE CONTRADICTION (VERIFIED + WAVE 2+) ===")
        for r in conn.execute(
            "SELECT claim_id, verification_status, own_source_contradicts, own_source_contradiction_count, canonical_statement FROM claims WHERE own_source_contradiction_count > 0 ORDER BY claim_id"
        ):
            print(f"  {r[0]} ({r[1][:3]}) | {r[2]} (n={r[3]}) | {r[4][:80]}")
    finally:
        conn.close()


if __name__ == "__main__":
    migrate()
