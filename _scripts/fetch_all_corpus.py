from __future__ import annotations

import argparse
import concurrent.futures
import difflib
import hashlib
import html
import json
import pathlib
import re
import subprocess
import time
import urllib.parse
from datetime import datetime, timezone
from typing import Any

from fetch_articles import BlockExtractor, decode_html
from init_db import ROOT, get_conn, init_db

USER_AGENT = "RayPeatAuditBot/1.0 (scholarly research; local archive)"
SKIP_SLUGS = {"spanish-alzheimers", "italian-salt"}


def curl_get_bytes(url: str, timeout: int = 35) -> bytes:
    for candidate in (url, url.replace("https://", "http://", 1) if url.startswith("https://") else url):
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", str(timeout), "-A", USER_AGENT, candidate],
            capture_output=True,
        )
        if proc.returncode == 0 and proc.stdout:
            return proc.stdout
    raise RuntimeError(f"Failed to fetch {url}")


def query_wayback_cdx_curl(article_url: str) -> list[dict[str, str]]:
    parsed = urllib.parse.urlparse(article_url)
    host_path = parsed.netloc.lstrip("www.") + parsed.path
    cdx_url = (
        "https://web.archive.org/cdx/search/cdx?"
        + urllib.parse.urlencode(
            {
                "url": host_path,
                "output": "json",
                "fl": "timestamp,original,statuscode,digest,length",
                "filter": "statuscode:200",
                "collapse": "digest",
            }
        )
    )
    for attempt in range(2):
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "30", "-A", USER_AGENT, cdx_url],
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0 and proc.stdout.strip().startswith("["):
            try:
                rows = json.loads(proc.stdout)
                if not rows or len(rows) < 2:
                    return []
                header = rows[0]
                out = []
                for row in rows[1:]:
                    rec = dict(zip(header, row))
                    ts = rec.get("timestamp", "")
                    if len(ts) >= 8:
                        rec["date"] = f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}"
                        rec["archive_url"] = f"https://web.archive.org/web/{ts}/{rec['original']}"
                    out.append(rec)
                out.sort(key=lambda r: r.get("timestamp", ""))
                return out
            except Exception:
                pass
        time.sleep(1.5 * (attempt + 1))
    return []


