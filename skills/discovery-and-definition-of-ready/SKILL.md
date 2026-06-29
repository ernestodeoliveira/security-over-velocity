---
name: discovery-and-definition-of-ready
description: "Use when opening any new feature or step, before any spec or code — even if the user shows up already 'knowing what they want' and never asks for a discovery phase. It interviews for the real intent and gates entry on a Definition of Ready, so the work that starts is the work actually wanted; for turning that confirmed intent into an executable spec with acceptance criteria, use spec-driven-development instead."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I run this at the very front of every new feature or step — the intake interview that happens
before a single line of spec or code. I reach for it hardest in the case that feels like it
needs it least: the user shows up "already knowing what they want" and never asks for a
discovery phase. That confident framing is exactly where I build the wrong thing, because the
first interpretation I form is almost never the whole intent — it is the visible tip of it.

This is the *intake interview plus a readiness gate*, not the artifacts that come after it. I am
not writing the spec here — that is `[[spec-driven-development]]`, which I hand the confirmed
intent off to. I am not choosing the technical approach either — that is solution-design. My
single job is to surface the real intent, the edge cases, the trade-offs, and the boundaries,
then prove the work is *ready* to start before anyone starts it.

The named anchor is the **Definition of Ready** (DoR) — the Agile/Scrum entry gate, the mirror
image of a Definition of Done. Where DoD says "this work is finished," DoR says "this work has a
clear spec, defined acceptance criteria, known dependencies, mapped edge cases, and an explicit
out-of-scope line — so it is safe to begin." The full copy-in checklist lives in
`assets/dor-checklist.md`. Poor or skipped requirements work is a leading cause of project
failure, and the cheapest place to catch a misunderstanding is here, in conversation,
not later in rework — so I treat the few minutes of interviewing as the highest-leverage minutes
in the whole task.

## Procedure

1. **Interview for intent — one question at a time.** Probe four lenses: implementation reality,
   UX/user experience, edge cases and exceptions, and trade-offs. Ask a single focused question,
   wait for the answer, let it reshape the next question. *Why:* a wall of ten questions gets a
   rushed paragraph that confirms my own assumptions; a single live question forces the user to
   reveal the part of the intent I had wrong, which is the part that matters most.
2. **Draft the spec from what was actually said.** Write down the intent, the desired behavior,
   and the constraints in the user's terms — not a polished rewrite that quietly reinterprets
   them. *Why:* writing it down converts a vague verbal agreement into something concrete the
   user can correct; if I cannot write it plainly, I have not understood it yet and need step 1
   again.
3. **State a confidence number (0–100%) before advancing.** Out loud, name how confident I am
   that this spec is the work actually wanted. Only move toward the DoR check near ~95%.
   *Why:* a confidence number turns a silent gut feeling into a decision I can be held to.
   Heuristic: if I cannot predict the next three questions the user would ask and how they'd
   answer, the number is too high and I keep interviewing — a high number with no basis is
   overconfidence, not readiness.
4. **Check the Definition of Ready.** Walk the five gates: clear spec, acceptance criteria
   defined, dependencies known, edge cases mapped, out-of-scope explicit. Each acceptance
   criterion must be testable — if I cannot write a test from it, it is not yet defined.
   *Why:* the DoR is what converts "feels ready" into objective evidence of ready; criteria
   written before work starts describe what is *needed*, while criteria written mid-build only
   describe what got built.
5. **Close with a restate that includes an explicit "Out of scope" line.** Read back a short
   summary: what we are building, the acceptance criteria, and — separately and explicitly —
   what we are *not* doing this round. *Why:* the out-of-scope line is the cheapest scope-creep
   defense there is; naming the non-goals now prevents the silent expansion that turns a one-day
   task into a one-week one. Only after this restate is confirmed do I release the work for the
   spec and implementation.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "The user clearly knows what they want — skip discovery and start building." | The confident framing is the first interpretation, not the full intent; building on it is the single biggest source of rework. | Run the interview anyway (step 1); the strong-framing case is the one that needs it most. |
| "I'll dump all my questions at once to save time." | A batch of questions gets a rushed, assumption-confirming answer and hides the one gap that matters. | Ask one question, let the answer steer the next (step 1). |
| "It feels ready — let's go." | "Feels ready" is an uncalibrated gut feeling, not evidence; overconfidence is the failure mode here. | State a confidence number and only advance near ~95%; if you can't predict the next 3 Q&A, keep interviewing (step 3). |
| "Acceptance criteria can wait — we'll firm them up while building." | Criteria written mid-build describe what got built, not what was needed; entering implementation without them invites the wrong thing. | Define testable acceptance criteria in the DoR before release (step 4). |
| "Scope is obvious, no need to write what's out." | Unstated non-goals are where scope silently creeps; "obvious" boundaries differ per reader. | State an explicit out-of-scope line in the closing restate (step 5). |

## Pitfalls

- **Skipping discovery and building the wrong thing** — the most expensive failure; the cost of
  a misunderstanding compounds the further downstream it is caught, and discovery is the cheapest
  place to catch it.
- **Entering implementation without acceptance criteria** — without a testable bar for "right,"
  every reviewer and every test interprets the goal differently, and "done" becomes a matter of
  opinion.
- **Treating the first interpretation as the intent** — the opening framing is a hypothesis to
  test against the user, not a fact to act on; calibrate it with the confidence number before
  trusting it.
- **Letting the DoR become bureaucracy** — the gate exists to produce evidence of readiness, not
  paperwork; keep it a lightweight, honest checklist, and if a gate genuinely does not apply,
  say so explicitly rather than rubber-stamping it.

## Verification (exit gate — do not advance until these pass)

- [ ] A written spec exists, drafted from what the user actually said, not a silent reinterpretation.
- [ ] The Definition of Ready checklist is checked off: clear spec, acceptance criteria defined (each testable), dependencies known, edge cases mapped, out-of-scope explicit.
- [ ] An explicit "Out of scope" line was stated in the closing restate and confirmed by the user.
- [ ] A confidence number was stated and was high enough to advance — ~95% as a calibration heuristic, not a measured threshold — with the next-3-questions check applied honestly.
- [ ] The confirmed intent is ready to hand to `[[spec-driven-development]]` for the executable spec.
