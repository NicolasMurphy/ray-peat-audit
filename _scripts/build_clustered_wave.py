from __future__ import annotations

import argparse
import json
import pathlib
import re
from collections import defaultdict
from typing import Any

from init_db import ROOT, get_conn


TOPIC_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("eyes_light", re.compile(r"\b(cataract|lens|retina|cornea|eye|eyes|ocular|macular|red light|blue light|ultraviolet|photodamage|melatonin|circadian|riboflavin)\b", re.I)),
    ("thyroid", re.compile(r"\b(thyroid|hypothyroid|hyperthyroid|tsh|thyroxine|\bt3\b|\bt4\b|goiter|barnes|pbi|desiccated)\b", re.I)),
    ("pufa_fats", re.compile(r"\b(pufa|polyunsaturated|linoleic|arachidonic|omega-3|omega-6|fish oil|coconut|saturated fat|mead acid|lipid peroxidation|malondialdehyde|lipofuscin|palmitate|stearic|seed oil|soybean oil|essential fatty)\b", re.I)),
    ("estrogen_repro", re.compile(r"\b(estrogen|estradiol|estriol|des\b|diethylstilbestrol|tamoxifen|serm|raloxifene|menopause|hot flash|eclampsia|preeclampsia|miscarriage|phytoestrogen|genistein|aromatase|xenoestrogen|hysterectomy)\b", re.I)),
    ("progesterone_steroids", re.compile(r"\b(progesterone|pregnenolone|dhea|testosterone|dht|androgen|progestin|ru486|mifepristone|prolactin|growth hormone|pituitary|hypophysectomy|neurosteroid|allopregnanolone)\b", re.I)),
    ("cancer_radiation", re.compile(r"\b(cancer|tumor|tumour|carcinog|malignan|leukemia|radiation|x-ray|fallout|chernobyl|hanford|gompertz|warburg|metastasis|mammogra|biopsy|prostate|breast cancer|oncogene|mutation)\b", re.I)),
    ("calcium_bone_salt", re.compile(r"\b(calcium|parathyroid|pth\b|osteoporosis|bone|phosphate|vitamin d|vitamin k|sodium|salt\b|aldosterone|hypertension|edema|sarcopenia|heart failure|cholesterol|atherosclerosis|coronary|fibrin|clotting|thrombosis)\b", re.I)),
    ("sugar_metabolism", re.compile(r"\b(fructose|sucrose|sugar|glucose|diabetes|insulin|glycolysis|lactate|lactic acid|carbon dioxide|\bco2\b|bicarbonate|altitude|mitochondri|cytochrome|atp\b|randle|pyruvate|dca\b|respiration|hypoxia)\b", re.I)),
    ("brain_neuro", re.compile(r"\b(alzheimer|dementia|multiple sclerosis|myelin|demyelination|epilepsy|seizure|prion|scrapie|bse\b|cjd\b|kuru|parkinson|amyloid|schizophrenia|intelligence|\biq\b|memory|learning|autism|neurodegenerat|excitotox|adenosine)\b", re.I)),
    ("water_membranes_cellbio", re.compile(r"\b(structured water|interfacial water|vicinal water|water structure|gilbert ling|membrane pump|lipid bilayer|na\+/k\+|osmotic|stem cell|regeneration|morphogen|oocyte|epigenetic|imprinting|weismann|biophoton|cell water|hydration|phase transition)\b", re.I)),
    ("serotonin_stress_autonomic", re.compile(r"\b(serotonin|tryptophan|ssri|5-ht|histamine|mast cell|acetylcholine|cholinergic|autonomic|parasympathetic|sympathetic|cortisol|glucocorticoid|cortisone|adrenaline|catecholamine|nitric oxide|endotoxin|lipopolysaccharide|helplessness|depression|aggression|hibernation|thymus|hiv\b|aids\b|autoantibod)\b", re.I)),
    ("diet_pharma", re.compile(r"\b(aspirin|salicyl|caffeine|coffee|vitamin e|tocopherol|vitamin a|niacinamide|thiamine|glycine|gelatin|collagen|meat|milk|dairy|lactose|vegetable|carrot|potato|carrageenan|cascara|emodin|iron\b|copper|zinc|magnesium|sulfite|protein|methionine|cysteine|lysine|taurine|statin|antibiotic|penicillin|laxative)\b", re.I)),
    ("history_institutions", re.compile(r"\b(fda\b|wyeth|general electric|langmuir|polanyi|authoritarian|textbook|pharmaceutical|gajdusek|ehrlich|lorenz|eugenics|synectics|blake|science|industry|monopoly)\b", re.I)),
]


def classify_topic(statement: str, claim_type: str) -> str:
    if claim_type == "historical_institutional":
        return "history_institutions"
    for name, rx in TOPIC_RULES:
        if rx.search(statement):
            return name
    return "general_physiology"