def fetch_one(entry: dict[str, str], skip_wayback: bool = False) -> dict[str, Any]:
    slug = entry["article_id"]
    url = entry["url"]
    index_title = entry.get("index_title", "")
    raw_dir = ROOT / "_data" / "raw_html"
    clean_dir = ROOT / "_data" / "clean_text"
    wb_dir = ROOT / "_data" / "wayback"
    for d in (raw_dir, clean_dir, wb_dir):
        d.mkdir(parents=True, exist_ok=True)

    is_pdf = url.lower().endswith(".pdf")
    raw_path = raw_dir / (f"{slug}.pdf" if is_pdf else f"{slug}.html")

    if raw_path.exists() and raw_path.stat().st_size > 200:
        raw_bytes = raw_path.read_bytes()
    else:
        raw_bytes = curl_get_bytes(url, timeout=35)
        raw_path.write_bytes(raw_bytes)

    sha256 = hashlib.sha256(raw_bytes).hexdigest()
    wb_path = wb_dir / f"{slug}_cdx.json"
    wayback_rows: list[dict[str, str]] = []
    if not skip_wayback:
        if wb_path.exists():
            try:
                wayback_rows = json.loads(wb_path.read_text(encoding="utf-8"))
            except Exception:
                wayback_rows = []
        if not wayback_rows:
            wayback_rows = query_wayback_cdx_curl(url)
            if wayback_rows:
                wb_path.write_text(json.dumps(wayback_rows, indent=2), encoding="utf-8")

    wb_first = wayback_rows[0]["date"] if wayback_rows else None
    wb_last = wayback_rows[-1]["date"] if wayback_rows else None
    wb_first_url = wayback_rows[0].get("archive_url") if wayback_rows else None

    if is_pdf:
        # Try extracting text via macOS mdimport/strings/python pypdf if available; store raw PDF path cleanly
        blocks = []
        raw_copyright = ""
        word_count = 0
        title = index_title or slug
    else:
        html_text = decode_html(raw_bytes)
        raw_path.write_text(html_text, encoding="utf-8")
        parser = BlockExtractor()
        parser.feed(html_text)
        parser.close()
        title = index_title or html.unescape(parser.page_title).strip() or slug
        copyright_matches = re.findall(r"(?:©|&copy;|Copyright)[^\n<]{0,120}", html_text, re.I)
        raw_copyright = "; ".join(
            sorted({re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m))).strip() for m in copyright_matches})
        )
        blocks = parser.blocks
        word_count = sum(len(b["text"].split()) for b in blocks)

    clean_payload = {
        "article_id": slug,
        "url": url,
        "title": title,
        "is_pdf": is_pdf,
        "raw_copyright": raw_copyright,
        "word_count": word_count,
        "wayback_first_seen": wb_first,
        "wayback_last_seen": wb_last,
        "wayback_snapshot_count": len(wayback_rows),
        "wayback_first_url": wb_first_url,
        "content_sha256": sha256,
        "blocks": blocks,
    }
    clean_path = clean_dir / f"{slug}.json"
    clean_path.write_text(json.dumps(clean_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    return {
        "article_id": slug,
        "url": url,
        "title": title,
        "is_pdf": is_pdf,
        "raw_copyright": raw_copyright,
        "word_count": word_count,
        "wayback_first_seen": wb_first,
        "wayback_last_seen": wb_last,
        "wayback_snapshot_count": len(wayback_rows),
        "wayback_first_url": wb_first_url,
        "raw_html_path": str(raw_path.relative_to(ROOT)),
        "clean_text_path": str(clean_path.relative_to(ROOT)),
        "content_sha256": sha256,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch all English Ray Peat articles and Wayback CDX provenance upfront")
    ap.add_argument("--skip-wayback", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    init_db()
    curl_get_bytes("https://raypeat.com/articles/", timeout=10)
    idx_path = ROOT / "_data" / "article_index.json"
    entries = json.loads(idx_path.read_text(encoding="utf-8"))
    english_entries = [e for e in entries if e["article_id"] not in SKIP_SLUGS]
    print(f"Fetching {len(english_entries)} English URLs (skipped translations: {sorted(SKIP_SLUGS)})...")

    results: list[dict[str, Any]] = []
    errors: list[tuple[str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(fetch_one, e, args.skip_wayback): e["article_id"] for e in english_entries}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            slug = futs[fut]
            done += 1
            try:
                res = fut.result()
                results.append(res)
            except Exception as exc:
                errors.append((slug, str(exc)))
                print(f"  [ERR] {slug}: {exc}")
            if done % 10 == 0 or done == len(english_entries):
                wb_ok = sum(1 for r in results if r["wayback_first_seen"])
                print(f"  progress {done}/{len(english_entries)} | fetched={len(results)} | wayback_dated={wb_ok} | errors={len(errors)}")

    # Detect exact or near-exact duplicate articles (e.g. co2 vs protective-co2-aging, alzheimers vs alzheimers2, multiple-sclerosis pairs)
    results.sort(key=lambda r: r["article_id"])
    by_sha: dict[str, list[dict[str, Any]]] = {}
    for r in results:
        by_sha.setdefault(r["content_sha256"], []).append(r)

    dup_report = []
    skip_dups: set[str] = set()
    # Check exact SHA duplicates
    for sha, grp in by_sha.items():
        if len(grp) > 1:
            grp_sorted = sorted(grp, key=lambda x: (x["wayback_first_seen"] or "9999", x["article_id"]))
            keep = grp_sorted[0]["article_id"]
            for drop in grp_sorted[1:]:
                skip_dups.add(drop["article_id"])
                dup_report.append({"type": "exact_sha256", "keep": keep, "drop": drop["article_id"]})

    # Check known suspected near-duplicate pairs by body text similarity
    suspected_pairs = [
        ("co2", "protective-co2-aging"),
        ("alzheimers", "alzheimers2"),
        ("multiple-sclerosis", "multiple-sclerosis-hormone-related-brain-syndromes"),
    ]
    clean_dir = ROOT / "_data" / "clean_text"
    for a, b in suspected_pairs:
        if a in skip_dups or b in skip_dups:
            continue
        pa, pb = clean_dir / f"{a}.json", clean_dir / f"{b}.json"
        if pa.exists() and pb.exists():
            da = json.loads(pa.read_text(encoding="utf-8"))
            db = json.loads(pb.read_text(encoding="utf-8"))
            ta = " ".join(blk["text"] for blk in da.get("blocks", []))[:12000]
            tb = " ".join(blk["text"] for blk in db.get("blocks", []))[:12000]
            sim = difflib.SequenceMatcher(None, ta, tb).ratio()
            print(f"  Near-dup check {a} ({da['word_count']}w) vs {b} ({db['word_count']}w): sim={sim:.3f}")
            if sim >= 0.90:
                # Keep the longer / richer version (preserving earliest Wayback date if needed)
                keep, drop = (a, b) if da["word_count"] >= db["word_count"] else (b, a)
                skip_dups.add(drop)
                dup_report.append({"type": f"near_dup_sim_{sim:.3f}", "keep": keep, "drop": drop})

    now = datetime.now(timezone.utc).isoformat()
    conn = get_conn()
    try:
        inserted = 0
        for r in results:
            if r["article_id"] in skip_dups:
                continue
            conn.execute(
                """
                INSERT INTO articles (
                    article_id, url, title, raw_copyright,
                    wayback_first_seen, wayback_last_seen, wayback_snapshot_count, wayback_first_url,
                    word_count, raw_html_path, clean_text_path, content_sha256, fetched_at, extraction_status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'fetched')
                ON CONFLICT(article_id) DO UPDATE SET
                    url=excluded.url,
                    title=excluded.title,
                    raw_copyright=excluded.raw_copyright,
                    wayback_first_seen=COALESCE(excluded.wayback_first_seen, articles.wayback_first_seen),
                    wayback_last_seen=COALESCE(excluded.wayback_last_seen, articles.wayback_last_seen),
                    wayback_snapshot_count=CASE WHEN excluded.wayback_snapshot_count > 0 THEN excluded.wayback_snapshot_count ELSE articles.wayback_snapshot_count END,
                    wayback_first_url=COALESCE(excluded.wayback_first_url, articles.wayback_first_url),
                    word_count=excluded.word_count,
                    raw_html_path=excluded.raw_html_path,
                    clean_text_path=excluded.clean_text_path,
                    content_sha256=excluded.content_sha256,
                    fetched_at=excluded.fetched_at
                """,
                (
                    r["article_id"],
                    r["url"],
                    r["title"],
                    r["raw_copyright"],
                    r["wayback_first_seen"],
                    r["wayback_last_seen"],
                    r["wayback_snapshot_count"],
                    r["wayback_first_url"],
                    r["word_count"],
                    r["raw_html_path"],
                    r["clean_text_path"],
                    r["content_sha256"],
                    now,
                ),
            )
            inserted += 1
        conn.commit()
        tot_db = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
        print(f"\nDONE! Unique English articles in DB: {tot_db} (skipped exact/near duplicates: {sorted(skip_dups)}, errors: {len(errors)})")
        if dup_report:
            (ROOT / "_data" / "duplicate_articles_report.json").write_text(
                json.dumps(dup_report, indent=2), encoding="utf-8"
            )
            print("Duplicate report:", dup_report)
        if errors:
            print("Errors:", errors)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
