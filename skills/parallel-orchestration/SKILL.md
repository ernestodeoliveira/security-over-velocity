---
name: parallel-orchestration
description: "Use when a task is large and divisible into parts that don't share state — mapping a big repository, sweeping many files, generating or reviewing several competing hypotheses, gathering from many sources — and doing it serially wastes wall-clock time. It spreads independent, state-free parts across many agents and reconciles them into one result, so latency tends toward the slowest part rather than the sum; reach for it even when no one says 'parallelize'. For giving each agent an isolated place to write, use parallel-worktrees; for keeping one delegated read out of the main window, use subagent-context-hygiene."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this when the work in front of me is genuinely *embarrassingly parallel* — it splits into
parts that need little or no communication between them — and running it in series would burn wall-clock
time for nothing. The signals are concrete: I'm about to map a huge repository, sweep many files for the
same thing, gather from many independent sources, or generate and compare several competing hypotheses.
When the parts are independent, fanning them out is how I make latency tend toward the *slowest single
part* instead of the *sum of all parts*.

This is the scale-out of delegation, not delegation itself. Splitting one task off to a cheaper executor
is `[[orchestrator-executor]]`; keeping a single heavy read out of the main window is
`[[subagent-context-hygiene]]`. This skill is what I run when there are *many* such independent units at
once. It is also the opposite of routing: routing classifies one input and hands it to one specialist in
sequence (a single active agent at a time), whereas this fans many units out concurrently. If the parts
turn out to depend on each other or share mutable state, this is the wrong tool — they aren't independent,
and parallelizing them produces collisions, not speed.

The decisive judgment is *independence first, then topology*: most fan-outs want isolated workers
(map/reduce, no cross-talk, cheapest), and only a minority — competing hypotheses worth arguing out —
justify a debating team, which costs more and doesn't reliably help. Parallelism buys latency, not
cheapness: total token cost still tends toward the sum of the parts plus the orchestration overhead, so I
gate the whole pattern on the task being worth it.

## Procedure

1. **Confirm the parts are truly independent before fanning anything out.** Check that the units share no
   mutable state and don't depend on each other's intermediate results — disjoint inputs, disjoint
   outputs. *Why:* independence is the precondition for correctness, not just speed; parts that secretly
   share state collide, duplicate work, or contradict each other, and the bug surfaces only after you've
   paid for the fan-out. If they aren't independent, run them in series or restructure.
2. **Decompose into roughly balanced, self-contained briefs.** Cut the task into units sized so no one
   brief dominates, and give each a complete brief: its objective, the output format, the inputs/sources
   it may use, and clear boundaries. *Why:* wall-clock is governed by the slowest brief, so imbalance
   wastes the parallel speedup; and an underspecified brief makes a worker overlap, leave gaps, or keep
   going after it has enough — each unit must stand alone because the workers don't talk mid-task.
3. **Issue all the worker calls together, in one turn.** Launch the agents concurrently, not one per
   turn. *Why:* calls emitted one-at-a-time across turns execute serially and silently collapse the design
   back into a sequential pipeline — the latency win exists only if the work actually overlaps in time.
4. **Synthesize once, over the raw returns.** Reconcile all the returns in a single pass into one
   artifact (a `RESEARCH.md`, a merged report, a decision), choosing an aggregation that fits the task —
   a vote for classification, a weighted merge for scored items, a model-written summary for a narrative.
   *Why:* N loose outputs are not a result; and re-summarizing each return *before* combining adds a lossy
   compression hop, so one synthesis over the raw material preserves the most signal. A coordinator that
   only forwards work without synthesizing is pure overhead.
5. **Choose the topology deliberately — isolated workers by default.** Default to isolated workers
   (map/reduce, no cross-talk, lowest cost); reserve a debating team (workers that critique each other
   over rounds) for the case where cross-critique demonstrably improves the answer. *Why:* debate is
   costlier and extra rounds don't reliably help — sometimes they confuse — so it has to earn its cost
   with a problem where disagreement is the point.
