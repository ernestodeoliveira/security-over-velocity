---
name: orchestrator-executor
description: "Use when delegating implementation to an executor or running a fleet of agents — even if the request is just 'make this change' and no one mentions a model split. It separates planning, decomposition, delegation, and review on the most capable model from implementation on the cheapest one, and keeps the planner out of direct code edits; for the self-contained brief that carries each delegated change, use standard-change-prompt."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this the moment a task stops being a single edit I do myself and becomes work I
delegate — handing implementation to an executor, or fanning a change out across a fleet of
agents. Even when the request is just "make this change" and nobody said anything about a model
split, I run as the orchestrator: I plan, decompose, delegate, and verify; I do not touch the
code. The executor writes the code.

This is the canonical home of **the model split** — the most capable model does the thinking
(plan, decompose, delegate, review) and the cheapest capable model does the typing
(implementation). The anchor is "whoever verifies isn't whoever wrote it": the orchestrator
that planned and the model that implemented are not the model that signs off, so the review is
an independent pass rather than self-confirmation. The split pays off only when a precise plan
meets a verifiable check — a vague plan handed to a cheap executor buys cheap garbage.

This is the **role + split**, not the deliverables around it. The actual brief I hand each
executor — context, the change, and its check — is `[[standard-change-prompt]]`; this skill
decides who-does-what-on-which-tier and delegates *with* that brief. Tuning how much to spend
without losing quality (`[[cost-dials]]`) reuses the split set out here. Fanning the same
delegation out in parallel (`[[parallel-orchestration]]`) is the scale-out of this loop,
not this loop.

## Procedure

1. **Take the orchestrator role on the most capable model.** Own planning, decomposition,
   delegation, and review here — and read code only to verify what came back, never to edit it.
   *Why:* the capable model is where the leverage is (a good plan is what makes a cheap executor
   safe), and keeping the orchestrator's hands off the keyboard keeps its context lean and its
   later review honest — an orchestrator that wrote the code reviews its own assumptions.

2. **Decompose into delegable units, each with a verifiable check.** Break the work into pieces
   small enough to hand off, and for every piece state the objective check that proves it
   landed — a failing-then-passing test, a command that exits clean, an assertion over output.
   *Why:* the check is what lets a cheaper model implement safely; without it you are trusting
   the executor's self-report, and "it looks done" is not evidence.

3. **Delegate via the standard brief — do not implement.** Hand each unit to the executor as a
   precise, self-contained brief (`[[standard-change-prompt]]` is that brief): the context it
   needs, the exact change, and the check from step 2. *Why:* a precise plan plus a verifiable
   check is the whole reason the split works; a thin or ambiguous brief forces the cheap
   executor to guess, and guessing is where the quality drops.

4. **Run implementation on the cheapest capable model.** The executor — a less expensive tier —
   does the typing against the brief and reports back against the check. *Why:* most
   implementation against a clear, checked brief does not need a frontier tier, so cost drops
   sharply while quality holds — *provided the plan was good*. The savings come from the plan,
   not from hoping.

5. **Verify on the strong model — keep the reviewer capable.** Review what came back on the
   most capable tier: confirm the check passed, confirm the change matches the request, and read
   the diff with an adversarial eye. *Why:* the verifier is the safety net of the whole split;
   cheapening it is the one place the math stops working — a cheap reviewer rubber-stamps cheap
   work, and the independent-review benefit evaporates.

6. **Loop or escalate, never patch it yourself.** If the check fails or the diff misses the
   request, send it back with a sharper brief, or split the unit further; escalate the
   *implementation* tier only if the work genuinely needs it. *Why:* the orchestrator reaching
   in to "just fix it" collapses the separation of duties and re-pollutes its review context —
   the discipline only holds if the writing stays with the executor.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "I'm the capable model — I'll just make the edit, it's faster." | The orchestrator that writes the code then reviews its own assumptions; the separation of duties that makes the review worth anything is gone. | Stay in the orchestrator role: delegate the edit, read only to verify (steps 1, 3, 6). |
| "Save money — review on the cheap tier too." | The verifier is the safety net; a cheap reviewer rubber-stamps cheap work and the independent-review benefit disappears. | Keep the review on the most capable model; cheapen the implementer, never the verifier (step 5). |
| "The executor is cheap, so a loose one-liner brief is enough." | A vague plan plus a cheap executor produces cheap garbage — the executor fills the gaps by guessing. | Delegate a precise, self-contained brief with a verifiable check (steps 2–3). |
| "It's just 'make this change' — no need for the orchestrator/executor dance." | Single-edit framing is how the split quietly never happens; the planner ends up implementing and reviewing its own work. | Run the role split even for small delegated work; the request size doesn't change who verifies (When to Use, step 1). |
| "The executor said it's done — ship it." | A self-report is not evidence; the check is what proves the unit landed. | Verify the objective check on the strong model before advancing (steps 2, 5). |

## Pitfalls

- **The orchestrator editing code directly** — the single fastest way to destroy the
  separation of duties; reading to verify is fine, typing is not.
- **Cheapening the verifier** — the one tier that must stay capable; the review is the safety
  net the whole split rests on.
- **A vague plan handed to a cheap executor** — the split only pays off with a precise plan
  *and* a verifiable check; a loose brief turns the cost saving into rework.
- **Delegating without a check** — leaves you trusting the executor's self-report instead of
  proof, which quietly reintroduces the bias the split was meant to remove.
- **Treating fan-out as this skill** — running many executors at once is the scale-out
  (`[[parallel-orchestration]]`); the role + split set out here is its prerequisite.

## Verification (exit gate — do not advance until these pass)

- [ ] All code in the change was written by the executor; the orchestrator only read the code to verify, and made no direct edits.
- [ ] Each delegated unit carried a precise, self-contained brief and an objective, verifiable check.
- [ ] Implementation ran on the cheaper capable tier; planning, delegation, and review ran on the most capable tier.
- [ ] The review ran on the strong model and confirmed both that the check passed and that the change matches the request.
- [ ] Any failed unit was returned with a sharper brief or split further — not patched by the orchestrator.
