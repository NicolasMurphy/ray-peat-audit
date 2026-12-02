from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import urllib.parse
from typing import Any

from init_db import ROOT, get_conn

BANNED_DOMAINS = {
    "wikipedia.org",
    "en.wikipedia.org",
    "webmd.com",
    "healthline.com",
    "britannica.com",
    "verywellmind.com",
    "verywellhealth.com",
    "medicalnewstoday.com",
    "everydayhealth.com",
    "examine.com",
    "reddit.com",
    "raypeatforum.com",
    "lowtoxinforum.com",
    "bioenergetic.forum",
    "quora.com",
    "medium.com",
    "substack.com",
    "drugs.com",
    "mayoclinic.org",
    "clevelandclinic.org",
    "medlineplus.gov",
    "merckmanuals.com",
    "news-medical.net",
}

VALID_PHENOMENON = {"confirmed", "partially_confirmed", "mixed_or_contested", "refuted", "unverifiable"}
VALID_MECHANISM = {"confirmed", "partially_right", "wrong_mechanism", "plausible_untested", "unverifiable", "none_proposed"}
VALID_SCOPE = {"human_rct_or_regulator", "human_observational", "animal_in_vivo", "in_vitro_only", "unreplicated_historical", "none_found"}
VALID_TIMING = {"ahead_of_field", "concurrent", "citing_established", "behind_or_outdated", "divergent_no_consensus", "indeterminate"}
VALID_TIERS = {"primary_literature", "systematic_review_or_meta", "regulator_document", "authoritative_monograph"}
VALID_STANCES = {
    "supports_phenomenon", "refutes_phenomenon", "qualifies_phenomenon",
    "supports_mechanism", "refutes_mechanism", "establishes_timeline", "context",
}

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def domain_of(url: str) -> str:
    host = urllib.parse.urlparse(url).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def is_banned_domain(url: str) -> bool:
    host = domain_of(url)
    return any(host == b or host.endswith("." + b) for b in BANNED_DOMAINS)


