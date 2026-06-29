---
name: ac-traceability-pipeline
description: "Use when a team (not a solo developer) needs finished tasks to trace back to the goals they serve and 'tasks done' keeps getting mistaken for 'goals achieved' — even when no one asks for traceability. It makes the backlog the system of record (a feature groups its acceptance criteria; a merged change records which criterion it satisfied) so every test, review, and commit ties back to a criterion and is accepted on evidence, not a status flag. For the universal exit checklist that complements per-item criteria, use definition-of-done."
allowed-tools: Read Bash
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this on team work where the danger isn't doing the tasks — it's losing the thread between the
tasks and *why* they exist. A closed issue and a merged change are output; they say nothing on their own
about whether the thing that was actually required got delivered. The signal that I need this is a tracker
full of green that no one can map back to the goals: velocity is up, but "are we done with the feature?" gets
a shrug. I keep the trace explicit so that finished work is provably the work that was needed, not just
work that was finished.

The mechanism is backward traceability made cheap: the backlog is the system of record, and each artifact
establishes its reason for existing by pointing at a criterion. One workable convention is *a feature groups
its acceptance criteria, and a merged change records which criterion it closed* — concrete trackers make
this nearly free with grouping (milestones/epics) and auto-closing keywords that link a merged change to the
item it satisfied. That's *one* convention, not the only correct mapping; the load-bearing idea is that
every test, review, and commit can be followed back to a criterion, and nothing is accepted on a status flag
alone. This is team-scoped on purpose — for a solo developer the ceremony can cost more than the trace is
worth.

I work this as an operator: the evidence the Check step attaches is the *output* of actually running the
verify/test command, and keeping local state in sync means reading and updating the tracker — both happen
through the shell, which is why this holds `Read Bash` (the operator baseline) rather than a writer's tools.

Two quality layers compose here and shouldn't be conflated. Acceptance criteria are per-item, functional
conditions for a single requirement — testable and observable, ideally in a given/when/then shape so they
bridge straight to a test. The Definition of Done is universal — it covers the increment as a whole
(quality, tests, docs, security, non-functional) regardless of which item is in play; that's
`[[definition-of-done]]`. An item can meet all its acceptance criteria and still violate the Definition of
Done (no tests, no docs), so both gates have to pass — neither subsumes the other.

## Procedure

1. **Make the backlog the system of record and pick the trace convention.** Choose and write down how
   features, criteria, and merged changes map — e.g. a feature groups its acceptance criteria, and a merged
   change names the criterion it closes via the tracker's linking/auto-close mechanism. *Why:* a trace link
   that lives in someone's head or a chat thread degrades as the team grows or rotates; recording the
   convention in the backlog makes the link durable and shared. The concrete tracker is an adaptable example.
2. **Write each acceptance criterion so it is testable and observable.** State each criterion as a concrete,
   checkable condition (a given/when/then is the cleanest), not "works well" or "is fast." *Why:* a vague
   criterion has nothing for a test to verify against, which breaks the criterion-to-test trace at the
   source; an observable criterion is what lets a test *be* the evidence the criterion was met.
3. **Keep per-item criteria out of the universal checklist, and vice versa.** Put functional, item-specific
   conditions in the acceptance criteria; put quality/non-functional concerns that apply to all work in the
   Definition of Done. *Why:* stuffing universal requirements into per-item criteria makes them unbounded so
   stories never end, and leaving quality concerns out of the universal checklist lets work that meets its
   criteria still ship without tests or docs. They are two distinct gates.
4. **Run the work in four phases, with an evidence-bearing check before ship.** Move each item through
   Think (scan, research, propose), Build (implement, test), Check (review and verify against the
   criteria *with evidence*), and Ship (final verify, commit, open the change). *Why:* the dedicated Check
   is where "tasks done" is separated from "goals achieved" — it's the step that demands the verifying
   artifact rather than a self-report; skip it and output silently gets recorded as outcome. The verb labels
   are a mnemonic; the load-bearing part is the evidence gate between Build and Ship.
