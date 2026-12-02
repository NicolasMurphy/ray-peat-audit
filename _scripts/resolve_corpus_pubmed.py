from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import time
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any

from init_db import ROOT, get_conn

USER_AGENT = "RayPeatAuditBot/1.0 (mailto:local-research@example.org)"

PUBMED_STOPWORDS = {
    "the", "and", "for", "with", "from", "into", "that", "this", "some", "have",
    "were", "been", "their", "upon", "over", "under", "about", "after", "before",
    "between", "during", "through", "without", "within", "role", "study", "studies",
    "effect", "effects", "action", "actions", "influence", "changes", "activity",
}


def norm_text(s: str | None) -> str:
    if not s:
        return ""
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def curl_get(url: str, timeout: int = 18) -> str:
    proc = subprocess.run(
        ["curl", "-g", "-sSLf", "--max-time", str(timeout), "-A", USER_AGENT, url],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def score_match(t_title: str | None, t_auth: str | None, t_year: int | None, c_title: str | None, c_auth: str | None, c_year: int | None) -> float:
    nt, ct = norm_text(t_title), norm_text(c_title)
    if not nt or not ct:
        return 0.0
    sim = difflib.SequenceMatcher(None, nt, ct).ratio()
    tt = {w for w in nt.split() if len(w) > 2}
    ctok = {w for w in ct.split() if len(w) > 2}
    jac = len(tt & ctok) / max(1, len(tt)) if tt else 0.0
    score = max(sim, 0.45 * sim + 0.55 * jac)
    if t_year and c_year and abs(int(t_year) - int(c_year)) <= 1:
        score += 0.16
    if t_auth and t_auth != "Unknown":
        au_last = norm_text(t_auth).split()[-1]
        if au_last and au_last in norm_text(c_auth):
            score += 0.16
    return score


def resolve_one_pubmed(title: str | None, author: str | None, year: int | None) -> dict[str, Any] | None:
    clean_t = re.sub(r"[^A-Za-z0-9 ]+", " ", title or "").strip()
    words = [w for w in clean_t.split() if len(w) > 3 and w.lower() not in PUBMED_STOPWORDS]
    au_last = norm_text(author).split()[-1] if author and author != "Unknown" else ""
    queries: list[str] = []
    if len(words) >= 3 and year:
        queries.append("(" + " AND ".join(f"{w}[ti]" for w in words[:5]) + f") AND {year}[dp]")
    if au_last and year and len(words) >= 1:
        queries.append(f"{au_last}[au] AND {year}[dp] AND {words[0]}[ti]")
    if au_last and year:
        queries.append(f"{au_last}[au] AND {year}[dp]")

    idlist: list[str] = []
    for q in queries:
        time.sleep(0.35)
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode(
            {"db": "pubmed", "term": q, "retmode": "json", "retmax": 6}
        )
        try:
            data = json.loads(curl_get(url))
            idlist = data.get("esearchresult", {}).get("idlist", [])
            if idlist:
                break
        except Exception:
            continue
    if not idlist:
        return None

    time.sleep(0.35)
    esum_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "id": ",".join(idlist[:6]), "retmode": "json"}
    )
    try:
        res = json.loads(curl_get(esum_url)).get("result", {})
    except Exception:
        return None

    best = None
    best_sc = 0.0
    for pmid in idlist[:6]:
        it = res.get(pmid)
        if not isinstance(it, dict):
            continue
        my = re.search(r"\b(18|19|20)\d{2}\b", it.get("pubdate", ""))
        hy = int(my.group(0)) if my else None
        auths = ", ".join(a.get("name", "") for a in it.get("authors", []))
        sc = score_match(title, author, year, it.get("title"), auths, hy)
        if sc > best_sc:
            best_sc = sc
            best = (pmid, it, hy, auths)
    if best and best_sc >= 0.72:
        pmid, it, hy, auths = best
        doi = pmcid = None
        for aid in it.get("articleids", []):
            if aid.get("idtype") == "doi":
                doi = aid.get("value")
            elif aid.get("idtype") == "pmc":
                pmcid = aid.get("value")
        return {
            "pmid": pmid,
            "doi": doi,
            "pmcid": pmcid,
            "title": (it.get("title") or "").rstrip("."),
            "authors": auths or None,
            "year": hy or year,
            "journal_or_venue": it.get("fulljournalname") or it.get("source"),
            "canonical_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "language": (it.get("lang") or [None])[0],
        }
    return None


