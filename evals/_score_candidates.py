#!/usr/bin/env python3
"""_score_candidates.py — no-paid-API description re-selection scorer.

The skill-creator's run_loop.py improvement step calls anthropic.Anthropic()
(the PAID API), which this task forbids. So re-selection is done the session-model
way: *I* (the orchestrating Claude) generate candidate descriptions, and this
script measures each one with run_eval (claude -p / subscription) on the HELD-OUT
split — selection on held-out, never on train, to avoid overfitting.

Every candidate is first checked against the same frontmatter gate the package
enforces (opens with "Use when", 3rd person, <=1024 chars, does not read like a
workflow) so a winning description can never fail lint.

Usage:
  python3 evals/_score_candidates.py --slug safe-migrations \
      --candidates cands.json [--holdout 0.4 --runs 3 --workers 2 --full]

cands.json: a JSON list of {"label": "...", "description": "..."} (or bare strings).
The current shipped description is always scored too, as the baseline.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path

_PLUGIN_BASE = Path.home() / ".claude" / "plugins" / "cache" / "claude-plugins-official"
_SC_CANDIDATES = sorted(_PLUGIN_BASE.glob("skill-creator/*/skills/skill-creator"))
SKILL_CREATOR = _SC_CANDIDATES[0] if _SC_CANDIDATES else Path(
    "/usr/local/share/claude-plugins/skill-creator"
)
if str(SKILL_CREATOR) not in sys.path:
    sys.path.insert(0, str(SKILL_CREATOR))

from scripts.run_eval import run_eval  # noqa: E402
from scripts.utils import parse_skill_md  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
EVALS = REPO / "evals"
SKILLS = REPO / "skills"
sys.path.insert(0, str(REPO / "tools"))
import lint_frontmatter as lint  # noqa: E402


def split_holdout(eval_set, holdout=0.4, seed=42):
    """Stratified train/held-out split — identical policy to run_loop.split_eval_set."""
    random.seed(seed)
    trig = [e for e in eval_set if e["should_trigger"]]
    notrig = [e for e in eval_set if not e["should_trigger"]]
    random.shuffle(trig)
    random.shuffle(notrig)
    n_t = max(1, int(len(trig) * holdout))
    n_n = max(1, int(len(notrig) * holdout))
    test = trig[:n_t] + notrig[:n_n]
    train = trig[n_t:] + notrig[n_n:]
    return train, test


def gate_check(desc: str, body: str) -> list[str]:
    """Return lint reasons a candidate description would fail, empty if clean."""
    errs = []
    if len(desc) > 1024:
        errs.append(f"len>{1024} ({len(desc)})")
    if not desc.startswith("Use when"):
        errs.append("must open with 'Use when'")
    fp = lint.FIRST_PERSON_RE.search(desc)
    if fp:
        errs.append(f"1st-person token {fp.group(0)!r}")
    wf = lint.looks_like_workflow(desc, body)
    if wf:
        errs.append(f"workflow-like: {wf}")
    return errs


def score(eval_subset, name, desc, runs, workers, timeout, model):
    out = run_eval(eval_set=eval_subset, skill_name=name, description=desc,
                   num_workers=workers, timeout=timeout, project_root=REPO,
                   runs_per_query=runs, trigger_threshold=0.5, model=model)
    res = out["results"]
    fire = [r for r in res if r["should_trigger"]]
    nofire = [r for r in res if not r["should_trigger"]]
    sf = sum(1 for r in fire if r["pass"]) / len(fire) if fire else 0.0
    snf = sum(1 for r in nofire if r["pass"]) / len(nofire) if nofire else 0.0
    triggers = sum(int(r["triggers"]) for r in res)
    return {"sf": sf, "snf": snf, "triggers": triggers, "n": len(res)}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--holdout", type=float, default=0.4)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--model", default="claude-opus-4-8")
    ap.add_argument("--full", action="store_true", help="also score on the full 20 (slower)")
    args = ap.parse_args(argv[1:])

    skill_path = SKILLS / args.slug
    name, shipped_desc, body = parse_skill_md(skill_path)
    eval_set = json.loads((EVALS / args.slug / "trigger-eval.json").read_text())
    train, test = split_holdout(eval_set, args.holdout)

    raw = json.loads(Path(args.candidates).read_text())
    cands = []
    for i, c in enumerate(raw):
        if isinstance(c, str):
            cands.append({"label": f"cand{i+1}", "description": c})
        else:
            cands.append({"label": c.get("label", f"cand{i+1}"), "description": c["description"]})
    # always include the shipped description as baseline
    cands.insert(0, {"label": "SHIPPED", "description": shipped_desc})

    print(f"slug={args.slug}  held-out={len(test)} (selection)  train={len(train)}  "
          f"runs={args.runs}  model={args.model}")
    print("Pre-checking candidates against the frontmatter gate...")
    valid = []
    for c in cands:
        errs = gate_check(c["description"], body)
        if errs and c["label"] != "SHIPPED":
            print(f"  SKIP {c['label']}: {'; '.join(errs)}")
        else:
            if errs:
                print(f"  WARN {c['label']} (shipped, scored anyway): {'; '.join(errs)}")
            valid.append(c)

    scored = []
    for c in valid:
        t0 = time.time()
        held = score(test, name, c["description"], args.runs, args.workers, args.timeout, args.model)
        full = None
        if args.full:
            full = score(eval_set, name, c["description"], args.runs, args.workers, args.timeout, args.model)
        el = time.time() - t0
        scored.append({"label": c["label"], "description": c["description"],
                       "held": held, "full": full, "elapsed": round(el, 1)})
        fs = f"  full sf={full['sf']:.2f} snf={full['snf']:.2f}" if full else ""
        deg = "  [DEGENERATE/blocked: 0 triggers]" if held["triggers"] == 0 else ""
        print(f"  {c['label']:<10} held sf={held['sf']:.2f} snf={held['snf']:.2f} "
              f"(trig={held['triggers']}, n={held['n']}){fs}  ({el}s){deg}")

    # selection: held-out snf first (hard gate axis), then held-out sf; ignore degenerate
    pickable = [s for s in scored if s["held"]["triggers"] > 0]
    if not pickable:
        print("\nAll candidates degenerate/blocked on held-out — measurement dead, do not select.")
        print(json.dumps({"slug": args.slug, "best_label": None, "blocked": True}, indent=2))
        return 0
    best = max(pickable, key=lambda s: (s["held"]["snf"], s["held"]["sf"]))
    print(f"\nBEST (held-out): {best['label']}  snf={best['held']['snf']:.2f} sf={best['held']['sf']:.2f}")
    print(json.dumps({"slug": args.slug, "best_label": best["label"],
                      "best_description": best["description"],
                      "held": best["held"], "full": best["full"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
