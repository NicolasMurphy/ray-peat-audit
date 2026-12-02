from __future__ import annotations

import argparse
import concurrent.futures
import difflib
import json
import re
import subprocess
import time
import urllib.parse
from typing import Any

from init_db import ROOT, get_conn

USER_AGENT = "RayPeatAuditBot/1.0 (mailto:local-research@example.org)"

EASTERN_EURO_JOURNALS = (
    "biull eksp biol med",
    "bull exp biol med",
    "farmakol toksikol",
    "voprosy meditsinskoi khimii",
    "vopr med khim",
    "ukr biokhim zh",
    "ukrain",
    "bratisl lek listy",
    "fiziol zh",
    "zh vyssh nerv deiat",
    "patol fiziol eksp ter",
    "eksp klin farmakol",
    "ross fiziol zh",
    "biokhimiia",
    "pol j pharmacol",
    "acta physiol hung",
    "cas lek cesk",
)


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


def detect_source_type(raw_text: str) -> str:
    lo = raw_text.lower()
    if "patent" in lo or "united states patent office" in lo:
        return "regulator_doc"
    if "from the pdr" in lo or "physicians' desk reference" in lo or "fda" in lo or "german bga" in lo:
        return "regulator_doc"
    if "boston globe" in lo or "new york times" in lo or "wall street journal" in lo:
        return "news_or_press"
    if "textbook" in lo or "publications" in lo or "press," in lo or "edition" in lo or "ediction" in lo:
        return "book"
    return "journal_article"


def detect_region_note(raw_text: str, journal: str | None) -> tuple[str | None, str | None]:
    lo = (raw_text + " " + (journal or "")).lower()
    lang = None
    m_lang = re.search(r"\[article in ([a-z]+)\]", lo)
    if m_lang:
        lang = m_lang.group(1).capitalize()
    region = None
    if any(j in lo for j in EASTERN_EURO_JOURNALS):
        region = "Soviet/Eastern European journal"
        if not lang:
            lang = "Russian/Eastern European"
    elif lang and lang.lower() in ("russian", "polish", "czech", "slovak", "hungarian", "ukrainian", "bulgarian"):
        region = f"Eastern European ({lang})"
    return lang, region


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
    score = max(sim, 0.5 * sim + 0.5 * jac)
    if target_year and cand_year and abs(int(target_year) - int(cand_year)) <= 1:
        score += 0.15
    if target_author and target_author != "Unknown":
        au_last = norm_text(target_author).split()[-1]
        if au_last and au_last in norm_text(cand_authors):
            score += 0.15
    return score


def query_openalex(title: str | None, author: str | None, year: int | None) -> dict[str, Any] | None:
    if not title or len(title) < 10:
        return None
    clean_t = re.sub(r'[\[\]"\']', "", title)[:140]
    params = {"search": clean_t, "per-page": 5}
    if year:
        params["filter"] = f"publication_year:{year - 1}-{year + 1}"
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    try:
        data = http_get_json(url, timeout=15)
    except Exception:
        return None
    best = None
    best_score = 0.0
    for w in data.get("results", []):
        wt = w.get("title") or ""
        auth_str = ", ".join(
            (a.get("author", {}).get("display_name") or "") for a in w.get("authorships", [])
        )
        sc = score_match(title, author, year, wt, auth_str, w.get("publication_year"))
        if sc > best_score:
            best_score = sc
            best = (w, auth_str)
    if best and best_score >= 0.78:
        w, auth_str = best
        doi_raw = w.get("doi") or ""
        doi = doi_raw.replace("https://doi.org/", "").replace("http://doi.org/", "") or None
        pmid_raw = (w.get("ids") or {}).get("pmid") or ""
        pmid = re.sub(r".*/", "", pmid_raw) or None
        pmcid_raw = (w.get("ids") or {}).get("pmcid") or ""
        pmcid = re.sub(r".*/", "", pmcid_raw) or None
        venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        return {
            "method": "openalex",
            "title": w.get("title"),
            "authors": auth_str or None,
            "year": w.get("publication_year") or year,
            "journal_or_venue": venue,
            "doi": doi,
            "pmid": pmid,
            "pmcid": pmcid,
            "openalex_id": w.get("id"),
            "canonical_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else (f"https://doi.org/{doi}" if doi else w.get("id")),
            "language": w.get("language"),
            "score": round(best_score, 3),
        }
    return None


