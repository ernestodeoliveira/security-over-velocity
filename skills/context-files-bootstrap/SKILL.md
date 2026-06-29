---
name: context-files-bootstrap
description: "Use when starting or organizing a repository's context, or whenever the agent keeps forgetting the project's conventions, architecture, or goals mid-session — even when no one asks to set up the context. It establishes the five layers of context files and keeps the always-loaded rules file lean, with the Definition of Done and the quality gates living inside it rather than only in documentation; for the wording of the individual rules those files hold, use writing-rules, and for the checklist the gates enforce, use definition-of-done."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this whenever I'm standing up a repository for agent work, reorganizing one whose
context has sprawled, or — the most common trigger — when I notice the agent keeps "forgetting"
how this project does things halfway through a session. That forgetting is almost never a model
problem; it's a context problem. The conventions, the architecture, and the goals are either
missing, scattered across docs the agent never loads, or buried in a rules file so bloated the
signal drowns.

The anchor is **progressive disclosure**: the always-loaded rules file is the only context the
agent carries every single turn, so it must hold identity and hard constraints and nothing else;
everything else loads on demand when the task reaches for it. That is the same split that lets a
shelf of skills cost almost nothing while dormant — the description is always loaded, the body
arrives on a match. I apply that discipline to the project's own files: a lean, always-present
rules file plus four layers that the agent pulls in only when the work needs them.

The one rule I never compromise on: the **Definition of Done and the quality gates live inside
the always-loaded rules file**, not only in a wiki or a README. A gate that lives in an
on-demand document is advisory — the agent can finish a session without ever loading it. A gate
in the always-loaded rules is present on every turn. This skill assembles the structure; the
*wording* of each rule is `[[writing-rules]]`, and the gate checklist itself is
`[[definition-of-done]]`. The full per-layer file list, templates, and refresh cadence live in
`assets/context-layers.md`, where the named principles this leans on — progressive disclosure and
the ADR form — are also cited with sources, so this body stays lean.

## Procedure

1. **Assemble the five layers of context.** Lay the project's context out as five distinct
   layers: (1) **agent rules**, always loaded — the project context file (`AGENTS.md` /
   `CLAUDE.md`) plus a short constitution of immutable principles; (2) **product** — why and what
   (vision, requirements, roadmap); (3) **architecture** — how (the architecture overview, the
   decision records, the data model and contracts); (4) **execution** — do (spec → plan → tasks,
   research notes, a quickstart); (5) **quality & conventions** — the conventions/style, testing,
   security/threat-model, and glossary. *Why:* separating the layers by purpose is what lets the
   agent pull in only the layer a task needs; one undifferentiated dump forces every turn to
   carry everything, which is exactly the bloat that makes the agent ignore it.
2. **Keep the always-loaded rules file short and specific.** Restrict layer 1 to identity, the
   immutable constitution, and the hard constraints — and push every micro-decision down into an
   architecture decision record or the spec. *Why:* the rules file is the one thing paid for on
   every turn, so its cost is leverage; a file padded with detail no single task needs both burns
   context and trains the agent to skim past it, which quietly demotes the hard rules to noise.
3. **Place the Definition of Done and the quality gates inside the rules file.** Put the DoD and
   the gate list in the always-loaded layer 1, not only in documentation, and pair it with the
   deterministic lock that enforces it. *Why:* a gate the agent must *remember to go read* is
   advisory and gets skipped under deadline; a gate that is always in context is checkable on
   every turn — and the real enforcement is the lock (`[[definition-of-done]]` is the checklist;
   the hook/CI that makes it unskippable is its own discipline).
4. **Link the layers into a chain, not a shelf.** Connect product → architecture → execution so
   each layer points to the next: the spec traces back to a requirement, the architecture traces
   back to the product goal, and the decision records capture the *why* with their rejected
   alternatives. *Why:* the value of the layers is that the agent can reason from "why" down to
   "do"; a set of files that don't reference each other leaves the agent guessing at the
   connective tissue, which is where wrong assumptions enter.
5. **Treat every layer as a living document and refresh on drift.** Revisit the layers when the
   product direction shifts, the architecture changes, or the toolchain moves — and supersede an
   old decision record rather than deleting it. *Why:* a stale architecture or roadmap layer is
   more dangerous than a stale rules file, because the agent builds confidently on a false
   premise; keeping the superseded reasoning visible is what stops the team from relitigating or
   silently reintroducing a discarded choice.

The concrete file names above are an adaptable example — the rule is the *five purposes* and the
always-loaded/on-demand split, not a specific filename. Swap in whatever the project already
uses.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Put everything the agent might need in one big rules file so it always has it." | The always-loaded file is paid on every turn; bloating it burns context and trains the agent to skim past the hard rules. | Keep layer 1 to identity + constitution + hard constraints; push detail down into the on-demand layers (steps 1–2). |
| "The Definition of Done is in the wiki — that's documented enough." | An on-demand document is advisory; the agent can finish a whole session without ever loading it, so the gate never fires. | Place the DoD and gate list inside the always-loaded rules file, locked by the deterministic gate (step 3). |
| "Just drop the PRD, the ADRs, and the conventions in the repo root." | A flat pile with no purpose-separation and no links forces every turn to carry everything and leaves the agent guessing at how the files relate. | Assemble the five purpose-separated layers and link them into a chain (steps 1, 4). |
| "We set the context once; it doesn't need revisiting." | A stale architecture or roadmap layer makes the agent build confidently on a false premise — worse than no context. | Treat every layer as living; refresh on drift and supersede old decisions rather than deleting them (step 5). |
| "Delete the old decision record now that it's replaced." | Deletion erases the rejected alternatives and the rationale; the next agent re-asks the settled question and may reintroduce the discarded design. | Mark it SUPERSEDED with a link to the replacement so the learning survives (step 5). |

## Pitfalls

- **The bloated rules file** — stuffing layer 1 with every micro-decision; the agent ignores or
  contradicts it because the cost and the cognitive load have made the real rules invisible.
- **The DoD that only lives in docs** — a gate in an on-demand file is probabilistic, not
  deterministic; it gets skipped exactly when the deadline makes it matter.
- **Layers as a shelf, not a stack** — files that don't reference each other break the chain
  from "why" to "how" to "do," and the agent fills the gap with assumptions.
- **The stale layer** — versioning only the rules file while product, architecture, and quality
  drift; the agent reasons correctly from premises that are no longer true.
- **Deleted decision history** — overwriting or removing old decision records loses the rejected
  alternatives, so settled questions get relitigated.

## Verification (exit gate — do not advance until these pass)

- [ ] All five layers exist and are purpose-separated: agent rules, product, architecture, execution, quality & conventions.
- [ ] The always-loaded rules file is lean — identity, constitution, and hard constraints only; micro-decisions live in decision records or the spec.
- [ ] The Definition of Done and the quality-gate list are inside the always-loaded rules file (not only in documentation) and are paired with the deterministic lock that enforces them.
- [ ] The layers link into a chain: the spec traces back to a requirement, the architecture to a product goal, and decisions record their rejected alternatives.
- [ ] A refresh cadence is set, and superseded decision records are marked SUPERSEDED with a link rather than deleted.
