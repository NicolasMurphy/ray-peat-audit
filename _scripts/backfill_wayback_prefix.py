from __future__ import annotations

import json
import pathlib
import subprocess
import urllib.parse

from init_db import ROOT, get_conn

USER_AGENT = "RayPeatAuditBot/1.0 (scholarly research)"


def main() -> None:
    conn = get_conn()
    try:
        # Remove confirmed near-duplicate protective-co2-aging (word_jaccard=0.975 with co2)
        conn.execute("DELETE FROM articles WHERE article_id = 'protective-co2-aging'")
        conn.commit()

        cdx_url = (
            "https://web.archive.org/cdx/search/cdx?"
            + urllib.parse.urlencode(
                {
                    "url": "raypeat.com/articles/*",
                    "output": "json",
                    "fl": "timestamp,original",
                    "filter": "statuscode:200",
                    "collapse": "urlkey",
                }
            )
        )
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "60", "-A", USER_AGENT, cdx_url],
            capture_output=True,
            text=True,
            check=True,
        )
        rows = json.loads(proc.stdout)
        earliest_by_slug: dict[str, tuple[str, str]] = {}
        for ts, orig in rows[1:]:
            path = urllib.parse.urlparse(orig).path
            slug = pathlib.Path(path).stem
            if not slug or len(ts) < 8:
                continue
            date_s = f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}"
            arch_url = f"https://web.archive.org/web/{ts}/{orig}"
            prev = earliest_by_slug.get(slug)
            if not prev or ts < prev[0]:
                earliest_by_slug[slug] = (ts, date_s, arch_url)

        updated = 0
        for r in conn.execute("SELECT article_id, wayback_first_seen FROM articles").fetchall():
            aid = r["article_id"]
            hit = earliest_by_slug.get(aid)
            if hit:
                _, date_s, arch_url = hit
                if not r["wayback_first_seen"] or date_s < r["wayback_first_seen"]:
                    conn.execute(
                        "UPDATE articles SET wayback_first_seen = ?, wayback_first_url = ? WHERE article_id = ?",
                        (date_s, arch_url, aid),
                    )
                    updated += 1
        conn.commit()
        tot = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
        dated = conn.execute("SELECT COUNT(*) FROM articles WHERE wayback_first_seen IS NOT NULL").fetchone()[0]
        missing = [r[0] for r in conn.execute("SELECT article_id FROM articles WHERE wayback_first_seen IS NULL ORDER BY article_id").fetchall()]
        print(f"Wayback prefix backfill complete! Articles={tot}, dated={dated}, updated={updated}, missing={missing}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
