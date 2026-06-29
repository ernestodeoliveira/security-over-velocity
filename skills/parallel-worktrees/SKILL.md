---
name: parallel-worktrees
description: "Use when more than one agent (or more than one stream of work) will write to the same repository at the same time, before any of them starts editing — the prerequisite for real parallelism, not a nicety. It gives each agent its own working directory and branch (separate filesystems over one shared history) so their edits never collide in a shared staging area, and the streams integrate later through ordinary merges. For deciding what independent work to fan out in the first place, use parallel-orchestration."
allowed-tools: Read Bash
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this the instant a plan has two or more agents writing to one repository concurrently. Without
isolation there is no real parallelism — there's just contention. The moment two agents share one working
directory, one agent's stage/commit/branch-switch mutates the index and `HEAD` out from under the other,
so neither has a stable view of its own changes, and concurrent writes collide on the single
repository-level lock. So I treat per-agent isolation as the *precondition* for fanning work out, set up
before anyone edits a line — not a cleanup I bolt on after a collision.

The mechanism I reach for is a worktree per agent. In git, a linked worktree is a separate working
directory with its own `HEAD`, index, and per-worktree refs, while all the worktrees share one object
store and one `refs/heads` namespace — literally many filesystems over one history (`git worktree`, the
adaptable example here). That shared history is the point: because there's one repository, integration is
just merging branches back into one mainline; there is no separate "sync the repos" step. The concrete git
commands are an example — the transferable rule is **isolate the working state, share the one history**,
which holds for any VCS or sandboxing tool with the same shape.

This is the filesystem half of running agents in parallel; deciding *what* independent work to hand out is
`[[parallel-orchestration]]`. The two compose: orchestration says which units are independent, worktrees
make those units safe to run at once. Disjoint file ownership is what keeps that promise — agents editing
the same files just defer their merge conflicts to integration time, sometimes as one large conflict
instead of many small ones.

## Procedure

1. **Map file ownership up front so the agents edit disjoint files.** Before creating anything, decide
   which files/areas each agent owns, with no overlap. *Why:* isolated branches merge cleanly only when
   the edits are disjoint; skipping the ownership map is the leading cause of painful integration, because
   overlapping edits just move the conflict to merge time (and can pile up into one big simultaneous
   conflict). Independence of *files* is what makes the later merge near-trivial.
2. **Create one worktree on its own branch per agent.** Give each agent a fresh working directory checked
   out to a distinct branch named for that worktree. *Why:* a private working directory means a private
   `HEAD` and index, so one agent staging or switching branches can't disturb another; and a distinct
   branch per agent sidesteps the safeguard that by default refuses to check the same branch out in two
   worktrees — you simply never ask git to do the forbidden thing. (That refusal is a default guardrail,
   overridable with force flags; forcing two worktrees onto one branch lets them clobber each other's
   commits, so don't.)
3. **Let each agent work entirely inside its own worktree.** Each agent reads, edits, stages, and commits
   only within its directory and branch. *Why:* the isolation is only real if it's respected — an agent
   reaching into a sibling's directory, or running a shared install into a symlinked dependency folder,
   re-introduces exactly the shared-state races the worktrees were meant to remove.
4. **Serialize any operation that writes shared repository metadata.** Stagger commits/fetches/merges that
   touch the shared object store, packed refs, or config; don't fire them at the exact same moment across
   worktrees. *Why:* working trees are isolated but the *history* is shared, so two concurrent git writes
   can still contend on the single repository lock (`index.lock` / packed-refs); serializing the few
   shared-metadata writes avoids "unable to create lock" / "cannot lock ref" failures and the
   lost-or-rolled-back writes they cause. (The lock is what makes the failure loud rather than silent —
   a contending writer is refused, not allowed to corrupt the shared state.)
5. **Integrate by merging into one mainline, one branch at a time.** Bring the branches back into a single
   mainline serially, so each merge sees the previous ones already integrated. *Why:* a serialized merge
   surfaces conflicts incrementally — small and attributable — instead of all at once; and because every
   worktree already shares the one history, this is the whole of "integration," with no repo-syncing step.
6. **Tear down finished worktrees explicitly.** Remove each linked worktree through the tool's own teardown
   (e.g. `git worktree remove`), not by deleting the directory by hand. *Why:* a worktree is not an
   independent clone — it has administrative entries in the shared repository; deleting the folder leaves
   dangling administrative entries that linger until `git worktree prune` (or gc) clears them, so the
   intended removal keeps the shared state clean without waiting on a prune.

The git commands are an adaptable example. The rule that transfers is **one isolated working state per
agent, one shared history, disjoint file ownership, and a serialized merge back**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Just point both agents at the same checkout — it's one repo." | Concurrent git writes collide on the repository lock, and one agent's commit/branch-switch leaves the other with a dirty or unexpected index/`HEAD`; neither has a stable view of its work. | Give each agent its own worktree so it has a private working directory, `HEAD`, and index (step 2). |
| "Skip the file-ownership map — we'll sort out conflicts at merge." | Overlapping edits don't disappear; they defer to merge time, sometimes as one large simultaneous conflict — the #1 cause of painful integration. | Map disjoint file ownership before creating worktrees so the merge is near-trivial (step 1). |
| "Put both worktrees on the same branch so they share progress." | By default git refuses; forced past it, both worktrees move the one ref and clobber each other's commits. | One branch per worktree, named for the agent — never force two worktrees onto one branch (step 2). |
| "Fire all the commits and merges at once — it's faster." | Worktrees share the object store and refs, so simultaneous metadata writes contend on the single lock and one is refused ("cannot lock ref"), losing that write. | Serialize the operations that write shared metadata; merge one branch at a time (steps 4–5). |
| "Just delete the worktree folders when done." | A worktree isn't a clone; manual deletion leaves dangling administrative entries that linger until a prune/gc clears them. | Tear down with the tool's own remove/prune command (step 6). |

## Pitfalls

- **Shared working directory** — multiple agents in one checkout collide on the repository lock and
  scramble each other's index/`HEAD`; one worktree per agent removes the whole class of races.
- **Overlapping file ownership** — the merge is clean only if edits are disjoint; overlap defers conflicts
  to integration, occasionally worse than doing it serially would have been.
- **Forcing one branch into two worktrees** — overriding the default safeguard lets both move the same ref
  and lose commits; keep one branch per worktree.
- **Shared dependency directories** — a symlinked or shared install folder across worktrees gets corrupted
  by concurrent writes; keep per-worktree dependencies or serialize installs.
- **Treating worktrees as independent clones** — they share one history, so a force-push or branch delete
  from one affects the single ref namespace every worktree sees.
- **Skipping cleanup** — stale linked worktree entries linger until a prune/gc clears them; use the
  intended remove/prune rather than manual folder deletion so the shared state stays clean.

## Verification (exit gate — do not advance until these pass)

- [ ] Each agent had its own worktree (private working directory, `HEAD`, and index) and its own branch.
- [ ] A file-ownership map was made first, and the agents edited disjoint files.
- [ ] No agent shared a branch, a working directory, or a shared dependency folder with another.
- [ ] Shared-metadata operations were serialized; no lock-contention failures (e.g. `index.lock` / cannot-lock-ref) or lost writes occurred.
- [ ] Integration was an explicit, serialized merge into one mainline, and finished worktrees were torn down with the tool's own removal.

See also: `[[parallel-orchestration]]` — the decomposition-and-synthesis loop whose concurrent writers
this isolation makes safe.