5. **Attach the verifying evidence to the item — don't close on a status flag.** Before an item is marked
   done, attach the proof it satisfied its criteria: the test run, the review approval, the trace artifact.
   *Why:* a "done" mark in a tracker is a claim; the attached artifact is what turns it into a checkable
   backward trace, so green in the backlog actually means the criterion was demonstrated.
6. **Reconcile local state with the shared backlog at the start and end of each session.** Sync what's in
   progress, done, and blocked against the backlog when work begins and ends. *Why:* without the ritual,
   local state drifts from the shared record across people and sessions — two people work the same criterion,
   or one is silently dropped — and the backlog stops being the source of truth the whole trace rests on.

The concrete tracker and linking syntax are adaptable examples; the rule is **the backlog is the system of
record, every artifact traces back to a testable criterion, and acceptance is on evidence — with the
per-item criteria and the universal Definition of Done both gating**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Issues closed and PRs merged — the feature's done." | Closed/merged counts measure output; they don't show the required criteria were actually met. Output gets recorded as outcome. | Require an evidence-bearing Check that verifies each item against its criteria before Ship (steps 4–5). |
| "The acceptance criterion is 'it works well'." | A vague criterion gives a test nothing to verify, breaking the criterion-to-test trace at the source. | Write each criterion testable and observable (a given/when/then), so a test can be the evidence (step 2). |
| "Put all the quality rules in the story's acceptance criteria." | Per-item criteria become unbounded (stories never end), and universal concerns get re-litigated per story. | Keep functional per-item conditions in the criteria; universal quality in `[[definition-of-done]]` (step 3). |
| "It meets its acceptance criteria, so it's shippable." | The universal Definition of Done can still fail (no tests/docs/security); criteria don't subsume it. | Pass both gates — per-item criteria and the universal checklist — before shipping (step 3, When to Use). |
| "Mark it done in the tracker; the proof's around somewhere." | A status flag is a claim, not a trace; the link rots and 'done' stops meaning demonstrated. | Attach the verifying artifact (test run, review, trace) to the item before closing (step 5). |
| "We'll sync the backlog whenever." | Local state drifts from the shared record; duplicated or dropped criteria, and the backlog stops being the source of truth. | Reconcile local state with the backlog at start and end of each session (step 6). |

## Pitfalls

- **Output mistaken for outcome** — treating closed issues / merged changes (and velocity) as proof the
  goals were met; the trap the evidence-bearing Check exists to close.
- **Untestable criteria** — vague conditions with nothing to verify against, severing the
  criterion-to-test trace.
- **Conflating the two gates** — presenting per-item acceptance criteria and the universal Definition of
  Done as the same thing (they are different scopes), or stuffing one into the other.
- **Trace rot** — items closed without the linking keyword, changes that don't reference their item, work on
  branches that never link back; the backlog quietly stops being the source of truth.
- **Auto-close surprises** — linking keywords often only fire on a merge to the default branch; teams using
  release branches silently lose the link.
- **Backlog drift** — no start/end-of-session reconciliation, so local and shared state diverge across the
  team.
- **Ceremony for a solo dev** — building heavyweight traceability where the tracker's native links (or no
  process at all) would suffice; this is a team pattern.

## Verification (exit gate — do not advance until these pass)

- [ ] The backlog is the system of record, with a written convention mapping features, acceptance criteria, and merged changes.
- [ ] Each acceptance criterion is testable and observable; every test, review, and commit traces back to one.
- [ ] Per-item criteria and the universal Definition of Done are kept distinct, and both gate before shipping.
- [ ] Each closed item carries the verifying evidence (test run / review approval / trace), not just a status flag — the Check produced proof.
- [ ] Local state was reconciled with the shared backlog at the start and end of the session, with no duplicated or dropped criteria.

See also: `[[definition-of-done]]` — the universal, increment-level exit checklist that complements the
per-item acceptance criteria this pipeline traces.
