from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import time
import urllib.parse
from typing import Any

from init_db import get_conn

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


def first_author_surname(raw_authors: str | None, raw_text: str) -> str:
    if raw_authors:
        m = re.match(r"(?:de\s+|van\s+|von\s+|dos\s+)?([A-Za-z'\-]+)", raw_authors.strip(), re.I)
        if m:
            return m.group(0).strip()
    m2 = re.search(r"\b([A-Z][a-zA-Z'\-]{2,})\s+[A-Z]{1,3}(?:,|\.|;)", raw_text)
    if m2:
        return m2.group(1)
    return "Unknown"


def http_get_json(url: str, timeout: int = 15) -> Any:
    proc = subprocess.run(
        [
            "curl",
            "-g",
            "-sSLf",
            "--max-time",
            str(timeout),
            "-A",
            USER_AGENT,
            "-H",
            "Accept: application/json",
            url,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout)


def score_match(
    target_title: str | None,
    target_author: str | None,
    target_year: int | None,
    cand_title: str | None,
    cand_authors: str | None,
    cand_year: int | None,
) -> float:
    nt = norm_text(target_title)
    ct = norm_text(cand_title)
    if not nt or not ct:
        return 0.0
    sim = difflib.SequenceMatcher(None, nt, ct).ratio()
    t_toks = {w for w in nt.split() if len(w) > 2}
    c_toks = {w for w in ct.split() if len(w) > 2}
    jac = len(t_toks & c_toks) / max(1, len(t_toks)) if t_toks else 0.0
    score = max(sim, 0.45 * sim + 0.55 * jac)
    if target_year and cand_year and abs(int(target_year) - int(cand_year)) <= 1:
        score += 0.16
    if target_author and target_author != "Unknown":
        au_last = norm_text(target_author).split()[-1]
        if au_last and au_last in norm_text(cand_authors):
            score += 0.16
    return score


def query_pubmed_clean(title: str | None, author: str | None, year: int | None) -> dict[str, Any] | None:
    clean_t = re.sub(r"[^A-Za-z0-9 ]+", " ", title or "").strip()
    content_words = [w for w in clean_t.split() if len(w) > 3 and w.lower() not in PUBMED_STOPWORDS]
    au_last = norm_text(author).split()[-1] if author and author != "Unknown" else ""

    queries: list[str] = []
    if len(content_words) >= 3 and year:
        q_ti = " AND ".join(f"{w}[ti]" for w in content_words[:5])
        queries.append(f"({q_ti}) AND {year}[dp]")
    if au_last and year and len(content_words) >= 1:
        queries.append(f"{au_last}[au] AND {year}[dp] AND {content_words[0]}[ti]")
    if au_last and year:
        queries.append(f"{au_last}[au] AND {year}[dp]")
    if len(content_words) >= 3:
        queries.append(" AND ".join(f"{w}[ti]" for w in content_words[:5]))

    idlist: list[str] = []
    for q in queries:
        time.sleep(0.36)
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "term": q, "retmode": "json", "retmax": 8})
        )
        try:
            data = http_get_json(url, timeout=12)
            idlist = data.get("esearchresult", {}).get("idlist", [])
            if idlist:
                break
        except Exception:
            continue

    if not idlist:
        return None

    time.sleep(0.36)
    esum_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(idlist[:8]), "retmode": "json"})
    )
    try:
        sdata = http_get_json(esum_url, timeout=12)
    except Exception:
        return None

    res = sdata.get("result", {})
    best = None
    best_score = 0.0
    for pmid in idlist[:8]:
        item = res.get(pmid)
        if not isinstance(item, dict):
            continue
        pubdate = item.get("pubdate", "")
        my = re.search(r"\b(18|19|20)\d{2}\b", pubdate)
        hy = int(my.group(0)) if my else None
        auth_str = ", ".join(a.get("name", "") for a in item.get("authors", []))
        sc = score_match(title, author, year, item.get("title"), auth_str, hy)
        if sc > best_score:
            best_score = sc
            best = (pmid, item, hy, auth_str)

    if best and best_score >= 0.72:
        pmid, item, hy, auth_str = best
        doi = None
        pmcid = None
        for aid in item.get("articleids", []):
            if aid.get("idtype") == "doi":
                doi = aid.get("value")
            elif aid.get("idtype") == "pmc":
                pmcid = aid.get("value")
        return {
            "method": "pubmed",
            "title": (item.get("title") or "").rstrip("."),
            "authors": auth_str or None,
            "year": hy or year,
            "journal_or_venue": item.get("fulljournalname") or item.get("source"),
            "doi": doi,
            "pmid": pmid,
            "pmcid": pmcid,
            "canonical_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "language": (item.get("lang") or [None])[0],
            "score": round(best_score, 3),
        }
    return None