def resolve_linked_sources(limit: int = 400) -> None:
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT DISTINCT s.source_id, s.first_author, s.year, s.title, s.journal_or_venue
            FROM sources s
            JOIN claim_source_links csl ON csl.source_id = s.source_id
            WHERE s.pmid IS NULL AND s.resolution_method IN ('unresolved', 'inline_extracted')
            ORDER BY s.source_id
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        print(f"Resolving {len(rows)} linked unresolved sources via sandbox PubMed...")
        matched = 0
        for idx, r in enumerate(rows, 1):
            meta = resolve_one_pubmed(r["title"], r["first_author"], r["year"])
            if meta:
                matched += 1
                au = r["first_author"]
                if meta["authors"]:
                    m = re.match(r"([A-Za-z'\-]+)", meta["authors"])
                    if m:
                        au = m.group(1)
                yr = meta["year"] or r["year"]
                ti = meta["title"] or r["title"]
                jn = meta["journal_or_venue"] or r["journal_or_venue"]
                canon = f"{au} ({yr or 'n.d.'}). {ti.rstrip('.')}.{f' {jn}.' if jn else ''}"
                conn.execute(
                    """
                    UPDATE sources SET
                        canonical_citation=?, first_author=?, authors=COALESCE(?, authors),
                        year=COALESCE(?, year), title=COALESCE(?, title), journal_or_venue=COALESCE(?, journal_or_venue),
                        doi=COALESCE(?, doi), pmid=?, pmcid=COALESCE(?, pmcid),
                        canonical_url=?, language=COALESCE(language, ?), resolution_method='pubmed'
                    WHERE source_id=?
                    """,
                    (
                        canon, au, meta["authors"], yr, ti, jn, meta["doi"], meta["pmid"],
                        meta["pmcid"], meta["canonical_url"], meta["language"], r["source_id"],
                    ),
                )
            else:
                conn.execute("UPDATE sources SET resolution_method='pubmed_checked_miss' WHERE source_id=?", (r["source_id"],))
            if idx % 20 == 0 or idx == len(rows):
                conn.commit()
                print(f"  PubMed resolve {idx}/{len(rows)} | matched={matched}")

        # Dedup identical PMIDs cleanly
        dups = conn.execute(
            "SELECT pmid, GROUP_CONCAT(source_id) sids FROM sources WHERE pmid IS NOT NULL GROUP BY pmid HAVING COUNT(*) > 1"
        ).fetchall()
        merged = 0
        for d in dups:
            sids = sorted(d["sids"].split(","))
            keep = sids[0]
            for drop in sids[1:]:
                conn.execute("UPDATE article_references SET canonical_source_id=? WHERE canonical_source_id=?", (keep, drop))
                conn.execute("UPDATE OR IGNORE claim_source_links SET source_id=? WHERE source_id=?", (keep, drop))
                conn.execute("DELETE FROM claim_source_links WHERE source_id=?", (drop,))
                conn.execute("DELETE FROM sources WHERE source_id=?", (drop,))
                merged += 1
        conn.commit()
        print(f"Done! Matched={matched}/{len(rows)}, PMID-deduped={merged}")
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Resolve linked Peat sources via sandbox-allowed PubMed API")
    ap.add_argument("--limit", type=int, default=400)
    args = ap.parse_args()
    resolve_linked_sources(limit=args.limit)
