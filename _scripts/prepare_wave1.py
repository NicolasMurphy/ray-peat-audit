from __future__ import annotations

import json
import pathlib
from typing import Any

from init_db import ROOT, get_conn

# Partition Wave 1 cleanly into 5 thematic pillars strictly following the citation graph priority queue!
# Covers: all 29 hub sources (dep_claims >= 3) + the 10 linked sources required to make CLM-0001, CLM-0017, CLM-0018 100% source-audited
# + all 34 fully-source-audited hub claims + top 5 cross-article bare claims (CLM-0011, CLM-0003, CLM-0013, CLM-0014, CLM-0015)!
BATCHES = {
    "batch1_tryptophan_aging": {
        "sources": ["SRC-0151", "SRC-0150", "SRC-0149", "SRC-0142", "SRC-0111", "SRC-0160", "SRC-0136", "SRC-0127"],
        "claims": ["CLM-0017", "CLM-0018", "CLM-0275", "CLM-0278", "CLM-0268", "CLM-0013"],
    },
    "batch2_mitochondria_soviet": {
        "sources": ["SRC-0004", "SRC-0009", "SRC-0006", "SRC-0007", "SRC-0008", "SRC-0011", "SRC-0012", "SRC-0079", "SRC-0080", "SRC-0144"],
        "claims": ["CLM-0001", "CLM-0061", "CLM-0118", "CLM-0088"],
    },
    "batch3_depression_ssri_helplessness": {
        "sources": ["SRC-0013", "SRC-0171", "SRC-0016", "SRC-0017", "SRC-0018", "SRC-0019", "SRC-0020", "SRC-0025", "SRC-0026"],
        "claims": ["CLM-0116", "CLM-0117", "CLM-0020", "CLM-0021", "CLM-0022", "CLM-0053", "CLM-0114", "CLM-0115", "CLM-0014"],
    },
    "batch4_vascular_fibrosis_estrogen": {
        "sources": ["SRC-0021", "SRC-0125", "SRC-0033", "SRC-0024", "SRC-0034", "SRC-0068", "SRC-0043"],
        "claims": ["CLM-0016", "CLM-0063", "CLM-0064", "CLM-0065", "CLM-0071", "CLM-0103", "CLM-0106", "CLM-0195", "CLM-0197", "CLM-0289", "CLM-0358", "CLM-0003", "CLM-0011"],
    },
    "batch5_ffa_hibernation_lsd_co2": {
        "sources": ["SRC-0072", "SRC-0085", "SRC-0052", "SRC-0051", "SRC-0108"],
        "claims": ["CLM-0002", "CLM-0108", "CLM-0205", "CLM-0206", "CLM-0264", "CLM-0350", "CLM-0015"],
    },
}


def build_batch_packs() -> None:
    conn = get_conn()
    dossiers_dir = ROOT / "_data" / "source_dossiers"
    out_dir = ROOT / "_data" / "staging" / "wave1_inputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        for bname, spec in BATCHES.items():
            src_pack = []
            for sid in spec["sources"]:
                dpath = dossiers_dir / f"{sid}.json"
                if dpath.exists():
                    src_pack.append(json.loads(dpath.read_text(encoding="utf-8")))
                else:
                    row = conn.execute("SELECT * FROM sources WHERE source_id=?", (sid,)).fetchone()
                    if row:
                        src_pack.append(dict(row))

            clm_pack = []
            for cid in spec["claims"]:
                crow = conn.execute("SELECT * FROM claims WHERE claim_id=?", (cid,)).fetchone()
                if not crow:
                    raise ValueError(f"Unknown claim_id {cid}")
                occs = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT article_id, paragraph_index, verbatim_quote, local_proposed_mechanism, attribution_status, attribution_note FROM claim_occurrences WHERE claim_id=?",
                        (cid,),
                    ).fetchall()
                ]
                links = [
                    dict(r)
                    for r in conn.execute(
                        """
                        SELECT csl.source_id, csl.article_id, csl.attribution_type, s.canonical_citation, s.pmid, s.doi
                        FROM claim_source_links csl JOIN sources s ON s.source_id = csl.source_id
                        WHERE csl.claim_id = ?
                        """,
                        (cid,),
                    ).fetchall()
                ]
                clm_pack.append(
                    {
                        "claim_id": cid,
                        "canonical_statement": crow["canonical_statement"],
                        "claim_type": crow["claim_type"],
                        "biological_context": crow["biological_context"],
                        "proposed_mechanism": crow["proposed_mechanism"],
                        "citation_rollup": crow["citation_rollup"],
                        "first_asserted_date": crow["first_asserted_date"],
                        "date_precision": crow["date_precision"],
                        "date_provenance": crow["date_provenance"],
                        "occurrences": occs,
                        "peat_cited_sources": links,
                    }
                )

            payload = {
                "batch_name": bname,
                "source_count": len(src_pack),
                "claim_count": len(clm_pack),
                "sources": src_pack,
                "claims": clm_pack,
            }
            out_path = out_dir / f"{bname}.json"
            out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"{bname}: {len(src_pack)} sources, {len(clm_pack)} claims -> {out_path.name}")
    finally:
        conn.close()


if __name__ == "__main__":
    build_batch_packs()
