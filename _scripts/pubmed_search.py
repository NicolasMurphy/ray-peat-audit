from __future__ import annotations

import argparse
import json
import subprocess
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any

USER_AGENT = "RayPeatAuditBot/1.0 (mailto:local-research@example.org)"


def curl_get(url: str, timeout: int = 20) -> str:
    proc = subprocess.run(
        ["curl", "-g", "-sSLf", "--max-time", str(timeout), "-A", USER_AGENT, url],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def search_pubmed(query: str, retmax: int = 8, sort: str = "relevance") -> list[dict[str, Any]]:
    esearch = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "term": query, "retmode": "json", "retmax": retmax, "sort": sort})
    )
    data = json.loads(curl_get(esearch))
    ids = data.get("esearchresult", {}).get("idlist", [])
    if not ids:
        return []
    return fetch_pmids(ids)


def fetch_pmids(pmids: list[str]) -> list[dict[str, Any]]:
    efetch = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
        + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"})
    )
    root = ET.fromstring(curl_get(efetch, timeout=30))
    out: list[dict[str, Any]] = []
    for art in root.findall(".//PubmedArticle"):
        pmid = art.findtext(".//MedlineCitation/PMID", "").strip()
        title_el = art.find(".//ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""
        authors = []
        for au in art.findall(".//AuthorList/Author")[:5]:
            ln = au.findtext("LastName") or au.findtext("CollectiveName") or ""
            ini = au.findtext("Initials") or ""
            if ln:
                authors.append(f"{ln} {ini}".strip())
        journal = art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or ""
        year = art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
        pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
        abs_parts = []
        for ab in art.findall(".//Abstract/AbstractText"):
            lbl = ab.attrib.get("Label")
            txt = "".join(ab.itertext()).strip()
            if txt:
                abs_parts.append(f"{lbl}: {txt}" if lbl else txt)
        doi = None
        pmcid = None
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi" and aid.text:
                doi = aid.text.strip()
            elif aid.attrib.get("IdType") == "pmc" and aid.text:
                pmcid = aid.text.strip()
        out.append(
            {
                "pmid": pmid,
                "doi": doi,
                "pmcid": pmcid,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                "title": title,
                "authors": ", ".join(authors),
                "journal": journal,
                "year": year,
                "pub_types": pub_types,
                "abstract": "\n".join(abs_parts) if abs_parts else None,
            }
        )
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Live PubMed search & abstract retrieval")
    ap.add_argument("--query", help="PubMed search query")
    ap.add_argument("--pmids", help="Comma-separated PMIDs to fetch directly")
    ap.add_argument("--retmax", type=int, default=6)
    ap.add_argument("--sort", default="relevance", choices=["relevance", "pub_date"])
    args = ap.parse_args()
    if args.pmids:
        res = fetch_pmids([p.strip() for p in args.pmids.split(",") if p.strip()])
    elif args.query:
        res = search_pubmed(args.query, retmax=args.retmax, sort=args.sort)
    else:
        raise SystemExit("Provide --query or --pmids")
    print(json.dumps(res, indent=2, ensure_ascii=False))
