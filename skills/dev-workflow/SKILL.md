---
name: dev-workflow
description: "Use when the user names a new feature, product area, or chunk of work to build but has not yet named a specific discipline — the entry-point that routes the task to the one sub-skill that fits rather than trusting memory to pick the right method mid-session. Fires on open-ended starts: 'build the billing page', 'tackle the onboarding redesign', 'kick off the CLI', 'get a proper dev process running'. Does not fire when the ask already targets a concrete discipline: debugging a specific failure, migrating a column, writing a postmortem, reviewing a PR, profiling a slow endpoint, rolling out a flag — those go to their own skill. Holds the one rule that no speed pattern runs without its guardrail and routes to the phase skills that carry each phase's actual method."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I load this first — at the very start of any feature, change, or step, and again the moment I
notice I'm working with no skill driving. It's the master loop of the whole package: the entry
point that reads what the task actually is and routes it to the one sub-skill that fits, rather
than running every phase by rote or trusting myself to remember the discipline mid-session. When
the user only describes what they want built or done ("add a profile page", "set up team
workspaces", "kick off the new CLI") without naming a skill or saying "workflow", this is the
skill that fires first and sends the work to the right place. When the ask already names one
specific discipline ("this exact test is flaky", "migrate this table without downtime", "write
the postmortem"), that discipline's own skill is the better entry point, and I let the router
yield to it rather than duplicate its trigger.

Two things make it a loop and not a checklist. First, it **routes by the task that arrived**, not
by a fixed linear pass — a bug goes straight to debugging, a slow page to performance, an
unclear ask to discovery; forcing every task through the same sequence wastes effort and
misroutes. Second, it **loads only the skill the current slice needs**, on demand — pulling all
forty bodies into context buries the relevant one and burns the scarce resource (see
`[[subagent-context-hygiene]]`). The full task-type→skill lookup and the per-phase sequence live
in `assets/routing-table.md`; I consult it, I don't memorize it.

The one rule the loop enforces above all is the package's founding fusion: **no speed pattern
runs without the guardrail that anchors it.** Parallelism rides on isolated worktrees and an
end-to-end gate; external tools and unattended fleets ride on `[[agent-security]]`; a fast
rollout rides on observability and a tested rollback. This skill *routes and sequences* — it
never replaces a sub-skill's own Procedure. The method that does each phase's work belongs to
that phase's skill; my job here is to send the work there and to refuse the accelerator until
its guardrail is in place.

## Procedure

1. **Route by the task that actually arrived (and load this loop first).** Read the real intent
   and pick the single entry skill that matches it — vague idea → `[[discovery-and-definition-of-ready]]`;
   new behavior → `[[spec-driven-development]]` (+ `[[solution-design]]`); something broke →
   `[[systematic-debugging]]`; slowness → `[[performance-optimization]]`; going to production →
   `[[safe-rollout]]`/`[[safe-migrations]]`; an incident → `[[incident-response]]`; the full map is
   in `assets/routing-table.md`. *Why:* routing sends the work straight to the discipline that
   fits, where a fixed linear pass would waste effort on phases the task doesn't need and apply
   the wrong method (debugging is not specifying).
2. **Pull in only that one skill, on demand — not the whole catalog.** Load the routed skill's
   body now and the next phase's body when you reach it, never all of them up front. *Why:*
   context is the scarce resource; loading forty skill bodies buries the one that matters and
   spends the window on noise. Progressive disclosure keeps the loaded context equal to what the
   slice actually needs.
3. **Drive the work in thin vertical slices, each through its phase sequence.** Take one small
   end-to-end slice and move it intake (DoR) → context → cadence → build → review → exit (DoD) →
   lock → protect → measure, loading each phase's sub-skill as you arrive (the sequence is in
   `assets/routing-table.md`). *Why:* a slice that runs intake-clean to exit-clean is cheap to
   throw away and redo if it's wrong; one big linear pass makes a bad output expensive and hides
   which phase failed.
4. **Pair every accelerator with the guardrail that anchors it — the rule of the loop.** Before
   running any speed pattern, load its guardrail first: `[[parallel-orchestration]]` only behind
   `[[parallel-worktrees]]` + `[[e2e-as-final-gate]]`; `[[external-tools-and-mcp]]` and
   `[[scheduled-autonomous-agents]]` only behind `[[agent-security]]`; `[[safe-rollout]]` only
   behind `[[production-observability]]` and a tested rollback. *Why:* a speed pattern without its
   guardrail is precisely how a loop moves fast and breaks things in production — the guardrail is
   what makes the acceleration safe, so it is a prerequisite, not a follow-up.
5. **Gate the exit on evidence, not status.** Close a slice only when its exit gate passes —
   `[[definition-of-done]]` met, `[[deterministic-gates]]` green, the acceptance criterion traced
   through `[[ac-traceability-pipeline]]`. *Why:* tasks-checked-off is not goal-achieved; a slice
   can be "complete" and still wrong. The loop ends on proof a gate passed, not on a status flag.
6. **Keep the cross-cutting levers in reach the whole way.** Context hygiene, `[[cost-dials]]`,
   parallelism, `[[self-learning-memory]]`, and external reach are not a phase — they tune *how*
   the loop runs across every slice. *Why:* these change cost, context, scale, and learning
   without changing the route, so they apply continuously rather than at one step.
7. **Re-route the moment the task changes under you.** If a build slice turns into "something
   broke," switch to `[[systematic-debugging]]`; if it turns into a live outage, switch to
   `[[incident-response]]`. *Why:* the loop follows the task, not a script; carrying a route to
   the end after the task has changed applies a finished plan to a problem it no longer fits.

The concrete phase names, gate runners, and the routing lookup are adaptable to the project —
the substance is the loop: **route by task, load only what the slice needs, and never accelerate
without the anchoring guardrail.**

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "I know this task — skip the workflow and just start coding." | With no skill driving, the discipline (intake, spec, tests, gates) silently never happens; it's speed now and rework later. | Load this loop first even when the task looks obvious, and let it route to the one skill that fits (steps 1–2). |
| "Run all the phases in order, every time." | A fixed linear pass burns effort on phases the task doesn't need and misroutes — a bug forced through new-feature specification. | Route by the task that actually arrived; drive only the phases the slice genuinely needs (steps 1, 3). |
| "Load every skill up front so I have them all handy." | Pulling forty bodies into context buries the relevant one and spends the scarce window on noise. | Load only the skill the current slice needs, on demand (step 2). |
| "Ship the parallel / rollout / autonomous speedup now; add the guardrail later." | A speed pattern without its anchoring guardrail is exactly how the loop moves fast and breaks production. | Pair every accelerator with its guardrail before it runs, never after (step 4). |
| "Every task is checked off, so we're done." | Tasks-done is not goal-achieved; without the exit gate a slice can be "complete" and still wrong. | Close each slice on evidence — DoD met, gates green, AC traced (step 5). |
| "It became a different task, but I'll finish the route I started." | Forcing a finished route onto a changed task applies the wrong discipline to it. | Re-route the moment the task changes — build-that-broke becomes systematic-debugging (step 7). |

## Pitfalls

- **No loop at all** — starting work with no skill driving, so the whole discipline is left to
  memory and quietly skipped under load.
- **One linear pass instead of routing** — treating the phase order as a fixed rail rather than a
  default, which wastes effort and sends tasks to the wrong discipline.
- **Loading the whole catalog** — pulling every skill into context instead of the one the slice
  needs, burying the signal and burning the window.
- **Accelerating without the guardrail** — the single most dangerous shortcut; each speed pattern
  (parallelism, rollout, autonomy, design-as-code) has an anchoring guardrail that must load
  first.
- **Coarse passes instead of thin slices** — driving a whole feature in one pass rather than per
  fine-grained slice, so a bad output is expensive and the failing phase is hard to locate.
- **Ending on status, not evidence** — calling a slice done because a box is checked rather than
  because its exit gate demonstrably passed.

## Verification (exit gate — do not advance until these pass)

- [ ] This loop loaded **first**, before any action, and routed by the actual task type rather
      than running a fixed linear pass.
- [ ] Only the sub-skill(s) the current slice needs were loaded, on demand — not the whole catalog.
- [ ] The work moved in thin vertical slices, each running intake-clean (DoR) to exit-clean
      (`[[definition-of-done]]` met and `[[deterministic-gates]]` green).
- [ ] No speed pattern ran without its anchoring guardrail (parallelism ↔ worktrees + E2E;
      external tools / autonomous fleets ↔ `[[agent-security]]`; rollout ↔ observability + tested
      rollback).
- [ ] Every routing-table entry used resolves to a shipped sub-skill, and the slice closed on
      evidence — the acceptance criterion traced, not a status flag.
