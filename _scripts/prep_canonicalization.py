from __future__ import annotations

import collections
import difflib
import json
import pathlib
import re

from init_db import ROOT

STOPWORDS = {
    "the", "and", "that", "with", "from", "into", "this", "have", "were", "been",
    "being", "which", "their", "other", "more", "than", "also", "such", "some",
    "when", "while", "only", "both", "many", "most", "under", "over", "during",
    "causes", "cause", "caused", "increases", "increase", "reduces", "reduce",
    "levels", "activity", "effects", "effect", "role", "cells", "tissue", "tissues",
}


def tokens(s: str) -> set[str]:
    ws = re.findall(r"[a-z0-9]+", (s or "").lower())
    return {w for w in ws if len(w) > 2 and w not in STOPWORDS}


def main() -> None:
    sdir = ROOT / "_data" / "staging"
    items = []
    for p in sorted(sdir.glob("extract_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        aid = d["article_id"]
        for c in d["claims"]:
            items.append(
                {
                    "local_id": c["local_id"],
                    "article_id": aid,
                    "claim_type": c["claim_type"],
                    "subject_entity": c["subject_entity"],
                    "object_entity": c["object_entity"],
                    "biological_context": c["biological_context"],
                    "statement": c["proposed_canonical_statement"],
                    "proposed_mechanism": c["proposed_mechanism"],
                    "attribution_status": c["attribution_status"],
                    "matched_ref_indices": c.get("matched_ref_indices") or [],
                    "inline_only_citations": c.get("inline_only_citations") or [],
                    "_tokens": tokens(
                        f"{c['proposed_canonical_statement']} {c['subject_entity']} {c['object_entity']}"
                    ),
                }
            )

    # Compute candidate similarity pairs (both cross-article AND within-article!)
    candidate_pairs = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, b = items[i], items[j]
            ta, tb = a["_tokens"], b["_tokens"]
            if not ta or not tb:
                continue
            inter = ta & tb
            jac = len(inter) / len(ta | tb)
            seq = difflib.SequenceMatcher(None, a["statement"].lower(), b["statement"].lower()).ratio()
            score = max(jac, seq)
            if score >= 0.36 or (len(inter) >= 4 and jac >= 0.28):
                candidate_pairs.append(
                    {
                        "a": a["local_id"],
                        "b": b["local_id"],
                        "cross_article": a["article_id"] != b["article_id"],
                        "score": round(score, 3),
                        "shared_tokens": sorted(inter)[:8],
                    }
                )

    candidate_pairs.sort(key=lambda x: (-x["score"], not x["cross_article"]))

    # Strip _tokens before saving
    compact_items = [{k: v for k, v in it.items() if k != "_tokens"} for it in items]

    out = {
        "total_occurrences": len(compact_items),
        "candidate_pair_count": len(candidate_pairs),
        "cross_article_candidate_pairs": sum(1 for p in candidate_pairs if p["cross_article"]),
        "occurrences": compact_items,
        "candidate_pairs": candidate_pairs[:500],
    }
    out_path = sdir / "canonicalization_input.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"Wrote {out_path.name}: {len(compact_items)} occurrences, "
        f"{len(candidate_pairs)} candidate merge pairs ({out['cross_article_candidate_pairs']} cross-article)."
    )


if __name__ == "__main__":
    main()