def lint_claim_verdict(rec: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    cid = rec.get("claim_id", "<missing>")

    if rec.get("phenomenon_status") not in VALID_PHENOMENON:
        errors.append(f"{cid}: invalid phenomenon_status={rec.get('phenomenon_status')!r}")
    if rec.get("mechanism_status") not in VALID_MECHANISM:
        errors.append(f"{cid}: invalid mechanism_status={rec.get('mechanism_status')!r}")
    if (rec.get("proposed_mechanism") or "").strip() and rec.get("mechanism_status") == "none_proposed":
        errors.append(f"{cid}: non-null proposed_mechanism cannot have mechanism_status='none_proposed'")
    if rec.get("evidence_scope") not in VALID_SCOPE:
        errors.append(f"{cid}: invalid evidence_scope={rec.get('evidence_scope')!r}")
    if rec.get("timing_vs_field") not in VALID_TIMING:
        errors.append(f"{cid}: invalid timing_vs_field={rec.get('timing_vs_field')!r}")

    # Mandatory search-before-verdict audit trail
    logs = rec.get("search_logs") or []
    if not logs:
        errors.append(f"{cid}: missing search_logs (search-before-verdict required)")
    for lg in logs:
        if not lg.get("tool_or_db") or not lg.get("query"):
            errors.append(f"{cid}: incomplete search_log entry {lg!r}")

    ev_list = rec.get("evidence") or []
    ev_urls = set()
    for ev in ev_list:
        url = ev.get("url", "")
        if not url.startswith(("http://", "https://")):
            errors.append(f"{cid}: invalid evidence URL {url!r}")
            continue
        if is_banned_domain(url):
            errors.append(f"{cid}: banned secondary/encyclopedia domain in evidence: {url}")
        if ev.get("source_tier") not in VALID_TIERS:
            errors.append(f"{cid}: invalid source_tier={ev.get('source_tier')!r}")
        if ev.get("stance") not in VALID_STANCES:
            errors.append(f"{cid}: invalid stance={ev.get('stance')!r}")
        ev_urls.add(url)

    # Non-unverifiable claims must cite at least one primary/regulator source inline
    if rec.get("phenomenon_status") != "unverifiable" and not ev_list:
        errors.append(f"{cid}: non-unverifiable verdict has zero primary/regulator evidence entries")

    # Check inline links in rationales
    inline_urls: set[str] = set()
    for field in ("phenomenon_rationale", "mechanism_rationale", "timing_rationale"):
        txt = rec.get(field) or ""
        if not txt.strip():
            errors.append(f"{cid}: empty {field}")
            continue
        links = MD_LINK_RE.findall(txt)
        for _, u in links:
            inline_urls.add(u)
            if is_banned_domain(u):
                errors.append(f"{cid}: banned domain inline in {field}: {u}")
            if ev_urls and u not in ev_urls:
                # Allow raypeat.com or archive.org for timing provenance
                if domain_of(u) not in {"raypeat.com", "web.archive.org"}:
                    errors.append(f"{cid}: inline link in {field} not declared in evidence list: {u}")

    if rec.get("phenomenon_status") != "unverifiable" and not inline_urls:
        errors.append(f"{cid}: no inline source links found in rationales")

    return errors


def lint_database() -> int:
    conn = get_conn()
    all_errors: list[str] = []
    try:
        verified_claims = conn.execute(
            "SELECT * FROM claims WHERE verification_status = 'verified' ORDER BY claim_id"
        ).fetchall()
        for c in verified_claims:
            cid = c["claim_id"]
            if c["own_source_contradicts"] == "unverified":
                all_errors.append(f"{cid}: verified claim still has own_source_contradicts='unverified'")
            ev = [
                dict(r)
                for r in conn.execute("SELECT * FROM verification_evidence WHERE claim_id = ?", (cid,)).fetchall()
            ]
            logs = [
                dict(r)
                for r in conn.execute(
                    "SELECT * FROM search_logs WHERE target_type = 'claim' AND target_id = ?", (cid,)
                ).fetchall()
            ]
            rec = dict(c)
            rec["evidence"] = ev
            rec["search_logs"] = logs
            all_errors.extend(lint_claim_verdict(rec))

        bad_links = conn.execute(
            "SELECT claim_id, source_id FROM claim_source_links WHERE citation_fidelity = 'contradicts' AND contradiction_axis = 'none'"
        ).fetchall()
        for bl in bad_links:
            all_errors.append(f"{bl['claim_id']} <- {bl['source_id']}: fidelity='contradicts' missing contradiction_axis")

        # Check unretrievable sources have documented search logs
        unret = conn.execute(
            "SELECT source_id, retrieval_search_log FROM sources WHERE retrieval_status = 'unretrievable'"
        ).fetchall()
        for s in unret:
            sid = s["source_id"]
            cnt = conn.execute(
                "SELECT COUNT(*) FROM search_logs WHERE target_type = 'source' AND target_id = ?", (sid,)
            ).fetchone()[0]
            if cnt == 0 and not s["retrieval_search_log"]:
                all_errors.append(f"{sid}: marked unretrievable without logged retrieval search attempts")

        print(f"Linted {len(verified_claims)} verified claims and {len(unret)} unretrievable sources.")
        if all_errors:
            print(f"FAILED with {len(all_errors)} QA errors:")
            for e in all_errors:
                print(f"  - {e}")
            return 1
        print("PASSED: 0 QA errors.")
        return 0
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Lint Ray Peat audit verdicts & evidence")
    ap.add_argument("--file", help="Optional staged JSON file of verdicts to lint before DB commit")
    args = ap.parse_args()
    if args.file:
        data = json.loads(pathlib.Path(args.file).read_text(encoding="utf-8"))
        recs = data if isinstance(data, list) else data.get("verdicts", [data])
        errs = []
        for r in recs:
            errs.extend(lint_claim_verdict(r))
        if errs:
            print(f"FAILED ({len(errs)} errors):")
            for e in errs:
                print("  -", e)
            sys.exit(1)
        print(f"PASSED ({len(recs)} verdicts valid).")
    else:
        sys.exit(lint_database())
