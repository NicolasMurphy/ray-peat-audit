from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import time
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any

from init_db import ROOT, get_conn

USER_AGENT = "RayPeatAuditBot/1.0 (mailto:local-research@example.org)"


def curl_get_text(url: str, timeout: int = 25) -> str:
    last_err = None
    for attempt in range(4):
        proc = subprocess.run(
            ["curl", "-g", "-sSLf", "--max-time", str(timeout), "-A", USER_AGENT, url],
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0 and proc.stdout:
            return proc.stdout
        last_err = proc.stderr
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"curl failed after 4 retries: {last_err}")


def fetch_pubmed_batch(pmids: list[str]) -> dict[str, dict[str, Any]]:
    """Batch-fetch PubMed XML records (title, abstract, journal, pubyear, language, MeSH, pubtypes)."""
    out: dict[str, dict[str, Any]] = {}
    batch_size = 40
    for i in range(0, len(pmids), batch_size):
        chunk = pmids[i : i + batch_size]
        url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
            + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})
        )
        xml_txt = curl_get_text(url, timeout=30)
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            pmid_el = art.find(".//MedlineCitation/PMID")
            if pmid_el is None or not pmid_el.text:
                continue
            pmid = pmid_el.text.strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            abs_parts = []
            for ab in art.findall(".//Abstract/AbstractText"):
                lbl = ab.attrib.get("Label")
                txt = "".join(ab.itertext()).strip()
                if txt:
                    abs_parts.append(f"{lbl}: {txt}" if lbl else txt)
            abstract = "\n".join(abs_parts) if abs_parts else None
            lang = art.findtext(".//Language")
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            mesh = [mh.text.strip() for mh in art.findall(".//MeshHeadingList/MeshHeading/DescriptorName") if mh.text]
            journal = art.findtext(".//Journal/Title") or art.findtext(".//Journal/ISOAbbreviation")
            year = art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate")
            doi = None
            pmc = None
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType")
                if t == "doi" and aid.text:
                    doi = aid.text.strip()
                elif t == "pmc" and aid.text:
                    pmc = aid.text.strip()
            out[pmid] = {
                "pmid": pmid,
                "doi": doi,
                "pmcid": pmc,
                "title": title,
                "journal": journal,
                "year": year,
                "language": lang,
                "publication_types": pub_types,
                "mesh_terms": mesh[:15],
                "abstract": abstract,
                "has_abstract": bool(abstract),
            }
        time.sleep(0.4)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Batch-fetch PubMed abstracts/metadata for prioritized sources in dependency order")
    ap.add_argument("--min-claims", type=int, default=1)
    args = ap.parse_args()

    out_dir = ROOT / "_data" / "source_dossiers"
    out_dir.mkdir(parents=True, exist_ok=True)

    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT q.*, s.title, s.authors, s.pmcid, s.canonical_url, s.source_type, s.region_note, s.language
            FROM v_source_priority_queue q
            JOIN sources s ON s.source_id = q.source_id
            WHERE q.dependent_claim_count >= ?
            """,
            (args.min_claims,),
        ).fetchall()

        # Reuse already-cached PubMed XML payloads on disk so we only fetch newly resolved PMIDs
        pm_data: dict[str, dict[str, Any]] = {}
        missing_pmids: list[str] = []
        for r in rows:
            if not r["pmid"]:
                continue
            dp = out_dir / f"{r['source_id']}.json"
            if dp.exists():
                try:
                    cached = json.loads(dp.read_text(encoding="utf-8"))
                    if cached.get("pubmed") and cached["pubmed"].get("pmid") == r["pmid"]:
                        pm_data[r["pmid"]] = cached["pubmed"]
                        continue
                except Exception:
                    pass
            missing_pmids.append(r["pmid"])
        missing_pmids = sorted(set(missing_pmids))
        print(f"Batch-fetching PubMed XML for {len(missing_pmids)} new PMIDs ({len(pm_data)} cached) across {len(rows)} prioritized sources...")
        if missing_pmids:
            pm_data.update(fetch_pubmed_batch(missing_pmids))

        dossiers = []
        with_abs = 0
        no_abs_pmid = 0
        no_pmid = 0
        for r in rows:
            sid = r["source_id"]
            pinfo = pm_data.get(r["pmid"]) if r["pmid"] else None
            if pinfo and pinfo.get("has_abstract"):
                with_abs += 1
            elif r["pmid"]:
                no_abs_pmid += 1
            else:
                no_pmid += 1

            dep_claims = [
                dict(c)
                for c in conn.execute(
                    """
                    SELECT csl.claim_id, csl.article_id, csl.attribution_type, c.canonical_statement, c.proposed_mechanism
                    FROM claim_source_links csl
                    JOIN claims c ON c.claim_id = csl.claim_id
                    WHERE csl.source_id = ?
                    ORDER BY csl.claim_id
                    """,
                    (sid,),
                ).fetchall()
            ]
            raw_refs = [
                dict(ar)
                for ar in conn.execute(
                    "SELECT article_id, ref_index, raw_text FROM article_references WHERE canonical_source_id = ?",
                    (sid,),
                ).fetchall()
            ]
            entry = {
                "source_id": sid,
                "dependent_claim_count": r["dependent_claim_count"],
                "sole_source_claim_count": r["sole_source_claim_count"],
                "canonical_citation": r["canonical_citation"],
                "pmid": r["pmid"],
                "doi": r["doi"] or (pinfo or {}).get("doi"),
                "pmcid": r["pmcid"] or (pinfo or {}).get("pmcid"),
                "source_type": r["source_type"],
                "language": (pinfo or {}).get("language") or r["language"],
                "region_note": r["region_note"],
                "pubmed": pinfo,
                "has_abstract": bool(pinfo and pinfo.get("has_abstract")),
                "dependent_claims": dep_claims,
                "raw_peat_refs": raw_refs,
            }
            dossiers.append(entry)
            (out_dir / f"{sid}.json").write_text(json.dumps(entry, indent=2, ensure_ascii=False), encoding="utf-8")

        (out_dir / "_queue_summary.json").write_text(json.dumps(dossiers, indent=2, ensure_ascii=False), encoding="utf-8")
        print(
            f"Saved {len(dossiers)} dossiers: with_pubmed_abstract={with_abs}, "
            f"pubmed_metadata_only_no_abstract={no_abs_pmid}, non_pubmed={no_pmid}"
        )
    finally:
        conn.close()


if __name__ == "__main__":
    main()
