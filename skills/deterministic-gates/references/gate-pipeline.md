# Gate pipeline — ordered gates, Shift-Left, hook↔CI mirroring

This reference backs the `deterministic-gates` skill. It describes the ordered gate pipeline,
the Shift-Left rationale for that order, how a local hook mirrors a server-side CI check, the
pre-commit layer, and the session-start skill-injection idea. The skill's Procedure is
self-contained; this document holds the supporting detail and the cited sources.

## Contents

- [The ordered gate pipeline](#the-ordered-gate-pipeline)
- [Shift-Left rationale (why this order)](#shift-left-rationale-why-this-order)
- [Advisory prose vs. deterministic lock](#advisory-prose-vs-deterministic-lock)
- [Hook ↔ CI mirroring and the pre-commit layer](#hook--ci-mirroring-and-the-pre-commit-layer)
- [Hard gate vs. soft gate](#hard-gate-vs-soft-gate)
- [Build Cop: the owner of a red signal](#build-cop-the-owner-of-a-red-signal)
- [Session-start skill injection: discovery as a gate](#session-start-skill-injection-discovery-as-a-gate)
- [Adaptable example (vendor-neutral)](#adaptable-example-vendor-neutral)
- [Sources](#sources)

## The ordered gate pipeline

Run the gates in this fixed sequence, failing the whole pipeline if any single gate fails:

| # | Gate | What it proves | Cost / speed tier |
|---|------|----------------|-------------------|
| 1 | LINT | style and lint rules hold | seconds (cheap) |
| 2 | TYPE | static types check | seconds (cheap) |
| 3 | UNIT | isolated logic is correct (no external deps) | seconds–low minutes (cheap) |
| 4 | BUILD | the artifact compiles/assembles | low minutes (medium) |
| 5 | INTEGRATION | components work together with their dependencies | minutes (expensive) |
| 6 | E2E | the product behaves end-to-end | minutes–tens of minutes (most expensive) |
| 7 | SECURITY | the security review pass clears | minutes (expensive) |
| 8 | BUNDLE | shipped size/footprint is within budget | low minutes (medium) |

This maps onto a standard test taxonomy that classifies tests by their dependencies and the
time they take to run: fast in-memory unit tests first, then functional/integration tests that
require additional dependencies, then full-deployment end-to-end checks. The principle — "favor
tests with the fewest external dependencies, and run most tests as part of the build" — is what
keeps the early gates cheap and fast. (See Microsoft DevOps test taxonomy in Sources.)

The order is part of the discipline: a defined sequence makes the gate set auditable and
reproducible, and "no gate skipped" is the rule that keeps the lock from quietly decaying back
into advice.

## Shift-Left rationale (why this order)

**Shift-Left** means moving quality upstream — performing testing and checks earlier in the
process. Two payoffs:

1. **Fail fast, fail cheap.** Catch what you can locally before it costs CI minutes; catch
   integration issues before they block the team. Front-loading the seconds-fast gates (lint,
   type, unit) means a failure surfaces almost immediately, instead of after an hour spent on
   slow e2e and full builds. Shifting left "reduces both the time it takes for tests to run,
   and the impact of failures later in the cycle."
2. **A trusted signal.** Once a CI signal is fast and reliable, it becomes a trusted indicator
   for product quality. Trust matters operationally: a slow or flaky gate is one the team
   learns to route around, which silently demotes the lock back to advice.

Concrete guidance from the taxonomy: unit-tier tests should be very fast (one published target
is sub-second per test, with no single test exceeding ~2 seconds) so the cheap layer stays
cheap. Treat any test that has crept over its time budget as a bug to fix. (See Sources;
exact thresholds are illustrative — set the budget the project's stack can sustain.)

## Advisory prose vs. deterministic lock

The core distinction the skill turns on:

- **Advisory** — instructions in a CLAUDE.md / AGENTS.md / README / system prompt. They are
  valuable for humans and useful for steering an agent, but they are *suggestions*: an LLM's
  output is probabilistic, so editor-time or prompt-time guidance can be deprioritized,
  forgotten across a long session, or skipped. The model *can* ignore documentation.
- **Deterministic** — a hook plus an exit code. This runs *outside* the model's reasoning, so
  it cannot be argued past or "forgotten." A non-zero exit (in some agent runners, a specific
  blocking exit code) refuses to let work continue until the code is clean. The model has no
  choice but to comply, because the underlying tool will not let it proceed.

The rule, therefore, is "lock it in the linter/CI, not the reminder." Anything that must be
absolute is promoted from prose to a blocking check; advisory conventions that don't warrant a
hard block stay as prose.

## Hook ↔ CI mirroring and the pre-commit layer

Encode the **same** checks in three places so the lock has no hole:

- **Local commit hook (pre-commit).** The cheapest quality gate available — runs on the
  developer's machine at commit time with zero CI cost. Best for fast formatters and linters
  and for secret scanning (once a secret is in history it is too late, even if CI later catches
  it). Local hooks are bypassable (e.g., `--no-verify`), so they are a fast first line, not the
  authoritative one.
- **Agent/tool hook.** For an AI coding agent, a hook that runs after the agent edits code and
  blocks on a non-zero exit keeps the agent inside the rules deterministically, mid-session.
- **Server-side CI required status.** The authoritative gate that runs for everyone on every
  pull request / merge and that no one can bypass. This is the lock that actually holds.

Divide responsibilities by execution time: rapid checks locally for immediate feedback;
comprehensive, time-consuming checks (integration, e2e, full build) reserved for CI. The cheap
local layer prevents the majority of CI failures; CI remains the gate that cannot be skipped.

## Hard gate vs. soft gate

A **hard gate** prevents the merge entirely until the issue is fixed. A **soft gate** (or
"warning gate") allows the merge but flags the issue for later remediation. For anything that
must be absolute, use a hard gate — a soft gate is effectively advisory because nothing is
prevented. Reserve soft gates for genuinely informational signals, and calibrate by risk:
critical issues as hard blockers, minor ones as warnings.

A common, safe rollout is to ship a new check in advisory mode first (post comments, don't
block) for a couple of weeks to measure false positives, then flip the status check to required
once it's calibrated.

## Build Cop: the owner of a red signal

Give CI a named owner — a "Build Cop" (a rotating role works well) — responsible for treating a
broken main-branch build as a stop-the-line emergency: the whole team holds further commits
until it is green again, and the owner of the change set that broke it leads the fix. Without an
owner, a red gate stays red, the team habituates to ignoring it, and the lock decays back into
advice.

## Session-start skill injection: discovery as a gate

Skill discovery should be a gate, not a habit. Relying on an agent to *remember* to load the
right routing/entry skill is the same advisory trap, one layer up.

- **Inject at session start.** A session-start hook deterministically pushes the routing/entry
  skill's context into the conversation window every time a session begins — unlike a CLAUDE.md
  file, which the agent can choose to ignore. The hook's stdout is added as extra context
  before the first prompt is handled.
- **Re-inject on compaction.** Long sessions get compacted; a session-start hook scoped to the
  "compact" trigger re-injects the same context afterward, so the instruction survives the loss
  of earlier history.
- **Prove it loaded first.** Add a test that fails if any action happens before the routing
  skill has loaded — turning "the skill was discovered" from an assumption into evidence.

When a session-start hook installs or updates skills, note that skill discovery normally runs
before the hook finishes, so newly written skill files may otherwise only appear in the next
session; a reload step (where the runner supports it) closes that gap.

## Adaptable example (vendor-neutral)

The concrete runner is an example, never a dependency — the rule is "advisory prose vs.
deterministic lock." A minimal illustration of a blocking local gate that mirrors CI:

```sh
#!/bin/sh
# pre-commit gate (illustrative) — same script the CI required-status job runs.
set -e                 # any non-zero exit aborts the commit / fails CI
run_lint               # 1 LINT      — cheap, fast (Shift-Left: first)
run_typecheck          # 2 TYPE      — cheap, fast
run_unit_tests         # 3 UNIT      — cheap, fast
run_build              # 4 BUILD
run_integration_tests  # 5 INTEGRATION
run_e2e_tests          # 6 E2E       — slowest; runs last
run_security_review    # 7 SECURITY
run_bundle_check       # 8 BUNDLE
# exits 0 only if every gate passed; otherwise blocks.
```

Swap `run_*` for whatever the project's stack already uses, and register the identical script
as a required status check in CI. The substance is: every gate present, cheap-first order, hard
block on failure, identical locally and in CI.

## Sources

- Shift testing left with unit tests (Microsoft Learn, Azure DevOps) — test taxonomy
  (unit/functional/integration tiers), unit-test speed budgets, "shift left reduces both test
  time and the impact of late failures," and a fast/reliable CI signal as a trusted quality
  indicator — https://learn.microsoft.com/en-us/devops/develop/shift-left-make-testing-fast-reliable — retrieved 2026-06-23 — high
- CI/CD Testing: Pipeline Quality Gates & Automation (Elio Navarrete) — "fail fast, fail
  cheap"; pre-commit hooks as the cheapest quality gate; ordering fast unit tests before
  slower integration/e2e — https://elionavarrete.com/blog/cicd-pipeline-testing.html — retrieved 2026-06-23 — med
- pre-commit vs. CI (Sebastian Witowski) — dividing responsibilities by execution time, rapid
  local feedback vs. comprehensive server-side validation — https://switowski.com/blog/pre-commit-vs-ci/ — retrieved 2026-06-23 — med
- CI Gating: Definition & Best Practices (Plexicus) — hard gate vs. soft/warning gate; a hard
  gate prevents the merge entirely until fixed; ordered gates between pipeline stages —
  https://www.plexicus.ai/glossary/ci-gating/ — retrieved 2026-06-23 — high
- Automated Code Validation: post-save hooks (Medium, F. Bourre) — hooks run outside the LLM's
  reasoning; exit code as a hard block the model cannot argue past or forget; advisory prompts
  are probabilistic — https://medium.com/@peterphonix/automated-code-validation-how-post-save-hooks-turn-ai-into-a-reliable-coding-partner-567beb5bca1c — retrieved 2026-06-23 — med
- Automated Style Guides: Enforcing Standards with CI (SitePoint) — documentation is
  suggestions, not enforcement; the model can ignore docs but cannot ignore a CI failure; the
  advisory-mode-then-required rollout — https://www.sitepoint.com/automated-style-guides-enforcing-coding-standards-with-continue-ci/ — retrieved 2026-06-23 — med
- Claude Code Hooks reference (official docs) — SessionStart hook sources (startup/resume/
  clear/compact), stdout injected as context, reloadSkills behavior — https://code.claude.com/docs/en/hooks — retrieved 2026-06-23 — high
- Session Start Hooks to force context into every session (MindStudio) — session-start hooks
  push context deterministically every time, unlike CLAUDE.md which the agent can ignore; the
  compact matcher re-injects after compaction — https://www.mindstudio.ai/blog/session-start-hooks-claude-code-force-context — retrieved 2026-06-23 — med
- Avoiding Build Breakage (Medium, BitsFactory) — a broken integration build is an emergency
  the whole team stops to fix; the change-set owner is responsible for the fix — https://medium.com/bitsfactory/avoiding-build-breakage-essential-practices-for-continuous-integration-2ac4094cbf10 — retrieved 2026-06-23 — med

### Uncertain / verify before quoting

- The exact unit-test time budgets (sub-second per test; no test over ~2 seconds) are the
  illustrative figures published in the Microsoft taxonomy for one team — treat them as a
  reference target, not a universal threshold; set the budget to what the project's stack can
  actually sustain.
- The specific blocking exit code an agent runner uses (e.g., a particular non-zero value
  treated as "block") is runner-specific — verify against the runner in use before relying on a
  literal code. The general mechanism (non-zero exit blocks) holds across runners.
- The advisory-then-required two-to-four-week rollout window is a commonly suggested practice,
  not a hard standard — calibrate to the project's tolerance for false positives.
