from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import urllib.parse

USER_AGENT = "RayPeatAuditBot/1.0 (mailto:local-research@example.org)"


def check_pmids(pmids: set[str]) -> tuple[set[str], set[str]]:
    """Verify PMIDs via PubMed esummary and also collect their verified canonical DOIs."""
    if not pmids:
        return set(), set()
    valid: set[str] = set()
    verified_dois: set[str] = set()
    pl = sorted(pmids)
    for i in range(0, len(pl), 40):
        chunk = pl[i : i + 40]
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "json"})
        )
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", "20", "-A", USER_AGENT, url],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout).get("result", {})
        for p in chunk:
            rec = data.get(p)
            if isinstance(rec, dict) and rec.get("title"):
                valid.add(p)
                for aid in rec.get("articleids") or []:
                    if aid.get("idtype") == "doi" and aid.get("value"):
                        verified_dois.add(aid["value"].strip().lower())
    return valid, verified_dois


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


def validate_file(path: pathlib.Path) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    verdicts = data if isinstance(data, list) else data.get("verdicts", [data])
    pmids: set[str] = set()
    dois: set[str] = set()
    for v in verdicts:
        for ev in v.get("evidence") or []:
            if ev.get("pmid"):
                pmids.add(str(ev["pmid"]).strip())
            if ev.get("doi"):
                dois.add(str(ev["doi"]).strip())

    valid_pmids, pubmed_verified_dois = check_pmids(pmids)
    bad_pmids = pmids - valid_pmids
    bad_dois = set()
    for d in sorted(dois):
        if d.lower() in pubmed_verified_dois:
            continue
        if not check_doi(d):
            bad_dois.add(d)

    if bad_pmids or bad_dois:
        print(f"ID VALIDATION FAILED for {path.name}:")
        if bad_pmids:
            print("  Invalid PMIDs:", sorted(bad_pmids))
        if bad_dois:
            print("  Invalid DOIs:", sorted(bad_dois))
        return 1

    for v in verdicts:
        for ev in v.get("evidence") or []:
            if ev.get("pmid") or ev.get("doi"):
                ev["doi_pmid_validated"] = True
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ID VALIDATION PASSED for {path.name}: {len(valid_pmids)} PMIDs, {len(dois)} DOIs verified live.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Verify all PMIDs and DOIs in a staged verdicts JSON against live PubMed/OpenAlex/Crossref")
    ap.add_argument("--file", required=True)
    args = ap.parse_args()
    sys.exit(validate_file(pathlib.Path(args.file)))
