from __future__ import annotations

import argparse
import json
import pathlib
import re
import sqlite3
import subprocess
import sys
import unicodedata
import urllib.parse
from typing import Any

USER_AGENT = "RayPeatAuditBot/1.0 (mailto:local-research@example.org)"

# Generic words in author prefixes / labels that must never count as a standalone match
GENERIC_TOKENS = {
    "et", "al", "and", "the", "for", "with", "from", "study", "group", "trial",
    "investigators", "collaborators", "collaboration", "consortium", "panel",
    "committee", "working", "research", "project", "network", "writing", "task",
    "force", "authors", "society", "association", "academy", "college", "center",
    "centre", "institute", "national", "international", "american", "european",
    "world", "health", "organization", "food", "drug", "administration", "cancer",
    "heart", "lung", "blood", "clinical", "medical", "journal", "review", "report",
    "panel", "board", "agency", "department", "office", "service", "services",
}


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def _extract_author_prefix(label: str) -> str:
    """Take ONLY the author/group portion before the publication year, excluding the journal name."""
    parts = re.split(r"\b(?:18|19|20)\d\d\b", label, maxsplit=1)
    prefix = parts[0] if len(parts) > 1 else label.split(",")[0]
    return prefix.strip(" ,;()-:")


def check_pmids(pmids: set[str]) -> tuple[dict[str, dict[str, Any]], set[str]]:
    """Verify PMIDs via PubMed esummary, returning metadata (title, authors, collective names, year) and DOIs."""
    if not pmids:
        return {}, set()
    meta: dict[str, dict[str, Any]] = {}
    verified_dois: set[str] = set()
    pl = sorted(pmids)
    for i in range(0, len(pl), 80):
        chunk = pl[i : i + 80]
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "json"})
        )
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "25", "-A", USER_AGENT, url],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout).get("result", {})
        for p in chunk:
            rec = data.get(p)
            if isinstance(rec, dict) and rec.get("title"):
                pubdate = str(rec.get("pubdate") or rec.get("epubdate") or "")
                yr_m = re.search(r"(18|19|20)\d\d", pubdate)
                pub_year = int(yr_m.group(0)) if yr_m else None
                auth_names: list[str] = []
                collective_names: list[str] = []
                for a in rec.get("authors") or []:
                    if not isinstance(a, dict):
                        continue
                    nm = str(a.get("name") or "").strip()
                    if not nm:
                        continue
                    if a.get("authtype") == "CollectiveName":
                        collective_names.append(nm)
                    else:
                        auth_names.append(nm)
                sfa = str(rec.get("sortfirstauthor") or "")
                meta[p] = {
                    "title": rec.get("title", ""),
                    "pub_year": pub_year,
                    "sortfirstauthor": sfa,
                    "authors": auth_names,
                    "collective_names": collective_names,
                    "source": rec.get("source", ""),
                }
                for aid in rec.get("articleids") or []:
                    if aid.get("idtype") == "doi" and aid.get("value"):
                        verified_dois.add(aid["value"].strip().lower())
    return meta, verified_dois


