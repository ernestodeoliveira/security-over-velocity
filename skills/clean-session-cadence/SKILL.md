---
name: clean-session-cadence
description: "Use when a task is big enough to tempt a single big-bang build, or when the context window starts to fill and the agent's output begins to drift — even when no one asks for a clean session or a particular cycle. It works the task in thin vertical slices with the plan persisted as a durable artifact, so a bad output is cheap to discard and the working window stays lean across separate sessions; for pushing the read-heavy and verification work into isolated windows so the main context stays clean, use subagent-context-hygiene."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this the moment a piece of work is large enough that the tempting move is to point
the agent at the whole thing and let it run — and again whenever I feel a session getting heavy,
the context filling, and the agent's answers starting to drift. Both are the same failure
waiting to happen: a long, monolithic session where the context window is stuffed, the reasoning
degrades turn by turn, and one bad output near the end is expensive because everything was
entangled in one place.

The anchor is **thin vertical slices**, with context treated as the scarce resource, worked in my
own research-then-plan-then-implement cadence. A vertical slice is a thin, end-to-end piece that
stands on its own; I plan it in one session and implement it in another, with the plan written to
disk as a durable artifact between them. That separation is the whole trick: the reasoning lives
in the artifact, not in the chat, so throwing away a bad implementation costs almost nothing — I
keep the plan and re-run the implementation cleanly. The vertical-slice practice and the
context-window reasoning this leans on are cited with sources in `references/cadence.md`.

I keep the working window lean — a useful **calibration heuristic, not a measured threshold**, is
to keep context around 40–60% and open a fresh session before it gets stuffed. The plan artifact
is what makes a fresh session cheap: it carries the decisions forward so the new session starts
sharp instead of re-deriving everything. The complementary move — pushing the read-heavy and
verification work into *isolated* windows so it never touches the main context at all — is
`[[subagent-context-hygiene]]`; this skill is about the cadence of the main thread itself.

## Procedure

1. **Decompose the work into thin vertical slices.** Cut the task into end-to-end pieces small
   enough that one slice fits comfortably in a single session, each delivering something whole
   rather than a horizontal layer. *Why:* a slice that fits in one lean window never forces the
   context-stuffing that degrades reasoning; slicing end-to-end (not by layer) keeps each piece
   independently shippable and independently discardable, so a wrong one is contained.
2. **Research and plan a slice in one session; write the plan to disk.** Do the thinking — the
   unknowns, the approach, the acceptance criteria — and persist it as a durable artifact (a
   `plan.md` or equivalent), not just chat history. *Why:* a plan that lives only in the
   conversation evaporates when the session ends or compacts; on disk it becomes the reusable
   bridge that lets the next session — or a retry — start from settled reasoning instead of
   reconstructing it.
3. **Implement the slice in a separate session against that plan.** Open a fresh session whose
   job is to execute the written plan, keeping planning and implementing in different windows.
   *Why:* separating the two keeps each window's working set small and keeps the later review
   honest — an implementation session that also did the planning carries all the planning context
   as noise and reviews its own assumptions.
4. **Compact status back into the plan, don't accumulate it in the session.** As work lands,
   write the state (what's done, what's left, decisions made) back into the durable artifact and
   let the session shed the detail. *Why:* the artifact, not the context window, is the source of
   truth for progress; compacting into it means a fresh session can resume exactly, while letting
   status pile up in the window is what pushes context past the point where quality drops.
5. **Open a fresh session before the window gets stuffed.** When context approaches the lean
   ceiling, start a new session from the plan rather than pushing the current one further. *Why:*
   reasoning degrades and cost rises as a window fills; a fresh session anchored on the artifact
   is cheaper and sharper than thrashing in a full one — the ~40–60% figure is a calibration
   heuristic, not a measured threshold: a prompt to reset early, not a precise limit.

The concrete tooling — where the artifact lives, how sessions are opened — is an adaptable
example; the rule is **slices + a durable plan + separate, lean sessions**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "It's one feature — just build it all in a single long session." | A monolithic session stuffs the context window; reasoning degrades and one late mistake is expensive because everything is entangled. | Decompose into thin vertical slices, each sized to a single lean session (step 1). |
| "Keep the plan in the chat — re-reading the thread is fine." | Chat history evaporates on session end or compaction; the next session re-derives the reasoning from scratch and may diverge. | Persist the plan to disk as a durable artifact before implementing (step 2). |
| "Plan and implement in the same window — switching sessions is friction." | The implementation window carries all the planning context as noise and ends up reviewing its own assumptions. | Plan in one session, implement in a separate one against the written plan (step 3). |
| "Let the session run — I'll start fresh only when it actually breaks." | By the time it "breaks," quality has already been degrading and cost rising for many turns. | Reset early: open a fresh session from the artifact as the window approaches the lean ceiling (steps 4–5). |
| "Slice horizontally — do all the data layer, then all the UI." | Horizontal layers aren't independently shippable or discardable; a problem in one cuts across every later slice. | Slice vertically: thin end-to-end pieces that each stand alone (step 1). |

## Pitfalls

- **The big-bang session** — pointing the agent at the whole task at once; the window fills, the
  reasoning drifts, and a late error is costly because nothing was isolated.
- **The disposable plan** — treating the plan as chat rather than a saved artifact, so each
  session pays to rediscover it.
- **Mixed-concern sessions** — planning, implementing, and reviewing in one window, which both
  bloats the working set and pollutes the review.
- **Running past the ceiling** — pushing a stuffed session further instead of resetting, paying
  in degraded quality and rising cost.
- **Slices that aren't thin** — a "slice" that quietly grows back into a big-bang reintroduces
  exactly the bloat the cadence exists to prevent.

## Verification (exit gate — do not advance until these pass)

- [ ] The work is decomposed into thin, end-to-end vertical slices, each sized to a single session.
- [ ] A durable plan artifact exists on disk for the slice (not only in the session history).
- [ ] Planning and implementation ran in separate sessions, each with a lean working window.
- [ ] Status is compacted back into the plan artifact, so a fresh session can resume exactly.
- [ ] Context was kept lean (the ~40–60% figure used as an early-reset prompt, a calibration heuristic — not a measured threshold), with fresh sessions opened from the artifact rather than over-stuffed ones pushed further.