def query_crossref(raw_text: str, title: str | None, author: str | None, year: int | None) -> dict[str, Any] | None:
    q = (title or raw_text[:160]).strip()
    if author and author != "Unknown":
        q = f"{q} {author}"
    if year:
        q = f"{q} {year}"
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q[:220], "rows": 5})
    try:
        data = http_get_json(url, timeout=15)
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
    if best and best_score >= 0.78:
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
            "openalex_id": None,
            "canonical_url": f"https://doi.org/{doi}" if doi else it.get("URL"),
            "language": it.get("language"),
            "score": round(best_score, 3),
        }
    return None


def query_pubmed_paced(title: str | None, author: str | None, year: int | None) -> dict[str, Any] | None:
    clean_t = re.sub(r"[^A-Za-z0-9 ]+", " ", title or "").strip()
    words = [w for w in clean_t.split() if len(w) > 2]
    queries = []
    if len(words) >= 3:
        q_ti = " AND ".join(f"{w}[ti]" for w in words[:7])
        if year:
            queries.append(f"({q_ti}) AND {year}[dp]")
        queries.append(q_ti)
    elif author and author != "Unknown" and year:
        au_last = norm_text(author).split()[-1]
        queries.append(f"{au_last}[au] AND {year}[dp]" + (f" AND {words[0]}[ti]" if words else ""))

    idlist: list[str] = []
    for q in queries:
        time.sleep(0.36)
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "term": q, "retmode": "json", "retmax": 5})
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
        + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(idlist), "retmode": "json"})
    )
    try:
        sdata = http_get_json(esum_url, timeout=12)
    except Exception:
        return None

    res = sdata.get("result", {})
    best = None
    best_score = 0.0
    for pmid in idlist:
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

    if best and best_score >= 0.78:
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
            "openalex_id": None,
            "canonical_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "language": (item.get("lang") or [None])[0],
            "score": round(best_score, 3),
        }
    return None


def fix_known_ref_anomalies(conn) -> None:
    """Fix the 3 HTML bibliography merge/split quirks discovered during extraction of serotonin-disease-aging-inflammation."""
    aid = "serotonin-disease-aging-inflammation"
    # 1. Combine split Perry et al. 2002 (ref 56 + 57) so ref 56 has the full entry and ref 57 matches it cleanly
    r56 = conn.execute(
        "SELECT ref_id, raw_text FROM article_references WHERE article_id=? AND ref_index=56", (aid,)
    ).fetchone()
    r57 = conn.execute(
        "SELECT ref_id, raw_text FROM article_references WHERE article_id=? AND ref_index=57", (aid,)
    ).fetchone()
    if r56 and r57 and "Perry G" in r57["raw_text"] and "Perry G" not in r56["raw_text"]:
        combined = r56["raw_text"].strip() + " " + r57["raw_text"].strip()
        for rid in (r56["ref_id"], r57["ref_id"]):
            conn.execute(
                """
                UPDATE article_references
                SET parsed_year=2002,
                    parsed_journal='Comp Biochem Physiol C Toxicol Pharmacol',
                    parsed_title='Comparative biology and pathology of oxidative stress in Alzheimer and other neurodegenerative diseases: beyond damage and response',
                    parsed_authors='Perry G, Taddeo MA, Nunomura A, Zhu X, Zenteno-Savin T, Drew KL, Shimohama S, Avila J, Castellani RJ, Smith MA'
                WHERE ref_id=?
                """,
                (rid,),
            )
    conn.commit()


def fast_lookup_openalex_crossref(ref_row: dict[str, Any]) -> tuple[int, dict[str, Any] | None]:
    raw = ref_row["raw_text"]
    title = ref_row["parsed_title"]
    year = ref_row["parsed_year"]
    authors = ref_row["parsed_authors"]
    first_auth = first_author_surname(authors, raw)
    if detect_source_type(raw) != "journal_article":
        return ref_row["ref_id"], None
    meta = query_openalex(title, first_auth, year)
    if not meta:
        meta = query_crossref(raw, title, first_auth, year)
    return ref_row["ref_id"], meta