def load_claim_and_sources(
    conn,
    cids: list[str],
    dossiers_dir: pathlib.Path,
    max_sources_per_claim: int = 10,
    include_already_audited_links: bool = False,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    src_map: dict[str, dict[str, Any]] = {}
    clm_pack: list[dict[str, Any]] = []

    for cid in cids:
        crow = conn.execute("SELECT * FROM claims WHERE claim_id = ?", (cid,)).fetchone()
        occs = [
            dict(r)
            for r in conn.execute(
                """
                SELECT article_id, paragraph_index, occurrence_role, verbatim_quote,
                       local_proposed_mechanism, attribution_status, attribution_note
                FROM claim_occurrences WHERE claim_id = ?
                ORDER BY
                    CASE occurrence_role WHEN 'thesis_assertion' THEN 0 ELSE 1 END,
                    CASE attribution_status WHEN 'explicitly_cited' THEN 0 WHEN 'bibliography_inferred' THEN 1 ELSE 2 END,
                    article_id, paragraph_index
                """,
                (cid,),
            ).fetchall()
        ]
        all_articles = sorted({o["article_id"] for o in occs})
        # Cap inline occurrences to keep batch JSON concise while showing full article list
        occs_trimmed = occs[:8]

        links = [
            dict(r)
            for r in conn.execute(
                """
                SELECT csl.source_id, csl.article_id, csl.attribution_type, csl.citation_fidelity,
                       csl.contradiction_axis, csl.fidelity_note,
                       s.canonical_citation, s.pmid, s.doi, s.retrieval_status, s.source_findings_summary
                FROM claim_source_links csl JOIN sources s ON s.source_id = csl.source_id
                WHERE csl.claim_id = ?
                ORDER BY
                    CASE csl.attribution_type WHEN 'explicitly_cited' THEN 0 ELSE 1 END,
                    CASE WHEN s.pmid IS NOT NULL THEN 0 ELSE 1 END,
                    csl.source_id
                """,
                (cid,),
            ).fetchall()
        ]

        # Prioritize up to max_sources_per_claim unaudited/unchecked sources per claim for src_pack
        # Prioritize: explicitly_cited first, then cached PubMed abstract, then other pending/unchecked links
        seen_sids: set[str] = set()
        candidates: list[tuple[int, str, dict[str, Any]]] = []
        for lk in links:
            sid = lk["source_id"]
            if sid in seen_sids:
                continue
            seen_sids.add(sid)
            needs_check = (
                include_already_audited_links
                or lk["retrieval_status"] == "pending"
                or lk["citation_fidelity"] in (None, "", "unverified")
            )
            if not needs_check:
                continue
            dpath = dossiers_dir / f"{sid}.json"
            has_abs = False
            if dpath.exists():
                try:
                    dj = json.loads(dpath.read_text(encoding="utf-8"))
                    has_abs = bool(dj.get("pubmed_abstract"))
                except Exception:
                    dj = None
            else:
                dj = None
            prio = (0 if lk["attribution_type"] == "explicitly_cited" else 2) + (0 if has_abs else 1)
            candidates.append((prio, sid, {"link": lk, "dossier": dj}))

        candidates.sort(key=lambda x: (x[0], x[1]))
        chosen_sids = {sid for _, sid, _ in candidates[:max_sources_per_claim]}

        for _, sid, meta in candidates[:max_sources_per_claim]:
            if sid in src_map:
                continue
            dj = meta["dossier"]
            if dj is not None:
                # Trim dependent_claims to only claims in this batch (+ count of others) for compact payload
                s_item = {
                    "source_id": sid,
                    "canonical_citation": dj.get("canonical_citation"),
                    "authors": dj.get("authors"),
                    "year": dj.get("year"),
                    "title": dj.get("title"),
                    "journal_or_venue": dj.get("journal_or_venue"),
                    "pmid": dj.get("pmid"),
                    "doi": dj.get("doi"),
                    "pmcid": dj.get("pmcid"),
                    "canonical_url": dj.get("canonical_url"),
                    "retrieval_status": dj.get("retrieval_status"),
                    "pubmed_abstract": (dj.get("pubmed_abstract") or "")[:1400] or None,
                    "raw_peat_refs": (dj.get("raw_peat_refs") or [])[:2],
                    "batch_claim_ids": [],
                }
            else:
                sr = dict(conn.execute("SELECT * FROM sources WHERE source_id = ?", (sid,)).fetchone())
                raw_refs = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT article_id, ref_index, raw_text FROM article_references WHERE canonical_source_id = ? LIMIT 2",
                        (sid,),
                    ).fetchall()
                ]
                s_item = {
                    "source_id": sid,
                    "canonical_citation": sr.get("canonical_citation"),
                    "authors": sr.get("authors"),
                    "year": sr.get("year"),
                    "title": sr.get("title"),
                    "journal_or_venue": sr.get("journal_or_venue"),
                    "pmid": sr.get("pmid"),
                    "doi": sr.get("doi"),
                    "pmcid": sr.get("pmcid"),
                    "canonical_url": sr.get("canonical_url"),
                    "retrieval_status": sr.get("retrieval_status"),
                    "pubmed_abstract": None,
                    "raw_peat_refs": raw_refs,
                    "batch_claim_ids": [],
                }
            src_map[sid] = s_item

        # Attach batch_claim_ids mapping
        for sid in chosen_sids:
            if cid not in src_map[sid]["batch_claim_ids"]:
                src_map[sid]["batch_claim_ids"].append(cid)

        # Deduplicate links by source_id for claim card
        dedup_links = []
        seen_l = set()
        for lk in links:
            if lk["source_id"] in seen_l:
                continue
            seen_l.add(lk["source_id"])
            dedup_links.append(lk)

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
                "total_occurrences": len(occs),
                "articles": all_articles,
                "occurrences": occs_trimmed,
                "total_linked_sources": len(dedup_links),
                "prioritized_source_ids": sorted(chosen_sids),
                "peat_cited_sources": dedup_links[:25],
            }
        )

    src_pack = [src_map[k] for k in sorted(src_map.keys())]
    return clm_pack, src_pack


