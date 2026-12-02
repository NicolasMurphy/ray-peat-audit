from __future__ import annotations

import html
import json
import pathlib
import re
from typing import Any

from init_db import ROOT, get_conn


def clean_mojibake(text: str) -> str:
    """Repair Ray Peat site's broken replacement sequences (literal ï¿½) into clean ASCII punctuation."""
    # Common patterns on raypeat.com:
    # - © Ray Peat -> ï¿½ Ray Peat
    text = re.sub(r"ï¿½\s*(?=Ray Peat)", "© ", text)
    # - contractions like donï¿½t, arenï¿½t, isnï¿½t, itï¿½s, brainï¿½s, canï¿½t, wonï¿½t, didnï¿½t
    text = re.sub(r"(?<=[A-Za-z])ï¿½(?=[A-Za-z])", "'", text)
    # - numeric range like 117ï¿½20
    text = re.sub(r"(?<=\d)ï¿½(?=\d)", "-", text)
    # - em-dash surrounded by spaces or words
    text = re.sub(r"\s+ï¿½\s+", " — ", text)
    # - opening / closing quotes
    text = re.sub(r'(^|[\s(\[])ï¿½(?=[A-Za-z0-9"\'])', r'\1"', text)
    text = re.sub(r'(?<=[A-Za-z0-9.,!?;:])ï¿½(?=[\s.,!?;:\)\]]|$)', '"', text)
    # Fallback for any residual ï¿½
    text = text.replace("ï¿½", "'")
    return text