def check_label_concordance(label: str, rec: dict[str, Any]) -> tuple[bool, str]:
    """Strictly verify year (±1 yr epub tolerance) and pre-year author/group prefix against PubMed esummary."""
    if not label:
        return True, ""
    issues: list[str] = []

    # 1. Year check (±1 yr tolerance for epub vs print date)
    lbl_years = [int(y) for y in re.findall(r"\b((?:18|19|20)\d\d)\b", label)]
    pub_yr = rec.get("pub_year")
    if pub_yr and lbl_years:
        if not any(abs(y - pub_yr) <= 1 for y in lbl_years):
            issues.append(f"year mismatch (label={lbl_years}, pubmed={pub_yr})")

    # 2. Strict pre-year author prefix check (never matches against the journal name!)
    prefix = _extract_author_prefix(label)
    prefix_tokens = [t for t in _norm(prefix).split() if len(t) >= 2 and t not in GENERIC_TOKENS]
    prefix_set = set(prefix_tokens)

    # Build authoritative surname tokens from PubMed personal authors
    surname_tokens: set[str] = set()
    for a in ([rec.get("sortfirstauthor", "")] + list(rec.get("authors") or [])):
        toks = _norm(a).split()
        if not toks:
            continue
        # PubMed personal author format: "Surname AB" or "van der Surname AB" -> all tokens except trailing initials
        if len(toks) >= 2 and len(toks[-1]) <= 3 and re.fullmatch(r"[a-z]{1,3}", toks[-1]):
            name_parts = toks[:-1]
        else:
            name_parts = toks
        for part in name_parts:
            if len(part) >= 2 and part not in GENERIC_TOKENS:
                surname_tokens.add(part)
        # Also add concatenated compound surname (e.g., "delahunt", "vanderploeg", "schmid schonbein")
        if len(name_parts) >= 2:
            surname_tokens.add("".join(name_parts))

    # Collective/group author tokens from PubMed CollectiveName
    collective_tokens: set[str] = set()
    for cn in rec.get("collective_names") or []:
        for t in _norm(cn).split():
            if len(t) >= 2 and t not in GENERIC_TOKENS:
                collective_tokens.add(t)

    matched = bool(prefix_set & surname_tokens) or bool(prefix_set & collective_tokens)

    # Also allow concatenated prefix match (e.g., "VanderPloeg" vs "Vander Ploeg" or hyphenated names)
    if not matched and prefix_tokens:
        joined_prefix = "".join(prefix_tokens)
        if any(len(st) >= 4 and st in joined_prefix for st in surname_tokens):
            matched = True

    # Only if PubMed lists NO personal authors OR has a CollectiveName / trial-acronym prefix (all-caps token in prefix),
    # allow matching a distinctive non-generic token from the pre-year prefix against the paper title (never journal name).
    if not matched and prefix_set:
        has_group_marker = bool(
            rec.get("collective_names")
            or not rec.get("authors")
            or re.search(r"\b[A-Z]{2,}\b", prefix)
            or re.search(r"\b(Group|Trial|Study|Collaboration|Consortium|Committee|Panel|Task Force|Investigators|Declaration|Statement|Guidelines?|FDA|WHO|IARC|EFSA|NIH|USPSTF|NTP|EPA)\b", prefix, re.I)
        )
        if has_group_marker:
            title_tokens = {t for t in _norm(rec.get("title", "")).split() if len(t) >= 3 and t not in GENERIC_TOKENS}
            if prefix_set & title_tokens:
                matched = True

    if prefix_set and not matched:
        issues.append(
            f"author mismatch (prefix='{prefix[:55]}', pubmed_first='{rec.get('sortfirstauthor')}', "
            f"collective={rec.get('collective_names')[:1]})"
        )

    return (len(issues) == 0), "; ".join(issues)


def check_doi(doi: str) -> bool:
    oa_url = "https://api.openalex.org/works/https://doi.org/" + urllib.parse.quote(doi, safe="/")
    try:
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "12", "-A", USER_AGENT, oa_url],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        if data.get("id"):
            return True
    except Exception:
        pass
    pm_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "term": f"{doi}[doi]", "retmode": "json", "retmax": 1}
    )
    try:
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "12", "-A", USER_AGENT, pm_url],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        if data.get("esearchresult", {}).get("idlist"):
            return True
    except Exception:
        pass
    cr_url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    try:
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "12", "-A", USER_AGENT, cr_url],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        return data.get("status") == "ok"
    except Exception:
        return False


