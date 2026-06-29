#!/usr/bin/env python3
"""_report_matrix.py — render the measured trigger matrix and apply the target.

Reads every evals/<slug>/result.json (valid measurements only), prints the
should-fire / should-not-fire matrix, and applies the accepted target:
  - HARD gate: should_not_fire >= 0.90  (protects against sibling false-fires)
  - should_fire is reported, not gated; flagged 'manual-sharpen' only if < 0.40
Skills with no valid result are listed as pending (read from progress if present).

Usage: python3 evals/_report_matrix.py [--md OUT.md]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EVALS = REPO / "evals"
SKILLS = REPO / "skills"
PROGRESS = EVALS / "_measurement-progress.json"

SNF_HARD = 0.90       # should-not-fire hard gate
SF_FLOOR = 0.40       # below this, flag should-fire for manual sharpen


def all_slugs() -> list[str]:
    return sorted(p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())


def load_result(slug: str) -> dict | None:
    p = EVALS / slug / "result.json"
    if not p.is_file():
        return None
    try:
        d = json.loads(p.read_text())
    except (json.JSONDecodeError, OSError):
        return None
    if d.get("degenerate_all_zero_block") or int(d.get("total_triggers_observed", 0)) <= 0:
        return None
    return d


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", default=None, help="also write a markdown table here")
    args = ap.parse_args(argv[1:])

    rows, measured, pending = [], [], []
    for slug in all_slugs():
        d = load_result(slug)
        if d is None:
            pending.append(slug)
            continue
        measured.append(slug)
        sf = d["should_fire"]["pass_rate"]
        snf = d["should_not_fire"]["pass_rate"]
        gate = "PASS" if snf >= SNF_HARD else "RE-SELECT"
        flags = []
        if snf < SNF_HARD:
            flags.append("snf<0.90")
        if sf < SF_FLOOR:
            flags.append("sf<0.40:manual-sharpen")
        rows.append({
            "slug": slug,
            "sf": sf, "sf_passed": d["should_fire"]["passed"], "sf_n": d["should_fire"]["n"],
            "snf": snf, "snf_passed": d["should_not_fire"]["passed"], "snf_n": d["should_not_fire"]["n"],
            "triggers": d["total_triggers_observed"],
            "gate": gate, "flags": ",".join(flags) or "-",
        })

    w = max([len(r["slug"]) for r in rows] + [len("skill")])
    hdr = f"{'skill':<{w}}  should_fire  should_not_fire  triggers  gate       flags"
    print(hdr)
    print("-" * len(hdr))
    for r in sorted(rows, key=lambda x: (x["gate"] != "RE-SELECT", x["slug"])):
        print(f"{r['slug']:<{w}}  {r['sf']:.2f} ({r['sf_passed']}/{r['sf_n']})   "
              f"{r['snf']:.2f} ({r['snf_passed']}/{r['snf_n']})     "
              f"{r['triggers']:>4}     {r['gate']:<9}  {r['flags']}")

    reselect = [r["slug"] for r in rows if r["gate"] == "RE-SELECT"]
    sharpen = [r["slug"] for r in rows if "manual-sharpen" in r["flags"]]
    print()
    print(f"measured: {len(measured)}/40   pending: {len(pending)}")
    print(f"RE-SELECT (snf<0.90): {', '.join(reselect) or '(none)'}")
    print(f"should_fire manual-sharpen flag (sf<0.40): {', '.join(sharpen) or '(none)'}")
    if pending:
        print(f"pending: {', '.join(pending)}")

    if args.md:
        lines = ["| skill | should_fire | should_not_fire | triggers | gate | flags |",
                 "|---|---|---|---|---|---|"]
        for r in sorted(rows, key=lambda x: (x["gate"] != "RE-SELECT", x["slug"])):
            lines.append(f"| {r['slug']} | {r['sf']:.2f} ({r['sf_passed']}/{r['sf_n']}) | "
                         f"{r['snf']:.2f} ({r['snf_passed']}/{r['snf_n']}) | {r['triggers']} | "
                         f"{r['gate']} | {r['flags']} |")
        lines.append("")
        lines.append(f"_measured {len(measured)}/40; pending {len(pending)}; "
                     f"re-select {len(reselect)}; manual-sharpen {len(sharpen)}._")
        Path(args.md).write_text("\n".join(lines) + "\n")
        print(f"\nmarkdown -> {args.md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
