#!/usr/bin/env python3
"""Local lexical overlap helper for resume/JD text. Standard library only."""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from pathlib import Path

STOP = set("""a an and are as at be by for from has have in into is it of on or that the their this to with""".split())

def tokens(text: str) -> list[str]:
    words = re.findall(r"[A-Za-zÀ-ÿ0-9+#.]+", text.lower())
    return [w for w in words if len(w) > 1 and w not in STOP]

def analyze(resume: str, jd: str) -> dict:
    resume_tokens = tokens(resume)
    jd_tokens = tokens(jd)
    resume_set = set(resume_tokens)
    jd_counts = Counter(jd_tokens)
    matched = sorted(t for t in jd_counts if t in resume_set)
    missing = sorted(t for t in jd_counts if t not in resume_set)
    total = len(jd_counts)
    return {
        "unique_jd_terms": total,
        "matched_unique_terms": len(matched),
        "missing_unique_terms": len(missing),
        "lexical_overlap_percent": round(100 * len(matched) / total, 1) if total else 0.0,
        "matched_terms": matched,
        "unmatched_terms": missing,
        "notice": "Lexical overlap only; not a semantic ATS score or proof of candidate proficiency."
    }

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--resume", required=True, help="Path to UTF-8 resume text")
    p.add_argument("--jd", required=True, help="Path to UTF-8 job description text")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()
    result = analyze(Path(args.resume).read_text(encoding="utf-8"), Path(args.jd).read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Lexical overlap: {result['lexical_overlap_percent']}%")
        print(f"Matched: {result['matched_unique_terms']} | Unmatched: {result['missing_unique_terms']}")
        print("Unmatched terms:", ", ".join(result["unmatched_terms"]))
        print(result["notice"])

if __name__ == "__main__":
    main()