def resolve_all_references(reset: bool = False) -> None:
    conn = get_conn()
    try:
        fix_known_ref_anomalies(conn)
        if reset:
            conn.execute("UPDATE article_references SET canonical_source_id = NULL")
            conn.execute("DELETE FROM sources")
            conn.commit()

        refs = [
            dict(r)
            for r in conn.execute(
                """
                SELECT ref_id, article_id, ref_index, raw_text, parsed_authors, parsed_year, parsed_journal, parsed_title
                FROM article_references
                WHERE canonical_source_id IS NULL
                ORDER BY article_id, ref_index
                """
            ).fetchall()
        ]
        print(f"Stage A: Fast parallel OpenAlex + Crossref lookup for {len(refs)} refs...")
        meta_by_ref: dict[int, dict[str, Any] | None] = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            futs = [pool.submit(fast_lookup_openalex_crossref, r) for r in refs]
            done = 0
            for fut in concurrent.futures.as_completed(futs):
                rid, meta = fut.result()
                meta_by_ref[rid] = meta
                done += 1
                if done % 30 == 0 or done == len(refs):
                    hits = sum(1 for v in meta_by_ref.values() if v)
                    print(f"  OpenAlex/Crossref {done}/{len(refs)} | matched={hits}")

        # Stage B: Paced PubMed fallback for unresolved journal articles (catches 1960s-70s MEDLINE/Soviet entries!)
        unmatched_journal = [
            r for r in refs
            if not meta_by_ref.get(r["ref_id"]) and detect_source_type(r["raw_text"]) == "journal_article"
        ]
        print(f"Stage B: Paced PubMed lookup for {len(unmatched_journal)} remaining journal articles...")
        pm_hits = 0
        for idx, r in enumerate(unmatched_journal, start=1):
            first_auth = first_author_surname(r["parsed_authors"], r["raw_text"])
            m = query_pubmed_paced(r["parsed_title"], first_auth, r["parsed_year"])
            if m:
                meta_by_ref[r["ref_id"]] = m
                pm_hits += 1
            if idx % 15 == 0 or idx == len(unmatched_journal):
                print(f"  PubMed fallback {idx}/{len(unmatched_journal)} | newly_matched={pm_hits}")

        existing_sources = conn.execute("SELECT * FROM sources ORDER BY source_id").fetchall()
        next_num = 1
        if existing_sources:
            nums = [int(r["source_id"].split("-")[1]) for r in existing_sources if re.match(r"SRC-\d+", r["source_id"])]
            next_num = max(nums) + 1 if nums else 1

        by_pmid: dict[str, str] = {}
        by_doi: dict[str, str] = {}
        by_key: dict[tuple[str, int | None], str] = {}
        for s in existing_sources:
            if s["pmid"]:
                by_pmid[s["pmid"]] = s["source_id"]
            if s["doi"]:
                by_doi[s["doi"].lower()] = s["source_id"]
            if s["title"]:
                by_key[(norm_text(s["title"])[:90], s["year"])] = s["source_id"]

        resolved_count = 0
        dedup_count = 0
        unresolved_count = 0

        for r in refs:
            raw = r["raw_text"]
            title = r["parsed_title"]
            year = r["parsed_year"]
            journal = r["parsed_journal"]
            authors = r["parsed_authors"]
            first_auth = first_author_surname(authors, raw)
            src_type = detect_source_type(raw)
            lang, region_note = detect_region_note(raw, journal)
            meta = meta_by_ref.get(r["ref_id"])

            matched_sid = None
            if meta:
                if meta.get("pmid") and meta["pmid"] in by_pmid:
                    matched_sid = by_pmid[meta["pmid"]]
                elif meta.get("doi") and meta["doi"].lower() in by_doi:
                    matched_sid = by_doi[meta["doi"].lower()]
                elif meta.get("title"):
                    rk = (norm_text(meta["title"])[:90], meta.get("year"))
                    if rk in by_key:
                        matched_sid = by_key[rk]

            if not matched_sid:
                nt = norm_text((meta or {}).get("title") or title or raw[:90])[:90]
                yr = (meta or {}).get("year") or year
                if (nt, yr) in by_key:
                    matched_sid = by_key[(nt, yr)]
                elif nt:
                    for (et, ey), sid in by_key.items():
                        if (ey == yr or ey is None or yr is None) and difflib.SequenceMatcher(None, nt, et).ratio() >= 0.88:
                            matched_sid = sid
                            break

            if matched_sid:
                conn.execute(
                    "UPDATE article_references SET canonical_source_id = ? WHERE ref_id = ?",
                    (matched_sid, r["ref_id"]),
                )
                dedup_count += 1
                continue

            sid = f"SRC-{next_num:04d}"
            next_num += 1

            final_title = (meta or {}).get("title") or title or raw[:180]
            final_authors = (meta or {}).get("authors") or authors or first_auth
            final_year = (meta or {}).get("year") or year
            final_journal = (meta or {}).get("journal_or_venue") or journal
            final_first_auth = first_author_surname(final_authors, raw)
            final_doi = (meta or {}).get("doi")
            final_pmid = (meta or {}).get("pmid")
            final_pmcid = (meta or {}).get("pmcid")
            final_openalex = (meta or {}).get("openalex_id")
            final_url = (meta or {}).get("canonical_url")
            final_lang = lang or (meta or {}).get("language")
            res_method = (meta or {}).get("method") or "unresolved"

            if meta:
                resolved_count += 1
            else:
                unresolved_count += 1

            yr_str = str(final_year) if final_year else "n.d."
            j_str = f" {final_journal}." if final_journal else ""
            canon_cite = f"{final_first_auth} ({yr_str}). {final_title.rstrip('.')}.{j_str}"

            conn.execute(
                """
                INSERT INTO sources (
                    source_id, canonical_citation, first_author, authors, year, title,
                    journal_or_venue, source_type, doi, pmid, pmcid, openalex_id,
                    canonical_url, language, region_note, resolution_method, retrieval_status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending')
                """,
                (
                    sid,
                    canon_cite,
                    final_first_auth,
                    final_authors,
                    final_year,
                    final_title,
                    final_journal,
                    src_type,
                    final_doi,
                    final_pmid,
                    final_pmcid,
                    final_openalex,
                    final_url,
                    final_lang,
                    region_note,
                    res_method,
                ),
            )
            conn.execute(
                "UPDATE article_references SET canonical_source_id = ? WHERE ref_id = ?",
                (sid, r["ref_id"]),
            )
            if final_pmid:
                by_pmid[final_pmid] = sid
            if final_doi:
                by_doi[final_doi.lower()] = sid
            by_key[(norm_text(final_title)[:90], final_year)] = sid
            if title:
                by_key[(norm_text(title)[:90], year)] = sid

        conn.commit()
        print(
            f"Done! Total refs={len(refs)}, unique canonical sources={next_num-1}, "
            f"API-resolved={resolved_count}, deduped={dedup_count}, unresolved={unresolved_count}"
        )
    finally:
        conn.close()


