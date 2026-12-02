from __future__ import annotations

import argparse
import hashlib
import html
import json
import pathlib
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from typing import Any

from init_db import ROOT, get_conn, init_db

INDEX_URL = "https://raypeat.com/articles/"
USER_AGENT = "RayPeatAuditBot/1.0 (scholarly research; contact local)"


def http_get(url: str, timeout: int = 30) -> tuple[bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read()
            charset = resp.headers.get_content_charset() or ""
            return raw, charset
    except urllib.error.HTTPError:
        raise
    except urllib.error.URLError:
        if url.startswith("https://"):
            alt = "http://" + url[len("https://") :]
            req2 = urllib.request.Request(alt, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req2, timeout=timeout) as resp:
                raw = resp.read()
                charset = resp.headers.get_content_charset() or ""
                return raw, charset
        raise


def decode_html(raw: bytes, hinted_charset: str = "") -> str:
    candidates = []
    if hinted_charset:
        candidates.append(hinted_charset)
    head = raw[:2048].decode("ascii", errors="ignore")
    m = re.search(r"charset=([A-Za-z0-9_\-]+)", head, re.I)
    if m:
        candidates.append(m.group(1))
    candidates.extend(["utf-8", "cp1252", "latin-1"])
    for enc in candidates:
        try:
            return raw.decode(enc)
        except Exception:
            continue
    return raw.decode("latin-1", errors="replace")


class LinkExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            ad = dict(attrs)
            if ad.get("href"):
                self._href = ad["href"]
                self._buf = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._href is not None:
            text = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            self.links.append((self._href, text))
            self._href = None
            self._buf = []


def fetch_article_index() -> list[dict[str, str]]:
    raw_bytes, charset = http_get(INDEX_URL, timeout=30)
    html_text = decode_html(raw_bytes, charset)
    (ROOT / "_data" / "raw_html" / "_index.html").write_text(html_text, encoding="utf-8")

    lp = LinkExtractor()
    lp.feed(html_text)
    seen: set[str] = set()
    articles: list[dict[str, str]] = []
    for href, text in lp.links:
        full_url = urllib.parse.urljoin(INDEX_URL, href)
        parsed = urllib.parse.urlparse(full_url)
        if not parsed.netloc.endswith("raypeat.com"):
            continue
        if "/articles/articles/" not in parsed.path and not (
            parsed.path.startswith("/articles/") and parsed.path.endswith((".shtml", ".html", ".htm"))
        ):
            continue
        if parsed.path.rstrip("/") == "/articles" or parsed.path.endswith("/index.shtml"):
            continue
        slug = pathlib.Path(parsed.path).stem
        if slug in seen or not slug:
            continue
        seen.add(slug)
        articles.append(
            {
                "article_id": slug,
                "url": full_url,
                "index_title": text,
            }
        )

    idx_path = ROOT / "_data" / "article_index.json"
    idx_path.write_text(json.dumps(articles, indent=2, ensure_ascii=False), encoding="utf-8")
    return articles


class BlockExtractor(HTMLParser):
    BLOCK_TAGS = {
        "p", "div", "h1", "h2", "h3", "h4", "h5", "h6",
        "li", "blockquote", "tr", "pre", "section", "article",
    }
    SKIP_TAGS = {"script", "style", "noscript", "head"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip_depth = 0
        self.in_title = False
        self.page_title = ""
        self.blocks: list[dict[str, Any]] = []
        self._buf: list[str] = []
        self._tag_stack: list[str] = []
        self._cur_tag = "p"

    def _flush(self) -> None:
        text = "".join(self._buf)
        self._buf = []
        lines = [re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in text.split("\n")]
        cleaned = "\n".join(ln for ln in lines if ln)
        if cleaned:
            self.blocks.append({"tag": self._cur_tag, "text": cleaned})

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag == "title":
            self.in_title = True
        if tag in self.SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return
        if tag == "br":
            self._buf.append("\n")
            return
        if tag in self.BLOCK_TAGS:
            self._flush()
            self._cur_tag = tag
            self._tag_stack.append(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "title":
            self.in_title = False
        if tag in self.SKIP_TAGS:
            self.skip_depth = max(0, self.skip_depth - 1)
            return
        if self.skip_depth > 0:
            return
        if tag in self.BLOCK_TAGS:
            self._flush()
            if self._tag_stack:
                self._tag_stack.pop()
            self._cur_tag = self._tag_stack[-1] if self._tag_stack else "p"

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.page_title += data
        if self.skip_depth > 0:
            return
        self._buf.append(data)

    def close(self) -> None:
        self._flush()
        super().close()


def query_wayback_cdx(article_url: str) -> list[dict[str, str]]:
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
    raw, _ = http_get(cdx_url, timeout=45)
    rows = json.loads(raw.decode("utf-8"))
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


def fetch_article(slug: str, url: str, index_title: str = "", skip_wayback: bool = False) -> dict[str, Any]:
    raw_dir = ROOT / "_data" / "raw_html"
    clean_dir = ROOT / "_data" / "clean_text"
    wb_dir = ROOT / "_data" / "wayback"
    for d in (raw_dir, clean_dir, wb_dir):
        d.mkdir(parents=True, exist_ok=True)

    raw_bytes, charset = http_get(url, timeout=30)
    sha256 = hashlib.sha256(raw_bytes).hexdigest()
    html_text = decode_html(raw_bytes, charset)

    raw_html_path = raw_dir / f"{slug}.html"
    raw_html_path.write_text(html_text, encoding="utf-8")

    parser = BlockExtractor()
    parser.feed(html_text)
    parser.close()

    title = index_title or html.unescape(parser.page_title).strip()
    copyright_matches = re.findall(r"(?:©|&copy;|Copyright)[^\n<]{0,120}", html_text, re.I)
    raw_copyright = "; ".join(
        sorted({re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m))).strip() for m in copyright_matches})
    )

    blocks = parser.blocks
    word_count = sum(len(b["text"].split()) for b in blocks)

    wayback_rows: list[dict[str, str]] = []
    if not skip_wayback:
        try:
            wayback_rows = query_wayback_cdx(url)
            (wb_dir / f"{slug}_cdx.json").write_text(
                json.dumps(wayback_rows, indent=2), encoding="utf-8"
            )
        except Exception as exc:
            print(f"[warn] Wayback CDX failed for {slug}: {exc}")

    wb_first = wayback_rows[0]["date"] if wayback_rows else None
    wb_last = wayback_rows[-1]["date"] if wayback_rows else None
    wb_first_url = wayback_rows[0].get("archive_url") if wayback_rows else None

    clean_payload = {
        "article_id": slug,
        "url": url,
        "title": title,
        "page_title": html.unescape(parser.page_title).strip(),
        "raw_copyright": raw_copyright,
        "word_count": word_count,
        "wayback_first_seen": wb_first,
        "wayback_last_seen": wb_last,
        "wayback_snapshot_count": len(wayback_rows),
        "wayback_first_url": wb_first_url,
        "blocks": blocks,
    }
    clean_path = clean_dir / f"{slug}.json"
    clean_path.write_text(json.dumps(clean_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    now = datetime.now(timezone.utc).isoformat()
    conn = get_conn()
    try:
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
                slug,
                url,
                title,
                raw_copyright,
                wb_first,
                wb_last,
                len(wayback_rows),
                wb_first_url,
                word_count,
                str(raw_html_path.relative_to(ROOT)),
                str(clean_path.relative_to(ROOT)),
                sha256,
                now,
            ),
        )
        conn.commit()
    finally:
        conn.close()

    return clean_payload


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch Ray Peat article index, articles, and Wayback provenance")
    ap.add_argument("--index-only", action="store_true", help="Only fetch the raypeat.com/articles/ index")
    ap.add_argument("--match", default="serotonin", help="Regex filter on slug or title to fetch (empty for all)")
    ap.add_argument("--skip-wayback", action="store_true")
    args = ap.parse_args()

    init_db()
    articles = fetch_article_index()
    print(f"Found {len(articles)} articles in raypeat.com/articles/ index")

    if args.match:
        pat = re.compile(args.match, re.I)
        selected = [a for a in articles if pat.search(a["article_id"]) or pat.search(a["index_title"])]
    else:
        selected = articles

    print(f"Matched {len(selected)} articles for filter={args.match!r}:")
    for a in selected:
        print(f"  - {a['article_id']}: {a['index_title']} ({a['url']})")

    if args.index_only:
        return

    for a in selected:
        print(f"\nFetching {a['article_id']} ...")
        info = fetch_article(
            a["article_id"],
            a["url"],
            index_title=a["index_title"],
            skip_wayback=args.skip_wayback,
        )
        print(
            f"  title={info['title']!r} words={info['word_count']} "
            f"copyright={info['raw_copyright']!r} "
            f"wayback_first={info['wayback_first_seen']} snapshots={info['wayback_snapshot_count']}"
        )
        time.sleep(0.5)


if __name__ == "__main__":
    main()