def strip_tags(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = s.replace("\xa0", " ")
    s = clean_mojibake(s)
    s = re.sub(r"[ \t\r\n]+", " ", s).strip()
    return s


# Pattern detecting a new PubMed-like citation glued inside a single line after a period:
# e.g. "... Sadeko MKh. Headache. 2006 Sep;46(8):1230-45." or "... Cloninger CR. JAMA. 1962 Jul 28;181:318-21."
GLUED_CITE_RE = re.compile(
    r"(?<=\.)\s+(?=[A-Z][A-Za-z .&\-]{1,45}?\s+(?:18|19|20)\d{2}\s*(?:[A-Z][a-z]{2}(?:-[A-Z][a-z]{2})?(?:\s+\d{1,2})?)?[;:,]\s*\d+)"
)


def split_glued_references(entry: str) -> list[str]:
    """Split cases where two citations appear in one paragraph with no <br> between them."""
    parts = [entry]
    out: list[str] = []
    for part in parts:
        # Don't split inside a quoted abstract excerpt
        # Only split outside quotes (even number of quotes before split point)
        cuts: list[int] = []
        for m in GLUED_CITE_RE.finditer(part):
            prefix = part[: m.start()]
            # Must be past the first 50 chars so we don't split the first citation's own journal+year
            if m.start() < 50:
                continue
            if prefix.count('"') % 2 == 0:
                cuts.append(m.start())
        if not cuts:
            out.append(part)
        else:
            prev = 0
            for c in cuts:
                seg = part[prev:c].strip()
                if seg:
                    out.append(seg)
                prev = c
            tail = part[prev:].strip()
            if tail:
                out.append(tail)
    return out


def parse_citation_fields(raw: str) -> dict[str, Any]:
    """Best-effort parse of year, journal, title, and authors from a Peat bibliography entry."""
    years = [int(y) for y in re.findall(r"\b(18[5-9]\d|19\d\d|20[0-2]\d)\b", raw[:260])]
    year = years[0] if years else None
    if year is None:
        all_years = [int(y) for y in re.findall(r"\b(18[5-9]\d|19\d\d|20[0-2]\d)\b", raw)]
        year = all_years[0] if all_years else None

    journal = None
    title = None
    authors = None

    # Format 1 (PubMed Journal-first): "Journal. YYYY Mon DD;Vol(Issue):Pages. Title. Authors."
    m = re.match(
        r"^(?P<journal>[A-Za-z][A-Za-z0-9 .&\-:/()]{1,65}?)\.?\s+"
        r"(?P<year>(?:18|19|20)\d{2})\b[^;:,]{0,30}[;:,]\s*"
        r"(?:[A-Za-z0-9\-\(\) ]{1,30}:\s*[A-Za-z0-9\-]+|[A-Za-z0-9\-\(\)]+)\.?\s*"
        r"(?P<rest>.+)$",
        raw,
    )
    if m and not re.match(r"^[A-Z][a-zA-Z'\-]+\s+[A-Z]{1,3};", raw):
        journal = m.group("journal").strip(" .,")
        year = int(m.group("year"))
        rest = m.group("rest").strip()
        # Strip any residual leading page-number token like "73-8. " or "S323-S328. "
        rest = re.sub(r"^[A-Za-z]?\d+[A-Za-z]?(?:-[A-Za-z]?\d+[A-Za-z]?)?\.?\s+", "", rest)
        q_idx = rest.find('"')
        head = rest[:q_idx].strip() if q_idx > 25 else rest
        bm = re.match(r"^(\[[^\]]+\][.?]?)\s*(?:\[Article in [^\]]+\]\.?\s*)?(.*)$", head)
        if bm:
            title = bm.group(1).strip(" .")
            authors = bm.group(2).strip(" .,")[:220] or None
        else:
            sm = re.split(r"[.?](?=\s*[A-Z][a-zA-Z'\-]+(?:\s+[A-Z]{1,4}\b|,))", head, maxsplit=1)
            if len(sm) == 2:
                title = sm[0].strip(" .")
                authors = sm[1].strip(" .,")[:220] or None
            else:
                title = head[:240].strip(" .")
    else:
        # Format 2 (MEDLINE Author-first): "Author1 AB; Author2 CD. Title. Journal, YYYY Mon, Vol(Issue):Pages."
        m_au = re.match(
            r"^(?P<authors>(?:[A-Z][a-zA-Z'\-]+\s+[A-Za-z]{1,4}(?:\s*;\s*|\s*,\s*))+[A-Z][a-zA-Z'\-]+\s+[A-Za-z]{1,4}|[A-Z][a-zA-Z'\-]+\s+[A-Za-z]{1,4})\.\s*"
            r"(?P<title>(?:\[[^\]]+\]|[^.?]+))[.?]\s*"
            r"(?P<journal>[^,]+),\s*(?P<year>(?:18|19|20)\d{2})\b",
            raw,
        )
        if m_au:
            authors = m_au.group("authors").strip(" .,;")
            title = m_au.group("title").strip(" .")
            journal = m_au.group("journal").strip(" .,")
            year = int(m_au.group("year"))
        else:
            # Format 3: "Journal Vol (Year): Pages. Title, Authors"
            m2 = re.match(
                r"^(?P<journal>[A-Za-z .&\-]+?)\s+\d+\s*\((?P<year>\d{4})\)\s*[:;]\s*[\d\-]+\.?\s*(?P<rest>.+)$",
                raw,
            )
            if m2:
                journal = m2.group("journal").strip(" .,")
                year = int(m2.group("year"))
                title = m2.group("rest").strip()[:240]

    return {
        "parsed_year": year,
        "parsed_journal": journal,
        "parsed_title": title,
        "parsed_authors": authors,
    }


def extract_content_window(html_text: str) -> str:
    # Narrow to main content area
    start_m = re.search(r"A\s*R\s*T\s*I\s*C\s*L\s*E", html_text)
    if start_m:
        html_text = html_text[start_m.end() :]
    else:
        body_m = re.search(r"<body[^>]*>", html_text, re.I)
        if body_m:
            html_text = html_text[body_m.end() :]

    end_m = re.search(r"<!--\s*START FOOTER\s*-->|\^\^\^\s*Top\s*\^\^\^", html_text, re.I)
    if end_m:
        html_text = html_text[: end_m.start()]
    return html_text


def parse_article_html(article_id: str, html_text: str) -> dict[str, Any]:
    window = extract_content_window(html_text)

    # Locate standalone reference section heading robustly across varied HTML wrappers
    ref_matches = list(
        re.finditer(
            r"(?:>|\n|&nbsp;|\s)(?:<[^>]{1,120}>\s*)*"
            r"(REFERENCES|SOME NOTES AND SOURCES|BIBLIOGRAPHY|References)\s*:?"
            r"(?:\s*</[^>]{1,40}>)*"
            r"(?=\s|&nbsp;|<|$)",
            window,
        )
    )
    min_pos = int(len(window) * 0.20)
    valid_refs = [m for m in ref_matches if m.start() >= min_pos]
    # Filter out false hits where lowercase 'References' appears mid-sentence (preceded by a lowercase word)
    clean_refs = []
    for m in valid_refs:
        if m.group(1).isupper():
            clean_refs.append(m)
        else:
            prev_txt = strip_tags(window[max(0, m.start() - 30) : m.start()])
            if not prev_txt or prev_txt[-1] in ".!?:;":
                clean_refs.append(m)
    upper_refs = [m for m in clean_refs if m.group(1).isupper()]
    ref_div = upper_refs[0] if upper_refs else (clean_refs[0] if clean_refs else None)
    if ref_div:
        body_html = window[: ref_div.start()]
        refs_html = window[ref_div.end() :]
        refs_heading = ref_div.group(1)
    else:
        body_html = window
        refs_html = ""
        refs_heading = None

    # Split body into paragraphs on </p>, <p...>, or double <br>
    body_chunks = re.split(r"(?:</p\s*>|<p\b[^>]*>|<br\s*/?>\s*(?:&nbsp;|\s)*<br\s*/?>)", body_html, flags=re.I)
    body_paragraphs: list[dict[str, Any]] = []
    idx = 0
    for ch in body_chunks:
        t = strip_tags(ch)
        if not t:
            continue
        # Skip boilerplate nav/footer/copyright lines
        if re.match(r"^(Home\s+Articles|©\s*Ray Peat|RayPeat\.com|All Rights Reserved|\^\^\^)", t, re.I):
            continue
        body_paragraphs.append({"index": idx, "text": t})
        idx += 1

    # Split references section:
    # Notice some articles use <p> per ref, some use <br><br>, and serotonin-depression-aggression uses single <br>!
    # First trim trailing copyright footer
    refs_html = re.sub(r"(?:©|&copy;|ï¿½)\s*Ray Peat[\s\S]*$", "", refs_html, flags=re.I)

    # Decide whether refs_html uses <p>, <blockquote>, <br><br>, or single <br> between entries
    p_count = len(re.findall(r"<(?:p|blockquote)\b", refs_html, re.I))
    brbr_count = len(re.findall(r"<br\s*/?>\s*(?:&nbsp;|\s)*<br\s*/?>", refs_html, re.I))
    single_br_count = len(re.findall(r"<br\s*/?>", refs_html, re.I))

    if p_count >= 10:
        raw_ref_chunks = re.split(r"(?:</(?:p|blockquote)\s*>|<(?:p|blockquote)\b[^>]*>)", refs_html, flags=re.I)
    elif brbr_count >= 15:
        # Also split single <br> when a new citation clearly starts on the next line (like Bethea -> Bowman)
        raw_ref_chunks = re.split(r"(?:<br\s*/?>\s*(?:&nbsp;|\s)*<br\s*/?>|</p\s*>|<p\b[^>]*>)", refs_html, flags=re.I)
        expanded: list[str] = []
        for ch in raw_ref_chunks:
            sub = re.split(r"<br\s*/?>", ch, flags=re.I)
            cur = ""
            for s in sub:
                st = strip_tags(s)
                if not st:
                    continue
                # If cur already has a citation (a year) and st starts a new citation/book, split
                if cur and re.search(r"\b(18|19|20)\d{2}\b", cur) and re.search(r"\b(18|19|20)\d{2}\b", st) and len(st) > 40:
                    expanded.append(cur)
                    cur = st
                else:
                    cur = (cur + " " + st).strip() if cur else st
            if cur:
                expanded.append(cur)
        raw_ref_chunks = expanded
    elif single_br_count >= 10:
        raw_ref_chunks = re.split(r"(?:<br\s*/?>|</p\s*>|<p\b[^>]*>)", refs_html, flags=re.I)
    else:
        raw_ref_chunks = re.split(r"(?:</p\s*>|<p\b[^>]*>|<br\s*/?>)", refs_html, flags=re.I)

    notes: list[str] = []
    references: list[dict[str, Any]] = []
    for ch in raw_ref_chunks:
        t = strip_tags(ch)
        if not t or len(t) < 12:
            continue
        if re.match(r"^(©\s*Ray Peat|All Rights Reserved|www\.RayPeat\.com)", t, re.I):
            continue
        if re.match(r"^\*?\s*Note\s*\d+\s*:", t, re.I):
            notes.append(t)
            # Note 2 in serotonin-depression-aggression is actually a US Patent citation! Keep in notes AND references if patent/citation
            if re.search(r"Patent|United States Patent Office", t, re.I):
                references.append(
                    {
                        "raw_text": t,
                        **parse_citation_fields(t),
                    }
                )
            continue
        for sub_ref in split_glued_references(t):
            if len(sub_ref) < 15:
                continue
            references.append(
                {
                    "raw_text": sub_ref,
                    **parse_citation_fields(sub_ref),
                }
            )

    # Number references
    for i, r in enumerate(references, start=1):
        r["ref_index"] = i

    cited_years = [r["parsed_year"] for r in references if r.get("parsed_year") and 1850 <= r["parsed_year"] <= 2026]
    latest_cited_year = max(cited_years) if cited_years else None

    return {
        "article_id": article_id,
        "refs_heading": refs_heading,
        "body_paragraph_count": len(body_paragraphs),
        "body_word_count": sum(len(p["text"].split()) for p in body_paragraphs),
        "reference_count": len(references),
        "latest_cited_year": latest_cited_year,
        "notes": notes,
        "body_paragraphs": body_paragraphs,
        "references": references,
    }


def run() -> None:
    raw_dir = ROOT / "_data" / "raw_html"
    parsed_dir = ROOT / "_data" / "parsed"
    parsed_dir.mkdir(parents=True, exist_ok=True)

    conn = get_conn()
    try:
        rows = conn.execute("SELECT article_id, raw_html_path, extraction_status FROM articles ORDER BY article_id").fetchall()
        total_refs = 0
        total_words = 0
        for row in rows:
            aid = row["article_id"]
            html_path = ROOT / row["raw_html_path"]
            if html_path.suffix.lower() == ".pdf":
                print(f"{aid}: [PDF skipped by HTML parser — will parse via PDF extractor]")
                continue
            parsed = parse_article_html(aid, html_path.read_text(encoding="utf-8"))
            out_path = parsed_dir / f"{aid}.json"
            out_path.write_text(json.dumps(parsed, indent=2, ensure_ascii=False), encoding="utf-8")

            # Preserve existing canonical_source_id links on already-canonicalized articles!
            existing_count = conn.execute(
                "SELECT COUNT(*) FROM article_references WHERE article_id = ? AND canonical_source_id IS NOT NULL",
                (aid,),
            ).fetchone()[0]
            if existing_count == 0:
                conn.execute("DELETE FROM article_references WHERE article_id = ?", (aid,))
                for r in parsed["references"]:
                    conn.execute(
                        """
                        INSERT INTO article_references
                            (article_id, ref_index, raw_text, parsed_authors, parsed_year, parsed_journal, parsed_title)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            aid,
                            r["ref_index"],
                            r["raw_text"],
                            r["parsed_authors"],
                            r["parsed_year"],
                            r["parsed_journal"],
                            r["parsed_title"],
                        ),
                    )
            conn.execute(
                "UPDATE articles SET latest_cited_year = ? WHERE article_id = ?",
                (parsed["latest_cited_year"], aid),
            )
            total_refs += parsed["reference_count"]
            total_words += parsed["body_word_count"]
        conn.commit()
        print(f"Parsed {len(rows)} articles | total_body_words={total_words:,} | total_parsed_refs={total_refs:,}")
    finally:
        conn.close()


if __name__ == "__main__":
    run()
