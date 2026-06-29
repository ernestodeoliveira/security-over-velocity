---
name: spec-driven-development
description: "Use when implementing any feature or non-trivial change, or whenever the correct behavior could be ambiguous — even if the user only describes the result and never asks for a 'spec'. It pins behavior in a written specification with acceptance criteria before code exists, so the model cannot fill ambiguity with confident guesses; for discovering which problem to spec, use discovery-and-definition-of-ready, and for choosing how to build it, use solution-design."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this on every non-trivial feature or change, and the instant I notice that the
correct behavior could be read more than one way. That ambiguity is the trap: where a human
would stop and ask, the model fills the gap with a confident guess — picks an auth scheme,
invents an error code, decides what "handle gracefully" means — and the guess looks like
working code until it dies in production days later. So I write the *what* and *why* down,
with acceptance criteria, **before any code exists**. This fires even when the user only
described a desired result and never said the word "spec" — the absence of a spec is exactly
when I need one most.

This is the WHAT/WHY layer, not its neighbors. `[[discovery-and-definition-of-ready]]` finds
*which* problem is worth solving; `[[solution-design]]` chooses *how* to build it; this skill
pins *what correct looks like* once those are settled. The acceptance criteria I enumerate here
are the input to `[[test-driven-development]]` — each AC becomes a test that fails first, which
is what actually pins behavior on disk.

The anchor is **the spec is the guardrail AI can't fake**: a prose plan in the chat can be
hand-waved past, but an acceptance criterion that a test either meets or doesn't is a contract
the model cannot talk its way around. The counterintuitive part — the disciplined mode usually
*ships faster* — is in the Procedure.

## Procedure

1. **Write the spec first: the *what* and the *why*, before any code.** State the behavior
   you want and the reason it matters, in a durable file (not just the chat). Mark every
   genuine unknown with an explicit `[NEEDS CLARIFICATION]` tag rather than picking for the
   user. *Why:* by widely-cited industry estimates, roughly half of software defects originate
   in requirements rather than in code (see `references/requirements-defects.md`), and the
   unmarked unknown is precisely where the model substitutes a confident guess; a visible
   clarification marker stops the guess and routes the gap back to a human.
2. **Enumerate testable acceptance criteria AND the edge cases.** Each AC is a concrete,
   checkable statement of behavior — "WHEN the query fails, the system returns 503", not
   "handles errors gracefully" — and the list must include the boundary and failure paths,
   not just the happy one. *Why:* a vague AC tells you nothing and silently re-admits the
   ambiguity you just spent the spec removing; the edge cases are where the expensive,
   late-discovered defects live, so naming them now is the cheapest they will ever be to fix.
3. **Pick the disciplined mode deliberately.** With the same request you have three modes
   (detailed in Pitfalls): code-on-the-spot, prose-plan-then-code, or spec → failing tests →
   green on disk. Choose the third unless the work is genuinely throwaway. *Why:* the
   disciplined mode names the bug from the first card and usually reaches *correct* sooner —
   it skips the mid-flight debug loops the other two pay for. Rigor is the shortcut, not the
   tax; the only time it is overkill is work you will delete.
4. **Hand the acceptance criteria to the red tests.** Turn each AC into a test that fails
   before the code exists ([[test-driven-development]] covers the red-green discipline). *Why:*
   prose acceptance criteria are still just prose — a test that fails first is the executable
   contract that pins the critical behavior so a future change can't silently break it.
5. **Tie each commit back to an acceptance criterion.** Reference the AC it satisfies in the
   commit (a Conventional-Commits body line or trailer is a fine vehicle), so the change has a
   traceable line back to the spec. *Why:* this is a lightweight requirements-traceability
   matrix — it lets a reviewer confirm the code does what was specified and nothing it wasn't,
   and it makes unrequested scope creep visible instead of invisible.
6. **Keep the spec when the work is durable.** If the feature will outlive this session, leave
   the spec and its AC on disk next to the code. *Why:* the spec is the contract the next
   agent or human reuses months later to understand *why* the code behaves as it does;
   throwing it away discards the most valuable artifact the work produced.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "I understand it well enough — just code it (code-on-the-spot)." | Fastest to *something on screen*, slowest to *correct*: no test or reviewer catches the silent bug, so it ships and dies days later. | Write the spec and AC first, then code against them (steps 1–3). |
| "I planned it in the chat, that's basically a spec (prose-plan-then-code)." | Right thinking, but prose is not an executable contract — no failing test pins behavior, and saving it is optional, so it evaporates. | Convert the plan into testable AC and red tests, on disk (steps 2, 4). |
| "'Handle errors gracefully' is a good enough acceptance criterion." | A vague AC silently re-admits the ambiguity; the model fills it with a guess and you can't tell pass from fail. | Make every AC concrete and checkable, edge cases included (step 2). |
| "Just guess the unknown so I don't block the user." | A confident guess on auth, an error code, or a default looks like working code and surfaces as a production incident. | Tag the unknown `[NEEDS CLARIFICATION]` and route it back, don't decide it (step 1). |
| "The spec did its job, I'll delete it now." | On durable work the spec is the contract the next maintainer needs; discarding it throws away the why. | Keep the spec and AC on disk beside the code (step 6); only discard true throwaway work. |

## Pitfalls

- **The three modes, named** — with the *same* request you can (1) **code on the spot** — no
  plan, fastest to a screen, slowest to correct, nothing catches the silent bug; (2) **plan in
  the chat then code** — right thinking and atomic commits, but the plan is prose, not an
  executable contract, and saving it is optional; or (3) **spec → failing tests → green, on
  disk** — names the bug from the first card, enumerates edge cases, ties commits to AC, and
  leaves a durable contract. Mode 3 is the discipline this skill installs.
- **The counterintuitive flip** — mode 3 usually *ships faster*, not slower, because it avoids
  the debug loops the other modes pay for mid-flight. Treating the spec as a tax is the
  misconception; rigor is the shortcut. The one caveat: it is overkill only if you will throw
  the work away.
- **Coding before specifying** — the most common slip; the spec stops being a guardrail the
  moment a line of implementation precedes it.
- **Treating the prose plan as if it were a contract** — a chat plan can be hand-waved past; an
  acceptance criterion a test must meet cannot.

## Verification (exit gate — do not advance until these pass)

- [ ] A written specification exists on disk, stating the *what* and the *why*, with any genuine unknown tagged `[NEEDS CLARIFICATION]` rather than guessed.
- [ ] Acceptance criteria are enumerated, each one concrete and testable, and the edge/failure cases are included — not just the happy path.
- [ ] The critical behavior is pinned by at least one test that **failed first** ([[test-driven-development]]).
- [ ] Each commit traces back to the acceptance criterion it satisfies, so the code maps to the spec and unrequested scope is visible.
- [ ] If the work is durable, the spec and its AC are kept on disk beside the code, not discarded.