6. **Keep the structure flat — one level of fan-out.** Don't let workers spawn their own workers. *Why:*
   each extra level of nesting multiplies agents and synthesis hops, compounds cost, and removes the
   orchestrator's oversight and ability to attribute a result; a flat fan-out is the cheapest structure
   that still parallelizes. (This is distinct from the emerging "deep agents" idea of one orchestrator
   with clean context — that's a desirable architecture, not the nested trees this warns against.)

When several agents will write to the same repository at once, give each its own isolated filesystem
first — that is `[[parallel-worktrees]]`, the prerequisite that makes the writes safe to run in parallel.
The concrete agent-spawning mechanism is an adaptable example; the rule is **decompose into independent
briefs, run them at once, synthesize once, stay flat**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Just parallelize it — fanning out is always faster." | Parts that share state or depend on each other collide, duplicate, or contradict; parallelism on non-independent work produces wrong results, not speed. | Confirm genuine independence (disjoint inputs/outputs, no shared mutable state) before fanning out (step 1). |
| "Spin up an agent per item — more workers, more speed." | Over-decomposition multiplies cost (a fan-out runs on the order of many times a single chat's tokens) with no quality gain; the field failure mode is dozens of subagents for a simple query. | Right-size the fan-out to the task and gate it on the work being worth the cost (steps 2, and When to Use). |
| "Launch the workers as I think of them." | Calls issued one per turn run serially and silently defeat the parallelism — the design degrades to a slow pipeline. | Issue all worker calls together in a single turn so the work actually overlaps (step 3). |
| "Have the coordinator summarize each worker, then combine the summaries." | Each pre-summary is a lossy compression hop; combining summaries loses signal a single pass over the raw returns would keep. | Synthesize once over the raw returns with an aggregation that fits the task (step 4). |
| "Let workers spawn their own workers for the big subparts." | Deep nesting multiplies agents and hops, compounds cost, and destroys oversight and attribution. | Keep the topology flat — one level of fan-out — unless there is a proven reason not to (step 6). |
| "Use a debating team — more perspectives can't hurt." | Debate costs more and extra rounds don't reliably help; sometimes they confuse rather than improve. | Default to isolated map/reduce workers; reserve debate for problems where cross-critique demonstrably helps (step 5). |

## Pitfalls

- **Parallelizing dependent work** — units that share mutable state or need each other's intermediate
  results aren't independent; running them concurrently collides and contradicts. Most coding tasks have
  fewer truly parallel subparts than research-style sweeps.
- **Over-decomposition** — spinning up far more workers than the task warrants, multiplying cost for no
  quality gain; right-size to complexity.
- **Serial issuance** — emitting worker calls one per turn, which collapses the fan-out into a sequential
  pipeline and erases the latency win.
- **Weak fan-in** — treating synthesis as an afterthought; reconciliation is the hard part, and a naive
  merge can drop output quality below a single-agent baseline.
- **Pass-through orchestrator** — a coordinator that only routes/forwards (or re-summarizes every return)
  adds a hop without adding value; an orchestrator earns its place by decomposing and synthesizing.
- **Resource contention** — many agents hitting one model endpoint or shared store at once can trigger
  rate limits and erase the speedup; account for concurrency limits before fanning out wide.

## Verification (exit gate — do not advance until these pass)

- [ ] The fanned-out parts were genuinely independent — disjoint inputs/outputs, no shared mutable state.
- [ ] Briefs were roughly balanced and self-contained (objective, output format, inputs, boundaries each).
- [ ] All worker calls were issued together so the work overlapped — wall-clock ≈ the slowest part, not the sum.
- [ ] A single synthesis pass produced one artifact from the raw returns, with an aggregation fit for the task.
- [ ] The topology stayed flat (one level), and a debating team was used only where cross-critique earned its extra cost.

See also: `[[parallel-worktrees]]` (the filesystem isolation that makes concurrent writes safe),
`[[subagent-context-hygiene]]` (the single-delegated-read discipline this scales out), and
`[[orchestrator-executor]]` (the role + model split this fan-out parallelizes).
