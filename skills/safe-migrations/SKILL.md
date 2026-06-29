---
name: safe-migrations
description: "Use when altering anything persisted — a database schema, a stored data format, an event payload, a serialized contract — even when it looks like a one-step change you could 'just run', because the version still in production, the rolled-back instance, and the half-finished backfill all have to survive the change. This is the zero-downtime expand-contract data move: it keeps old and new readable at once and never drops the old shape until telemetry proves it cold, with a restore tested before any destructive step. For releasing a code change gradually behind a flag that's safe-rollout, and for the shape of the interface itself that's api-and-interface-design; this skill is the data move underneath them."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor
  version: 0.1.0
---

## When to Use

I reach for this whenever I'm altering anything persisted — a database schema, a stored data format,
an event payload, a serialized contract — even when it looks like a one-liner I could "just run". The
reason I never just run it is that more than one version of the code is alive at once: the instance
still serving the old schema, the instance I might roll back to, the half-finished backfill, and the
derived caches and replicas downstream. All of them have to keep working *during* the change, and a
destructive step deletes data that re-running the migration can't bring back.

So I move through the **expand-contract pattern** (also called parallel change) as a sequence of
separately-deployed, individually-verified steps — never expand and contract in one shot. The
property I'm protecting is N/N-1 compatibility: new code must work with the old data, and old code
must work with the new, because in production both are running simultaneously.

The pattern and its provenance, the backfill discipline, online schema-change mechanics, the
deprecation/removal HTTP conventions, and the heuristic numbers (batch sizes, staleness windows) are
grounded in `references/expand-contract.md`. Two boundaries: releasing a *code* change gradually
behind a flag is `[[safe-rollout]]`, and designing the *shape* of an interface is
`[[api-and-interface-design]]`; this skill is the zero-downtime data move that sits underneath both.

## Procedure

1. **Expand: add the new shape while keeping the old, with the code supporting both.** Deploy the
   additive change first — new column, table, field, or endpoint — writing to both and reading either.
   *Why:* an additive step is reversible and lets the still-running N-1 version keep working, which a
   single cut-over can't; it's the move that makes the whole change safe to roll back.
2. **Carry existing data forward idempotently and resumably, in paced batches.** Migrate historical
   rows in bounded batches that are safe to re-run and track their own progress, pausing on replica
   lag. *Why:* a mid-run failure or a retried batch must not corrupt or double-apply, and a
   full-speed backfill saturates the database and causes the very incident the careful migration was
   meant to avoid. (Batch size and pacing are tuned per system, not fixed numbers.)
3. **Move readers and writers across — and own moving the consumers.** Switch reads to the new path,
   then stop writing the old; the team making the change drives its own downstream consumers off the
   old contract rather than waiting for them to notice. *Why:* if each downstream team is left to
   discover the change itself, someone silently stays on the old path and blocks the cleanup
   indefinitely. (This is ordinary ownership, not a special rule.)
4. **Contract: remove the old shape only once telemetry proves nothing reads or writes it.** Confirm
   from metrics/logs that the old path is cold, mark deprecation with a real removal trigger, then
   delete. *Why:* dropping a column still referenced by a not-yet-redeployed or rolled-back instance
   breaks production, and "deprecated with no trigger" lives forever as dual maintenance.
5. **Test the backup and restore before any destructive step.** Before a drop, take a restore point
   and verify the restore actually works in a production-like environment. *Why:* a destructive
   operation permanently deletes data and re-running the migration cannot recover it — an untested
   backup is a hope, not a restore.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Rename the column in one migration." | A single cut-over breaks the N-1 version still running and any instance you roll back to. | Expand then contract as separate, verified deploys; keep both shapes live in between (steps 1, 4). |
| "Backfill the whole table in one query." | A mid-run failure restarts from zero, and full-speed writes saturate the DB and cause an incident. | Idempotent, resumable, paced batches that check replica lag (step 2). |
| "Drop the old column now — the new code's deployed." | A rolled-back or not-yet-redeployed instance still reads it; derived caches/replicas may still hold it. | Contract only after telemetry proves the old path is cold (step 4). |
| "Mark it deprecated; we'll remove it eventually." | Deprecation with no removal trigger becomes permanent dual maintenance and the contract phase never happens. | Attach a concrete removal trigger to the deprecation (step 4). |
| "I took a backup, so the drop is safe." | An untested backup isn't a restore; DROP permanently deletes data the migration can't recover. | Rehearse and verify the restore in a production-like environment first (step 5). |
| "The downstream teams will migrate themselves." | They won't notice in time; someone stays on the old contract and blocks contraction. | The change's owner drives the consumers across (step 3). |

## Pitfalls

- **Expand and contract in one deployment** — adding the new and dropping the old together defeats the
  pattern; each phase must ship and be verified separately, and contract waits until telemetry proves
  the old path is unused.
- **Breaking N/N-1 compatibility** — dropping or changing a shape the previous version (or a rollback
  target) still depends on; new code must work with old data and old code with new.
- **Backup theatre** — "I took a backup" without a rehearsed restore; the real safeguard is a verified
  restore, because the destructive step is irreversible.
- **Non-idempotent or non-resumable backfill** — a retry corrupts or double-applies, and without
  progress tracking a multi-hour job restarts from zero; full-speed backfill causes replica lag and
  lock contention.
- **Forgetting derived state** — caches, search indexes, read replicas, warehouse copies, and event
  consumers left inconsistent because only the primary store was migrated.
- **Deleting "unused" code on a tool's word alone** — static analysis misses dynamic, reflective,
  serialized, and public-API usage; corroborate with call-path, ownership, and history before removal.
  Don't quote unsourced "X% of code is dead" figures, and treat any "no commits in N months" window as
  a heuristic to prioritize where to look, never as proof.

## Verification (exit gate — do not advance until these pass)

- [ ] The app runs correctly on **both** the old and new shapes throughout the migration (N/N-1
      compatibility holds).
- [ ] Expand, backfill, migrate, and contract ship as separate, individually-verified steps — never a
      single cut-over.
- [ ] The backfill is idempotent, resumable, and paced; a retried or interrupted run is safe.
- [ ] A rollback path exists at every step, and a backup/restore has been tested before any
      destructive step.
- [ ] The old shape is removed only after telemetry proves nothing reads or writes it, and any
      deprecation carries a concrete removal trigger.