def build_explicit_pack(wave_name: str, batch_label: str, cids: list[str], max_sources_per_claim: int = 12) -> pathlib.Path:
    conn = get_conn()
    dossiers_dir = ROOT / "_data" / "source_dossiers"
    out_dir = ROOT / "_data" / "staging" / f"{wave_name}_inputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "_data" / "staging" / f"{wave_name}_outputs").mkdir(parents=True, exist_ok=True)
    try:
        clm_pack, src_pack = load_claim_and_sources(
            conn, cids, dossiers_dir, max_sources_per_claim=max_sources_per_claim, include_already_audited_links=False
        )
        out_p = out_dir / f"{batch_label}.json"
        out_p.write_text(
            json.dumps(
                {
                    "wave_name": wave_name,
                    "batch_label": batch_label,
                    "source_count": len(src_pack),
                    "claim_count": len(clm_pack),
                    "sources": src_pack,
                    "claims": clm_pack,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        print(f"Wrote {out_p.name}: {len(clm_pack)} claims, {len(src_pack)} prioritized sources ({out_p.stat().st_size//1024} KB)")
        return out_p
    finally:
        conn.close()


def build_clustered_wave(
    wave_name: str,
    n_batches: int = 5,
    per_batch: int = 12,
    max_sources_per_claim: int = 10,
    exclude_ids: set[str] | None = None,
) -> list[pathlib.Path]:
    conn = get_conn()
    dossiers_dir = ROOT / "_data" / "source_dossiers"
    out_dir = ROOT / "_data" / "staging" / f"{wave_name}_inputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "_data" / "staging" / f"{wave_name}_outputs").mkdir(parents=True, exist_ok=True)
    exclude_ids = exclude_ids or set()
    try:
        rows = conn.execute(
            """
            SELECT c.claim_id, c.claim_type, c.canonical_statement,
                   (SELECT COUNT(DISTINCT l.source_id) FROM claim_source_links l WHERE l.claim_id = c.claim_id) AS n_src,
                   (SELECT COUNT(DISTINCT o.article_id) FROM claim_occurrences o WHERE o.claim_id = c.claim_id) AS n_art
            FROM claims c
            WHERE c.claim_tier = 'thesis' AND c.verification_status != 'verified'
            ORDER BY c.claim_id
            """
        ).fetchall()

        pool = [dict(r) for r in rows if r["claim_id"] not in exclude_ids]
        if not pool:
            print("No unverified theses remaining!")
            return []

        bare_pool = [r for r in pool if r["n_src"] == 0]
        cited_pool = [r for r in pool if r["n_src"] > 0]
        pool_bare_ratio = len(bare_pool) / len(pool)

        # Group by topic
        by_topic: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(lambda: {"bare": [], "cited": []})
        for r in pool:
            t = classify_topic(r["canonical_statement"], r["claim_type"])
            r["topic"] = t
            grp = "bare" if r["n_src"] == 0 else "cited"
            by_topic[t][grp].append(r)

        # Sort within each topic group so multi-article / core claims & concise claims mix cleanly
        for t in by_topic:
            by_topic[t]["bare"].sort(key=lambda x: (-x["n_art"], x["claim_id"]))
            by_topic[t]["cited"].sort(key=lambda x: (-x["n_art"], x["n_src"], x["claim_id"]))

        # Rank topics by total remaining claims descending, pick up to n_batches distinct topics
        ranked_topics = sorted(
            by_topic.keys(),
            key=lambda t: -(len(by_topic[t]["bare"]) + len(by_topic[t]["cited"])),
        )
        print(f"Remaining pool: {len(pool)} theses ({len(bare_pool)} bare [{pool_bare_ratio*100:.1f}%], {len(cited_pool)} cited)")
        print("Top remaining topics:", [(t, len(by_topic[t]["bare"]), len(by_topic[t]["cited"])) for t in ranked_topics[:8]])

        target_total = min(len(pool), n_batches * per_batch)
        target_bare_total = round(target_total * pool_bare_ratio)
        actual_batches = min(n_batches, max(1, (target_total + per_batch - 1) // per_batch))

        selected_batches: list[tuple[str, list[dict[str, Any]]]] = []
        used_cids: set[str] = set()
        bare_picked = 0

        # Allocate each batch to a distinct top topic (overflowing into next topic only if small)
        for bidx in range(actual_batches):
            topic = ranked_topics[bidx % len(ranked_topics)]
            b_size = min(per_batch, target_total - sum(len(b[1]) for b in selected_batches))
            if b_size <= 0:
                break
            rem_batches = actual_batches - bidx
            rem_bare_needed = max(0, target_bare_total - bare_picked)
            want_bare = round(rem_bare_needed / rem_batches)

            batch_items: list[dict[str, Any]] = []
            # Pull bare from this topic first
            for item in by_topic[topic]["bare"]:
                if len(batch_items) >= want_bare:
                    break
                if item["claim_id"] not in used_cids:
                    batch_items.append(item)
                    used_cids.add(item["claim_id"])
                    bare_picked += 1

            # Pull cited from this topic
            for item in by_topic[topic]["cited"]:
                if len(batch_items) >= b_size:
                    break
                if item["claim_id"] not in used_cids:
                    batch_items.append(item)
                    used_cids.add(item["claim_id"])

            # If topic exhausted before filling batch, spill over proportionally from remaining topics
            if len(batch_items) < b_size:
                for ot in ranked_topics:
                    if len(batch_items) >= b_size:
                        break
                    for grp in ("bare", "cited") if bare_picked < target_bare_total else ("cited", "bare"):
                        for item in by_topic[ot][grp]:
                            if len(batch_items) >= b_size:
                                break
                            if item["claim_id"] not in used_cids:
                                batch_items.append(item)
                                used_cids.add(item["claim_id"])
                                if grp == "bare":
                                    bare_picked += 1

            selected_batches.append((topic, batch_items))

        paths: list[pathlib.Path] = []
        for bidx, (topic, items) in enumerate(selected_batches, 1):
            cids = [x["claim_id"] for x in items]
            n_b = sum(1 for x in items if x["n_src"] == 0)
            clm_pack, src_pack = load_claim_and_sources(
                conn, cids, dossiers_dir, max_sources_per_claim=max_sources_per_claim
            )
            out_p = out_dir / f"batch_{bidx}_{topic}.json"
            out_p.write_text(
                json.dumps(
                    {
                        "wave_name": wave_name,
                        "batch_index": bidx,
                        "topic_cluster": topic,
                        "effective_bare_ratio": round(pool_bare_ratio, 4),
                        "batch_bare_count": n_b,
                        "batch_cited_count": len(items) - n_b,
                        "source_count": len(src_pack),
                        "claim_count": len(clm_pack),
                        "sources": src_pack,
                        "claims": clm_pack,
                    },
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            paths.append(out_p)
            print(
                f"  {out_p.name:36s}: {len(clm_pack):2d} claims ({n_b} bare, {len(clm_pack)-n_b} cited) "
                f"| {len(src_pack):3d} prioritized sources ({out_p.stat().st_size//1024} KB)"
            )
        return paths
    finally:
        conn.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build domain-clustered proportional verification waves or explicit repair packs")
    ap.add_argument("--wave", required=True)
    ap.add_argument("--batches", type=int, default=5)
    ap.add_argument("--per-batch", type=int, default=12)
    ap.add_argument("--max-sources-per-claim", type=int, default=10)
    ap.add_argument("--claim-ids", nargs="*", default=[])
    ap.add_argument("--batch-label", default="batch_custom")
    args = ap.parse_args()
    if args.claim_ids:
        build_explicit_pack(args.wave, args.batch_label, args.claim_ids, max_sources_per_claim=args.max_sources_per_claim)
    else:
        build_clustered_wave(
            args.wave,
            n_batches=args.batches,
            per_batch=args.per_batch,
            max_sources_per_claim=args.max_sources_per_claim,
        )
