---
name: subagent-context-hygiene
description: "Use when a task is read-heavy or messy — sweeping many files, exploring a large or unfamiliar repository, or checking long outputs — before any of that lands in the main session. It keeps the main thread holding only the plan and the decisions by running the heavy, disposable reading in isolated windows that hand back only the signal, so the working context never fills with raw material; for fanning genuinely independent work across several agents to cut wall-clock time, use parallel-orchestration."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this whenever the work in front of me is read-heavy or messy — grepping a huge
monorepo for every caller, mapping an unfamiliar codebase, sifting a long log, or checking a
2000-line diff — and I catch myself about to pull all of that into the session I'm actually
reasoning in. The moment that raw material lands in the main context, it crowds out the plan and
the decisions, and it keeps costing me: anything pasted into the working window stays resident
and is re-read on every subsequent turn.

The anchor is **context is the scarce resource**. The main thread should hold the plan and the
decisions and very little else; the heavy, disposable work belongs in *isolated* windows whose
only job is to do the reading and hand back a short, signal-dense summary. That isolation is what
keeps the exploration's intermediate noise — the half-read files, the dead ends — out of the
context that has to stay sharp.

This is the hygiene of a *single* delegated read, not the scale-out. Running several genuinely
independent briefs in parallel to cut wall-clock time is `[[parallel-orchestration]]` — it builds
on this isolation but adds fan-out and a synthesis step. Here the focus
is keeping the main window clean: delegate the heavy read, take back the summary, and never let
the raw material settle into the thread.

## Procedure

1. **Delegate research, heavy reading, and verification to an isolated window.** Hand the
   read-heavy or disposable work — the repo sweep, the long-output check, the exploration — to a
   subagent that runs in its own context, not in the main thread. *Why:* the main window's value
   is the plan and the decisions; doing the heavy read there buries them under intermediate noise
   and degrades the reasoning that has to continue afterward. Isolation contains the noise where
   it can be thrown away.
2. **Bound the brief to exactly what the subagent needs.** Give it a specific, scoped task and
   the inputs it actually requires — not the whole codebase or the full design doc "just in
   case." *Why:* a subagent starved of the context it needs guesses and returns off-target work,
   but one flooded with everything just relocates the bloat; the discipline is a tight brief that
   makes the delegated read both cheap and accurate.
3. **Take back a short, signal-dense summary — not the raw material.** Require the subagent to
   return a condensed result: the findings and what they mean, sized to preserve signal while
   shedding bulk. *Why:* the point of delegating was to keep the heavy content out of the main
   window; accepting a giant dump back defeats it. A tight summary is what re-enters the thread,
   so the thread stays lean.
4. **Reference long material by file path, never by pasting it.** When the result is large — a
   report, a diff, a research file — keep it on disk and refer to it by path; pull only the
   slice you need into the prompt. *Why:* anything pasted into the working context is resident
   and re-read every turn, so a one-time paste becomes a recurring cost; a file path costs
   nothing until the moment you actually open the relevant part.
5. **Maintain a `progress.md` that survives compaction.** Track what's been dispatched and
   completed in a durable file, not only in the session. *Why:* when the main context compacts,
   in-session progress is lost and the controller re-dispatches work the subagents already
   finished — burning tokens and time; a progress file that outlives compaction is what lets the
   controller resume exactly instead of redoing.

The concrete subagent mechanism is an adaptable example — the rule is **heavy reading runs
isolated, only a summary returns, and long material is referenced, not pasted**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Just read all the files in the main session — it's simpler than delegating." | The raw material crowds out the plan and decisions and is re-read every turn; the reasoning that continues afterward degrades. | Delegate the heavy read to an isolated window and keep the main thread for the plan (step 1). |
| "Paste the subagent's full report back so nothing is lost." | A giant dump back into the main window defeats the whole point — the bulk is now resident and recurring. | Take back a short, signal-dense summary; keep the full report on disk and reference it by path (steps 3–4). |
| "Give the subagent the whole repo so it has everything it might need." | A flooded subagent just relocates the bloat and costs more; a starved one guesses. Both miss the target. | Bound the brief to exactly the scoped task and the inputs it needs (step 2). |
| "Track progress in the chat — I'll scroll back." | Compaction erases in-session progress; the controller re-dispatches finished work. | Maintain a `progress.md` that survives compaction (step 5). |
| "Delegate the architectural decision too — it's a lot of reading." | Work that genuinely needs the whole context can't be done blind in isolation; the subagent returns off-target results. | Keep whole-context judgment in the main thread; delegate only the bounded read-heavy parts (steps 1–2). |

## Pitfalls

- **Dumping into the main context** — doing the heavy read in the working window, so the plan and
  decisions drown and every turn pays to re-read the noise.
- **Pasting instead of referencing** — inlining a large report or diff, which makes a one-time
  cost recur on every turn; a file path stays free until opened.
- **Delegating what needs the whole context** — handing a subagent a judgment that depends on the
  full design or security model without it, so it guesses and the result is off-target.
- **Lost progress on compaction** — tracking dispatched/finished work only in the session, so a
  compaction triggers re-dispatch of completed tasks.
- **Synthesis without re-unification** — fanning work out and then stitching summaries that
  actually needed to reconcile against each other; isolation is right only when the pieces are
  genuinely independent.

## Verification (exit gate — do not advance until these pass)

- [ ] The read-heavy / disposable work ran in isolated subagent windows, not in the main session.
- [ ] Each subagent had a bounded brief with exactly the inputs it needed — neither flooded nor starved.
- [ ] Only short, signal-dense summaries re-entered the main context; raw material stayed out.
- [ ] Long material (reports, diffs, research) is referenced by file path, not pasted into the prompt.
- [ ] A `progress.md` (or equivalent durable file) records dispatched/completed work and survives compaction, so no finished task is re-dispatched.
