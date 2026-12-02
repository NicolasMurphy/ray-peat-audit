from __future__ import annotations

import argparse
import json
import subprocess
import urllib.parse
from typing import Any

USER_AGENT = "RayPeatAuditBot/1.0 (scholarly research)"


def query_openfda(endpoint: str, search: str, limit: int = 3) -> list[dict[str, Any]]:
    url = f"https://api.fda.gov/drug/{endpoint}.json?" + urllib.parse.urlencode({"search": search, "limit": limit})
    proc = subprocess.run(
        ["curl", "-g", "-sSLf", "--max-time", "20", "-A", USER_AGENT, url],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0 or not proc.stdout:
        return []
    data = json.loads(proc.stdout)
    results = data.get("results", [])
    out = []
    for r in results:
        if endpoint == "label":
            of = r.get("openfda") or {}
            out.append(
                {
                    "brand_name": of.get("brand_name"),
                    "generic_name": of.get("generic_name"),
                    "application_number": of.get("application_number"),
                    "effective_time": r.get("effective_time"),
                    "boxed_warning": (r.get("boxed_warning") or [""])[0][:1500] or None,
                    "indications_and_usage": (r.get("indications_and_usage") or [""])[0][:1000] or None,
                    "contraindications": (r.get("contraindications") or [""])[0][:1000] or None,
                    "warnings_and_cautions": (r.get("warnings_and_cautions") or r.get("warnings") or [""])[0][:1200] or None,
                    "clinical_pharmacology": (r.get("clinical_pharmacology") or [""])[0][:1000] or None,
                    "source_url": f"https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo={(of.get('application_number') or [''])[0].replace('NDA','').replace('ANDA','').replace('BLA','')}"
                    if of.get("application_number")
                    else "https://labels.fda.gov/",
                }
            )
        elif endpoint == "drugsfda":
            subs = [
                {
                    "submission_type": s.get("submission_type"),
                    "submission_number": s.get("submission_number"),
                    "submission_status": s.get("submission_status"),
                    "submission_status_date": s.get("submission_status_date"),
                }
                for s in (r.get("submissions") or [])
                if s.get("submission_type") == "ORIG" or s.get("submission_status") == "AP"
            ][:8]
            out.append(
                {
                    "application_number": r.get("application_number"),
                    "sponsor_name": r.get("sponsor_name"),
                    "products": [
                        {"brand_name": p.get("brand_name"), "active_ingredients": p.get("active_ingredients"), "marketing_status": p.get("marketing_status")}
                        for p in (r.get("products") or [])[:5]
                    ],
                    "submissions": subs,
                    "source_url": f"https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo={r.get('application_number','').replace('NDA','').replace('ANDA','').replace('BLA','')}",
                }
            )
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Query openFDA drug labels and Drugs@FDA approval records")
    ap.add_argument("--endpoint", default="label", choices=["label", "drugsfda"])
    ap.add_argument("--search", required=True, help='e.g. openfda.generic_name:"fluoxetine"')
    ap.add_argument("--limit", type=int, default=3)
    args = ap.parse_args()
    print(json.dumps(query_openfda(args.endpoint, args.search, args.limit), indent=2, ensure_ascii=False))
