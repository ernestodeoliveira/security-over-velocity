#!/usr/bin/env python3
"""_measure_triggers.py — throttled, resumable trigger-measurement harness.

Measures each skill's description-only trigger accuracy from
evals/<slug>/trigger-eval.json using the skill-creator measurement engine
(run_eval.run_eval, which drives `claude -p` — the Claude Code subscription
login, NOT the paid Anthropic API). It writes evals/<slug>/result.json for
*valid* measurements only, and keeps evals/_measurement-progress.json current
so a later session can resume exactly where a rate-limit wall stopped it.

Honesty guardrail (the whole point): a blocked / degenerate measurement returns
zero triggers across the entire 20x3 grid (the "should-fire 0/N + should-not-fire
N/N" signature). That is the rate-limit / dead-session pattern, NOT a real 0. When
seen, the skill is left pending, retried once after a cooldown, and after repeated
blocks the harness self-stops with progress saved. A false "0/10" is never written.

Usage:
  python3 evals/_measure_triggers.py --plan                 # dry run: show order + resume, no claude calls
  python3 evals/_measure_triggers.py --slugs a b c          # measure a specific list (in order)
  python3 evals/_measure_triggers.py --risk-pairs-only      # just the high-confusion sibling pairs
  python3 evals/_measure_triggers.py --all                  # risk-pairs first, then the rest
  python3 evals/_measure_triggers.py --all --max-skills 6   # cap how many to attempt this run

Flags: --cooldown SEC (default 180), --workers N (default 2), --runs N (default 3),
       --timeout SEC (default 30), --model ID (default claude-opus-4-8),
       --force (re-measure even if a valid result.json exists).
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
import time
from pathlib import Path

# --- wire up the skill-creator measurement engine (claude -p, no paid API) ----
# Resolve the skill-creator plugin path from the standard Claude Code plugin cache.
# Works on any machine where the skill-creator plugin is installed.
_PLUGIN_BASE = Path.home() / ".claude" / "plugins" / "cache" / "claude-plugins-official"
_SC_CANDIDATES = sorted(_PLUGIN_BASE.glob("skill-creator/*/skills/skill-creator"))
SKILL_CREATOR = _SC_CANDIDATES[0] if _SC_CANDIDATES else Path(
    "/usr/local/share/claude-plugins/skill-creator"  # fallback if glob finds nothing
)
if str(SKILL_CREATOR) not in sys.path:
    sys.path.insert(0, str(SKILL_CREATOR))

from scripts.run_eval import run_eval  # noqa: E402
from scripts.utils import parse_skill_md  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
EVALS = REPO / "evals"
SKILLS = REPO / "skills"
PROGRESS = EVALS / "_measurement-progress.json"

# Requirement 4: the highest-confusion sibling pairs come first. If the quota cuts
# the run short, these are the measurements that matter most.
RISK_PAIRS = [
    ["code-review-gate", "security-review-gate"],
    ["safe-rollout", "safe-migrations"],
    ["parallel-orchestration", "parallel-worktrees"],
    ["doubt-driven-development", "systematic-debugging"],
]
RISK_ORDER = [s for pair in RISK_PAIRS for s in pair]


def all_slugs() -> list[str]:
    return sorted(p.name for p in SKILLS.iterdir()
                  if (p / "SKILL.md").is_file())


def default_order() -> list[str]:
    """Risk-pairs first, then every other skill alphabetically."""
    rest = [s for s in all_slugs() if s not in RISK_ORDER]
    return [s for s in RISK_ORDER if s in all_slugs()] + rest


def now_iso() -> str:
    return _dt.datetime.now().astimezone().isoformat(timespec="seconds")


def today() -> str:
    return _dt.date.today().isoformat()


def is_valid_result(path: Path) -> bool:
    """A result.json counts as a real measurement only if it exists, parses, and is
    not flagged degenerate (and actually observed at least one trigger)."""
    if not path.is_file():
        return False
    try:
        d = json.loads(path.read_text())
    except (json.JSONDecodeError, OSError):
        return False
    if d.get("degenerate_all_zero_block"):
        return False
    return int(d.get("total_triggers_observed", 0)) > 0


def load_progress() -> dict:
    if PROGRESS.is_file():
        try:
            return json.loads(PROGRESS.read_text())
        except (json.JSONDecodeError, OSError):
            pass
    return {"model": None, "runs_per_query": None, "updated": None,
            "measured": [], "pending": [], "blocked": [], "notes": []}


def write_progress(prog: dict) -> None:
    prog["updated"] = now_iso()
    PROGRESS.write_text(json.dumps(prog, indent=2) + "\n")


def summarize(slug: str, description: str, model: str, runs: int,
              eval_out: dict, elapsed: float) -> dict:
    """Shape run_eval's output into the package's rich result.json schema and split
    should-fire / should-not-fire. Sorted back into eval-set order for readability."""
    results = eval_out["results"]
    total_triggers = sum(int(r["triggers"]) for r in results)
    fire = [r for r in results if r["should_trigger"]]
    nofire = [r for r in results if not r["should_trigger"]]
    sf_pass = sum(1 for r in fire if r["pass"])
    snf_pass = sum(1 for r in nofire if r["pass"])
    passed = sum(1 for r in results if r["pass"])
    total = len(results)
    return {
        "skill_name": slug,
        "model": model,
        "runs_per_query": runs,
        "measured_description": description,
        "retrieval_date": today(),
        "summary": {
            "total": total,
            "passed": passed,
            "failed": total - passed,
            "pass_rate": round(passed / total, 4) if total else 0.0,
        },
        "should_fire": {
            "n": len(fire),
            "passed": sf_pass,
            "pass_rate": round(sf_pass / len(fire), 4) if fire else 0.0,
        },
        "should_not_fire": {
            "n": len(nofire),
            "passed": snf_pass,
            "pass_rate": round(snf_pass / len(nofire), 4) if nofire else 0.0,
        },
        "total_triggers_observed": total_triggers,
        "degenerate_all_zero_block": False,
        "elapsed_seconds": round(elapsed, 1),
        "results": results,
    }


def is_degenerate(eval_out: dict) -> bool:
    """The dead/blocked signature: zero triggers across the whole 20x3 grid — i.e.
    should-fire 0/N and should-not-fire N/N. This is a rate-limit/auth wall, not a
    real measurement, so it must never be persisted as a result."""
    results = eval_out["results"]
    total_triggers = sum(int(r["triggers"]) for r in results)
    return total_triggers == 0


def measure_one(slug: str, *, model: str, runs: int, workers: int,
                timeout: int) -> tuple[str, dict | None]:
    """Measure a single skill. Returns (status, result_or_evalout):
      ('ok', result_dict)        -> valid, ready to write
      ('degenerate', eval_out)   -> blocked/dead, do NOT write
    """
    skill_path = SKILLS / slug
    eval_path = EVALS / slug / "trigger-eval.json"
    name, description, _ = parse_skill_md(skill_path)
    eval_set = json.loads(eval_path.read_text())
    t0 = time.time()
    eval_out = run_eval(
        eval_set=eval_set,
        skill_name=name,
        description=description,
        num_workers=workers,
        timeout=timeout,
        project_root=REPO,
        runs_per_query=runs,
        trigger_threshold=0.5,
        model=model,
    )
    elapsed = time.time() - t0
    if is_degenerate(eval_out):
        return "degenerate", eval_out
    return "ok", summarize(slug, description, model, runs, eval_out, elapsed)


def log(msg: str) -> None:
    print(f"[{now_iso()}] {msg}", flush=True)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--all", action="store_true", help="risk-pairs first, then the rest")
    g.add_argument("--risk-pairs-only", action="store_true")
    g.add_argument("--slugs", nargs="+", help="explicit slug list, measured in order")
    ap.add_argument("--plan", action="store_true", help="dry run: show plan, no claude calls")
    ap.add_argument("--cooldown", type=int, default=180, help="seconds between skills")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--model", default="claude-opus-4-8")
    ap.add_argument("--max-skills", type=int, default=None, help="cap attempts this run")
    ap.add_argument("--max-consec-blocks", type=int, default=2,
                    help="self-stop after this many consecutive blocked skills")
    ap.add_argument("--force", action="store_true", help="re-measure even if valid result exists")
    args = ap.parse_args(argv[1:])

    if args.slugs:
        order = args.slugs
    elif args.risk_pairs_only:
        order = [s for s in RISK_ORDER if s in all_slugs()]
    else:  # --all or default
        order = default_order()

    # Resume: skip slugs that already have a valid result (unless --force).
    todo, already = [], []
    for slug in order:
        if not args.force and is_valid_result(EVALS / slug / "result.json"):
            already.append(slug)
        else:
            todo.append(slug)
    if args.max_skills is not None:
        todo = todo[: args.max_skills]

    log(f"Order ({len(order)}): {', '.join(order)}")
    log(f"Already measured (skip): {', '.join(already) or '(none)'}")
    log(f"To measure this run ({len(todo)}): {', '.join(todo) or '(none)'}")
    log(f"Settings: model={args.model} runs={args.runs} workers={args.workers} "
        f"timeout={args.timeout}s cooldown={args.cooldown}s "
        f"max_consec_blocks={args.max_consec_blocks}")

    if args.plan:
        log("PLAN mode — no claude calls made.")
        return 0

    prog = load_progress()
    prog["model"] = args.model
    prog["runs_per_query"] = args.runs
    prog.setdefault("measured", [])
    prog.setdefault("pending", [])
    prog.setdefault("blocked", [])
    prog.setdefault("notes", [])
    # refresh measured from disk truth
    prog["measured"] = sorted({s for s in all_slugs()
                               if is_valid_result(EVALS / s / "result.json")})

    consec_blocks = 0
    for i, slug in enumerate(todo):
        log(f"=== measuring {slug} ({i + 1}/{len(todo)}) ===")
        status, payload = measure_one(
            slug, model=args.model, runs=args.runs,
            workers=args.workers, timeout=args.timeout,
        )
        if status == "degenerate":
            log(f"{slug}: DEGENERATE (0 triggers across grid) — blocked/dead, retry once "
                f"after {args.cooldown}s cooldown")
            time.sleep(args.cooldown)
            status, payload = measure_one(
                slug, model=args.model, runs=args.runs,
                workers=args.workers, timeout=args.timeout,
            )

        if status == "ok":
            (EVALS / slug / "result.json").write_text(json.dumps(payload, indent=2) + "\n")
            consec_blocks = 0
            sf = payload["should_fire"]["pass_rate"]
            snf = payload["should_not_fire"]["pass_rate"]
            log(f"{slug}: OK  should_fire={sf:.2f}  should_not_fire={snf:.2f}  "
                f"triggers={payload['total_triggers_observed']}  "
                f"({payload['elapsed_seconds']}s) -> result.json written")
            if slug not in prog["measured"]:
                prog["measured"].append(slug)
            prog["measured"] = sorted(set(prog["measured"]))
            for k in ("pending", "blocked"):
                if slug in prog[k]:
                    prog[k].remove(slug)
        else:
            consec_blocks += 1
            log(f"{slug}: STILL DEGENERATE after retry — leaving PENDING (no result written). "
                f"consecutive_blocks={consec_blocks}")
            if slug not in prog["pending"]:
                prog["pending"].append(slug)
            if slug not in prog["blocked"]:
                prog["blocked"].append(slug)

        # always reflect the not-yet-measured remainder as pending for resume
        remaining = [s for s in order
                     if not is_valid_result(EVALS / s / "result.json")]
        prog["pending"] = sorted(set(remaining))
        write_progress(prog)

        if consec_blocks >= args.max_consec_blocks:
            log(f"SELF-STOP: {consec_blocks} consecutive blocked measurements — the quota "
                f"wall has hit. Progress saved; resume after the reset.")
            break

        if i < len(todo) - 1:
            log(f"cooldown {args.cooldown}s ...")
            time.sleep(args.cooldown)

    write_progress(prog)
    log("Done. measured=%d pending=%d" % (len(prog["measured"]), len(prog["pending"])))
    log(f"Progress: {PROGRESS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