def validate_file(path: pathlib.Path, strict_concordance: bool = True) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    verdicts = data if isinstance(data, list) else data.get("verdicts", [data])
    pmids: set[str] = set()
    dois: set[str] = set()
    ev_pairs: list[tuple[str, str, str]] = []
    for v in verdicts:
        cid = v.get("claim_id", "?")
        for ev in v.get("evidence") or []:
            if ev.get("pmid"):
                p = str(ev["pmid"]).strip()
                pmids.add(p)
                ev_pairs.append((cid, p, str(ev.get("citation_label") or "")))
            if ev.get("doi"):
                dois.add(str(ev["doi"]).strip())

    pmid_meta, pubmed_verified_dois = check_pmids(pmids)
    bad_pmids = pmids - set(pmid_meta.keys())
    bad_dois = set()
    for d in sorted(dois):
        if d.lower() in pubmed_verified_dois:
            continue
        if not check_doi(d):
            bad_dois.add(d)

    concordance_warnings: list[str] = []
    for cid, p, lbl in ev_pairs:
        if p in pmid_meta:
            ok, msg = check_label_concordance(lbl, pmid_meta[p])
            if not ok:
                concordance_warnings.append(f"{cid} PMID:{p}: {msg}")

    if bad_pmids or bad_dois or (strict_concordance and concordance_warnings):
        print(f"ID VALIDATION FAILED for {path.name}:")
        if bad_pmids:
            print("  Invalid PMIDs:", sorted(bad_pmids))
        if bad_dois:
            print("  Invalid DOIs:", sorted(bad_dois))
        if concordance_warnings:
            print(f"  Label/PMID concordance mismatches ({len(concordance_warnings)}):")
            for w in concordance_warnings[:30]:
                print("   -", w)
        return 1

    for v in verdicts:
        for ev in v.get("evidence") or []:
            if ev.get("pmid") or ev.get("doi"):
                ev["doi_pmid_validated"] = True
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"ID VALIDATION PASSED for {path.name}: {len(pmid_meta)} PMIDs (existence + strict author-prefix/year concordant), "
        f"{len(dois)} DOIs verified live."
    )
    return 0


def validate_database(db_path: pathlib.Path, sample: int = 0, seed: int = 42) -> int:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "SELECT claim_id, pmid, citation_label FROM verification_evidence WHERE pmid IS NOT NULL AND TRIM(pmid) != ''"
        ).fetchall()
        if sample > 0 and sample < len(rows):
            import random
            rng = random.Random(seed)
            rows = rng.sample(rows, sample)
        pmids = {str(r["pmid"]).strip() for r in rows}
        pmid_meta, _ = check_pmids(pmids)
        bad_pmids = pmids - set(pmid_meta.keys())
        mismatches = []
        for r in rows:
            p = str(r["pmid"]).strip()
            if p in pmid_meta:
                ok, msg = check_label_concordance(r["citation_label"] or "", pmid_meta[p])
                if not ok:
                    mismatches.append((r["claim_id"], p, msg))
        seed_note = f", seed={seed}" if sample > 0 else ""
        print(
            f"Checked {len(rows)} DB evidence rows ({len(pmids)} unique PMIDs{seed_note}): "
            f"{len(bad_pmids)} missing PMIDs, {len(mismatches)} strict author-prefix/year concordance flags."
        )
        for cid, p, msg in mismatches[:40]:
            print(f"  FLAG {cid} PMID:{p}: {msg}")
        return 1 if bad_pmids else 0
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description="Verify PMIDs/DOIs (existence AND strict pre-year author/year label concordance) in staged JSON or audit.sqlite"
    )
    ap.add_argument("--file", help="Staged verdicts JSON file to validate")
    ap.add_argument("--check-db", action="store_true", help="Validate verification_evidence PMIDs & labels directly in _data/audit.sqlite")
    ap.add_argument("--sample", type=int, default=0, help="Optional random sample size for --check-db (0 = all rows)")
    ap.add_argument("--seed", type=int, default=42, help="Random seed used with --sample (default: 42)")
    args = ap.parse_args()
    if args.check_db:
        db = pathlib.Path(__file__).resolve().parent.parent / "_data" / "audit.sqlite"
        sys.exit(validate_database(db, sample=args.sample, seed=args.seed))
    if not args.file:
        ap.error("Provide --file or --check-db")
    sys.exit(validate_file(pathlib.Path(args.file)))