def query_crossref_clean(raw_text: str, title: str | None, author: str | None, year: int | None) -> dict[str, Any] | None:
    q = (title or raw_text[:150]).strip()
    if author and author != "Unknown":
        q = f"{q} {author}"
    if year:
        q = f"{q} {year}"
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q[:220], "rows": 5})
    try:
        data = http_get_json(url, timeout=12)
    except Exception:
        return None
    items = data.get("message", {}).get("items", [])
    best = None
    best_score = 0.0
    for it in items:
        it_title = (it.get("title") or [""])[0]
        pub_year = None
        for key in ("published-print", "published-online", "issued"):
            parts = it.get(key, {}).get("date-parts", [[]])
            if parts and parts[0]:
                pub_year = parts[0][0]
                break
        auth_str = ", ".join(
            f"{a.get('family', '')} {a.get('given', '')}".strip() for a in it.get("author", [])
        )
        sc = score_match(title or raw_text[:140], author, year, it_title, auth_str, pub_year)
        if sc > best_score:
            best_score = sc
            best = (it, pub_year, auth_str, it_title)
    if best and best_score >= 0.76:
        it, pub_year, auth_str, it_title = best
        doi = it.get("DOI")
        container = (it.get("container-title") or [None])[0]
        return {
            "method": "crossref",
            "title": it_title,
            "authors": auth_str or None,
            "year": int(pub_year) if pub_year else year,
            "journal_or_venue": container,
            "doi": doi,
            "pmid": None,
            "pmcid": None,
            "canonical_url": f"https://doi.org/{doi}" if doi else it.get("URL"),
            "language": it.get("language"),
            "score": round(best_score, 3),
        }
    return None


def enrich_unresolved() -> None:
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT s.source_id, s.first_author, s.year, s.title, s.journal_or_venue, s.source_type,
                   MIN(ar.raw_text) AS raw_text
            FROM sources s
            LEFT JOIN article_references ar ON ar.canonical_source_id = s.source_id
            WHERE s.resolution_method IN ('unresolved', 'inline_extracted')
              AND s.source_type = 'journal_article'
            GROUP BY s.source_id
            ORDER BY s.source_id
            """
        ).fetchall()
        print(f"Enriching {len(rows)} unresolved journal sources via PubMed -> Crossref...")
        pm_cnt = 0
        cr_cnt = 0
        for idx, r in enumerate(rows, start=1):
            sid = r["source_id"]
            raw = r["raw_text"] or r["title"] or ""
            meta = query_pubmed_clean(r["title"], r["first_author"], r["year"])
            if not meta:
                meta = query_crossref_clean(raw, r["title"], r["first_author"], r["year"])
            if meta:
                if meta["method"] == "pubmed":
                    pm_cnt += 1
                else:
                    cr_cnt += 1
                au = first_author_surname(meta.get("authors"), raw) if meta.get("authors") else r["first_author"]
                yr = meta.get("year") or r["year"]
                ti = meta.get("title") or r["title"]
                jn = meta.get("journal_or_venue") or r["journal_or_venue"]
                canon = f"{au} ({yr or 'n.d.'}). {ti.rstrip('.')}.{f' {jn}.' if jn else ''}"
                conn.execute(
                    """
                    UPDATE sources SET
                        canonical_citation = ?,
                        first_author = COALESCE(?, first_author),
                        authors = COALESCE(?, authors),
                        year = COALESCE(?, year),
                        title = COALESCE(?, title),
                        journal_or_venue = COALESCE(?, journal_or_venue),
                        doi = COALESCE(?, doi),
                        pmid = COALESCE(?, pmid),
                        pmcid = COALESCE(?, pmcid),
                        canonical_url = COALESCE(?, canonical_url),
                        language = COALESCE(language, ?),
                        resolution_method = ?
                    WHERE source_id = ?
                    """,
                    (
                        canon,
                        au,
                        meta.get("authors"),
                        yr,
                        ti,
                        jn,
                        meta.get("doi"),
                        meta.get("pmid"),
                        meta.get("pmcid"),
                        meta.get("canonical_url"),
                        meta.get("language"),
                        meta["method"],
                        sid,
                    ),
                )
            if idx % 15 == 0 or idx == len(rows):
                conn.commit()
                print(f"  progress {idx}/{len(rows)} | pubmed={pm_cnt} crossref={cr_cnt}")

        # Deduplicate any newly discovered identical PMIDs or DOIs
        dups = conn.execute(
            """
            SELECT pmid, GROUP_CONCAT(source_id) AS sids
            FROM sources WHERE pmid IS NOT NULL
            GROUP BY pmid HAVING COUNT(*) > 1
            """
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

        tot = conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0]
        res_tot = conn.execute("SELECT COUNT(*) FROM sources WHERE pmid IS NOT NULL OR doi IS NOT NULL").fetchone()[0]
        print(f"Enrichment complete! Newly matched: pubmed={pm_cnt}, crossref={cr_cnt}, dedup_merged={merged}. Total resolved with PMID/DOI: {res_tot}/{tot}")
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Enrich unresolved journal sources via clean PubMed & Crossref")
    ap.parse_args()
    enrich_unresolved()
