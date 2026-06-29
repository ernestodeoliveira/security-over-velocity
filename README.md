# security-over-velocity

A package of **Agent Skills** for shipping software with AI under production discipline —
and the authoring/validation harness that keeps them honest. **40 skills, complete.**

## The thesis

Speed without guardrails isn't fast — it's debt that blows up. AI is the accelerator;
discipline is the brake and the steering that let me floor it safely. Quality and security
aren't a tax on speed; they're what make speed sustainable. The whole methodology is two
layers that fuse: a **speed layer** (decompose, parallelize, delegate, automate the final
check) and a **discipline layer** (spec first, failing test first, two review gates in fresh
context, deterministic gates, agent security, evals). Every speed pattern is "safe to
accelerate" *only* because a guardrail anchors it. That's why this package leads with
security: it's the differentiator, and several later skills point back to it.

## What's here

Each skill is a self-contained `SKILL.md` (frontmatter + a five-section body) following the
open Agent Skills standard: **When to Use · Procedure · Anti-shortcut table · Pitfalls ·
Verification (an objective exit gate)**. The always-loaded `description` is the trigger; the
body loads on a match; version-specific facts live in each skill's `references/` so a
standard refresh is a reference edit, not a rewrite.

The catalog is **40 skills, generated in security-first phases — all shipped:**

- **Phase 0 — authoring harness:** `skill-authoring` + the validation tooling in `tools/`.
- **Phase 1 — security core:** `agent-security`, `security-review-gate`, `code-review-gate`.
- **Phase 2 — discipline spine:** `discovery-and-definition-of-ready`, `spec-driven-development`, `solution-design`, `test-driven-development`, `standard-change-prompt`, `orchestrator-executor`, `definition-of-done`, `deterministic-gates`, `receiving-code-review`.
- **Phase 3 — context & efficiency levers:** `context-files-bootstrap`, `clean-session-cadence`, `subagent-context-hygiene`, `writing-rules`, `cost-dials`, `workflow-evals`, `self-learning-memory`.
- **Phase 4 — speed layer:** `parallel-orchestration`, `parallel-worktrees`, `e2e-as-final-gate`, `external-tools-and-mcp`, `design-as-code`, `ac-traceability-pipeline`, `scheduled-autonomous-agents`.
- **Phase 5 — engineering-craft:** `systematic-debugging`, `code-simplification`, `api-and-interface-design`, `doubt-driven-development`, `performance-optimization`, `documentation-and-adrs`, `git-workflow-and-versioning`.
- **Phase 6 — operations (day-2):** `production-observability`, `safe-rollout`, `safe-migrations`, `resilience-and-error-handling`, `incident-response`.
- **Phase 7 — entry point:** `dev-workflow`, the master loop that routes each task to the one
  sub-skill that fits and refuses any speed pattern without its guardrail (shipped last so its
  routing table resolves to already-shipped skills).

Start with **`dev-workflow`** — it's the front door that routes into every other skill. See
[`skills/README.md`](skills/README.md) for the full catalog (role · phase · one-line) with
every cross-reference resolved.

## How this is run

These skills describe a methodology an **orchestrator runs** — not a single agent that codes by itself.

- The **orchestrator** plans, decomposes, routes, and reviews on the most capable model. **It does not write code.** It loads the
planner/reviewer skills — `dev-workflow` to route the task, `solution-design`/`spec-driven-development` to decide *what* and *how*, the
review gates to verify what comes back.
- For every change it hands a **precise, self-contained brief** to a **coding agent** — `standard-change-prompt` is that brief. **The brief 
is the interface to all code changes, and its quality is the single biggest lever:** a one-line ask leaves gaps the executor fills with a
confident guess; a complete brief leaves no decision to invention.
- The **coding agent** loads the executor skills (`test-driven-development`, `systematic-debugging`, …) and implements against the brief and
its check.
- The orchestrator then **verifies independently** — *whoever verifies isn't whoever wrote it* — and loops with a sharper brief, never
patching the code itself.

The `role` tag on each skill (`planner` · `executor` · `reviewer` · `operator`) tells you who loads it; "orchestrator," "coding agent," and
the model tiers are roles, not products (see **Compatibility**).

## Install & use

These are plain files — adopt them however your agent loads skills:

```bash
# get the package
git clone https://github.com/ernestodeoliveira/security-over-velocity
cd security-over-velocity
```

- **All skills:** point your agent's skill loader at the `skills/` directory.
- **One skill:** copy a single `skills/<slug>/` folder into your own skills directory; each is self-contained.
- **Entry point:** load `dev-workflow` first; it routes each task to the single sub-skill that fits.
- **Roles, not products:** "orchestrator" and "executor" are roles; "most capable model" and "cheapest model" are tiers. Any concrete tool named in a skill is an adaptable example — swap it for your equivalent.

## Compatibility

**Primary target: Claude Code** — that's where the workflow runs end to end today (skill loading, `dev-workflow` routing, the
brief-delegation loop, and the description triggering, tuned on a Claude session). The deterministic `tools/` harness is plain Python and
runs anywhere.

**Portable to other agent CLIs by design.** The skills are markdown following the open [agentskills.io](https://agentskills.io) standard;
the only Claude-Code-specific surface is the **tool names** (`Read`/`Grep`/`Glob`/`Write`/`Edit`/`Bash`) in `allowed-tools` and the bodies.
Bringing the set to Codex, opencode, Gemini CLI, or Copilot is a **tool-name mapping layer, not a rewrite** — the same approach the 
Superpowers project uses to run one skill set across many CLIs. Those mappings aren't shipped yet, so Claude Code is the supported runtime
today, with multi-CLI support a planned near-term add.

## Validate before you trust

The conventions are locked by three dependency-free checks, run locally and in CI
(`.github/workflows/skills-lint.yml`):

```bash
python3 tools/lint_frontmatter.py skills        # frontmatter + structure (least-privilege, sections)
python3 tools/scan_forbidden_terms.py           # domain-boundary scan (word-boundaried deny-list)
python3 tools/check_self_containment.py skills   # cross-refs resolve; each Procedure stands alone
```

Or, for one skill, the bundled wrapper: `skills/skill-authoring/scripts/validate_skill.sh skills/agent-security`.

Triggering is measured separately: each skill carries an `evals/<slug>/trigger-eval.json`
(should-/should-not-fire cases, including sibling near-misses) so a description can be scored
on a real Claude session rather than trusted by eye.

## Scan your own AI-built project

This package is the discipline side of shipping with AI. If you want a fast read on where an
AI-built codebase actually stands on security — before adopting any methodology — I run a free
scan for vibe-coded projects:

**→ [SecureMyVibe — free security scan](https://www.securemyvibe.ai/)**

The skills here stay vendor-neutral; that link is the one place I point you at a tool, and it's
optional.

## Authoring & contributing

New skills are authored against the `skill-authoring` skill and must pass the three checks
plus a trigger eval. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Provenance

The canonical methodology source lives under [`reference/`](reference/):
`workflow-definition-complete.md` (English, canonical) with `workflow-definicao-completa.md`
(PT) and `workflow-definicion-completa.md` (ES) as aligned mirrors kept for future
localization. These three files are verbatim source kept for provenance, not generated skills.
Each skill's load-bearing claims are grounded in cited external sources, listed in that skill's
`references/`.

## License

Apache-2.0 — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). Each skill also carries the SPDX
`license: Apache-2.0` in its frontmatter.
</content>
</invoke>
