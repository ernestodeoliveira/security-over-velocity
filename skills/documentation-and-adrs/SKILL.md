---
name: documentation-and-adrs
description: "Use when an architectural decision gets made — choosing between alternatives with a real tradeoff, picking a datastore or a protocol, splitting out a service, or reversing an earlier call — even when nobody asked for it to be written up. It captures the choice together with the forces and the rejected options behind it as a short, dated entry kept in version control, so the why outlives the people who were in the room; the code already shows the what. When a decision is later overturned, the old entry isn't deleted — its status flips to superseded with a link forward, preserving the trail. For weighing the options in the first place, that's solution-design."
allowed-tools: Read Grep Glob Write Edit
license: Apache-2.0
metadata:
  role: planner+executor
  version: 0.1.0
---

## When to Use

I reach for this whenever a real architectural decision gets made — a datastore choice, a protocol,
a service boundary, a pattern we'll live with, or the reversal of one we made before. I don't wait
to be asked to "document it"; if there was a tradeoff and a road not taken, that's an ADR. What I'm
preserving is the *why*: the forces, the constraints, and the options we rejected and for what
reason. The code already records the *what*, and it stays current on its own — the reasoning is the
part that evaporates when the people who held it move on.

The shape I use is a short **Architecture Decision Record**: Status, Context, Decision, the
considered options with why each lost, and Consequences — one decision per record, a page or two at
most, kept in the repo and reviewed like any other change. The most valuable section is the
*considered options*, because it stops the team rediscovering a tempting wrong path a year later. A
copyable template is in `assets/adr-template.md`; the format's provenance (the ADR/MADR convention,
the status lifecycle) is in `references/adr-format.md`.

This is the recording step that follows `[[solution-design]]`: that skill weighs the alternatives;
this one pins the decision and its reasoning so it survives.

## Procedure

1. **Record the decision in a short ADR.** Capture Status, Context (the forces), Decision,
   Considered options (each with why it was rejected), and Consequences — one decision per record, a
   page or two. *Why:* a compact, structured record is one a teammate will actually read, and the
   considered-options section is what stops a settled question being re-opened from scratch.
2. **Document the why, not the what.** Write down the constraints and tradeoffs that drove the
   choice; leave the implementation detail to the code and the diff. *Why:* the "what" duplicates
   the source and goes stale, while the reasoning is exactly what can't be reconstructed later and
   is what prevents re-litigating the decision.
3. **Store the ADR alongside the code, in version control.** Keep it in the repo (for example a
   `docs/adr/` directory), reviewed and versioned like any other change. *Why:* a decision buried in
   a wiki nobody opens is ineffective; living next to the code it's discoverable, diffable, and tied
   to the change it justified.
4. **When a decision changes, supersede — don't delete.** Once accepted, an ADR is effectively
   immutable; to change course, write a new ADR and flip the old one's status to "superseded by …"
   with a link forward. *Why:* deleting the old decision erases the memory of why it was once right,
   and the superseded link is what preserves the full trail and explains what changed.
5. **Keep the README and changelog coherent with the decisions.** When an ADR lands, reconcile the
   surrounding docs so nothing contradicts it. *Why:* docs that disagree with the decision of record
   are worse than none — they send the next reader down a path the team already abandoned.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "The decision's obvious — no need to write it down." | Six months on, an unrecorded decision is indistinguishable from an accident, and the team re-litigates it. | Record it as a short ADR with its context and rejected options (step 1). |
| "Just document what we built." | The "what" duplicates the code and goes stale; the reasoning is the part that can't be recovered later. | Capture the why — forces, constraints, tradeoffs (step 2). |
| "We changed our mind — delete the old ADR." | Deleting erases why the old choice was once right and breaks the decision trail. | Mark the old one superseded and link the new one forward (step 4). |
| "Record the decision, skip the alternatives." | Without the rejected options and their reasons, future readers rediscover and re-debate them. | Always include considered options and why each lost (step 1). |
| "Put it in the team wiki." | A record nobody opens is ineffective and drifts from the code it describes. | Store the ADR in the repo, versioned with the code (step 3). |

## Pitfalls

- **Documenting the what** — restating the implementation; it's redundant with the code and rots.
  Capture the reasoning instead.
- **Deleting instead of superseding** — losing the history of why a now-replaced decision once made
  sense; flip the status and link forward.
- **An ADR with no rejected alternatives** — the considered-options section is the most valuable;
  without it the learning is gone and the wrong paths get re-walked.
- **The ten-page ADR** — nobody reads it; keep to one or two pages, one decision each, and split if
  it's really several decisions.
- **After-the-fact justification** — writing the ADR to rubber-stamp a decision already locked for
  politics; it reads as theatre and erodes trust in the records.
- **Drift from implementation** — when the code diverges from an accepted ADR, fix the code, write a
  superseding ADR, or mark the decision abandoned — don't leave them silently contradicting.

## Verification (exit gate — do not advance until these pass)

- [ ] The decision has an ADR with Status, Context, Decision, Considered options (with why each was
      rejected), and Consequences.
- [ ] The record explains the **why** (forces, tradeoffs), not just the what.
- [ ] The ADR lives in version control alongside the code.
- [ ] Superseded decisions are marked and linked forward, not deleted.
- [ ] The README/changelog don't contradict the decision of record.