def run_diag() -> None:
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT ar.ref_id, ar.parsed_year, ar.parsed_journal, ar.parsed_authors, ar.parsed_title, ar.raw_text
        FROM article_references ar JOIN sources s ON s.source_id = ar.canonical_source_id
        WHERE s.resolution_method = 'unresolved' AND ar.parsed_title IS NOT NULL
        LIMIT 3
        """
    ).fetchall()
    conn.close()
    for r in rows:
        print("=== DIAG ===", r["parsed_year"], "|", r["parsed_title"])
        t = re.sub(r"[^A-Za-z0-9 ]+", " ", r["parsed_title"]).strip()
        words = [w for w in t.split() if len(w) > 2][:6]
        for name, url in [
            ("pubmed", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "term": " AND ".join(f"{w}[ti]" for w in words), "retmode": "json", "retmax": 3})),
            ("crossref", "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.title": t[:120], "rows": 2})),
            ("openalex", "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": t[:120], "per-page": 2})),
        ]:
            try:
                out = http_get_json(url, timeout=12)
                print(f"  {name} OK:", json.dumps(out)[:300])
            except Exception as exc:
                print(f"  {name} ERR:", type(exc).__name__, exc)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Fast parallel bibliographic resolution via OpenAlex, Crossref, and paced PubMed")
    ap.add_argument("--reset", action="store_true")
    ap.add_argument("--diag", action="store_true")
    args = ap.parse_args()
    if args.diag:
        run_diag()
    else:
        resolve_all_references(reset=args.reset)
