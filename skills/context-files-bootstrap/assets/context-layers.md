# The five context layers — copy-in reference for `context-files-bootstrap`

A reusable layout for a repository's agent-facing context. The body of the skill keeps the
principle; this file holds the per-layer file lists, starter templates, and the refresh cadence
so a toolchain change is an edit here, not a rewrite of the skill. Adapt the filenames to
whatever the project already uses — the load-bearing part is the *five purposes* and the
**always-loaded vs on-demand** split.

## Layer 1 — Agent rules (ALWAYS loaded)

Resident in every turn, so it is the one layer whose size is a cost. Keep it to identity, hard
constraints, and the gate — nothing a single task would only sometimes need.

- `AGENTS.md` / `CLAUDE.md` — project identity, the hard constraints, and a pointer to the
  on-demand layers.
- `constitution.md` — the short list of immutable principles (the non-negotiables that must not
  be traded away for speed).
- **The Definition of Done + the quality-gate list** — embedded here, not only in docs, and
  paired with the deterministic lock that enforces it.

## Layer 2 — Product (why & what)

- `VISION.md` — the why.
- `PRD.md` — the what, with acceptance criteria.
- `ROADMAP.md` — sequence and priorities.

## Layer 3 — Architecture (how)

- `ARCHITECTURE.md` — the system shape and its boundaries.
- `docs/adr/` — architecture decision records (one per consequential decision).
- `data-model.md`, `contracts/` — the data shapes and the interface contracts.

## Layer 4 — Execution (do)

- `spec.md → plan.md → tasks.md` — the work, decomposed and traceable.
- `research.md` — findings that informed the plan.
- `quickstart.md` — how to run and verify locally.

## Layer 5 — Quality & conventions

- `CONVENTIONS.md` / `STYLE.md` — the rules the linter locks (authored via `writing-rules`).
- `TESTING.md` — the test strategy and the pyramid mix.
- `SECURITY.md` / `THREAT-MODEL.md` — the security posture and the threats in scope.
- `GLOSSARY.md` — shared vocabulary, so the agent and the team mean the same thing.

## Starter `AGENTS.md` template (layer 1)

```markdown
# <Project> — agent rules (always loaded)

## Identity
<one paragraph: what this project is, who it serves, the one thing not to break>

## Constitution (immutable)
- <hard constraint 1 — e.g. "no secret ever committed to the repo">
- <hard constraint 2 — e.g. "a change that touches auth or money requires the security review">

## Definition of Done (the exit gate — locked by CI/hook)
- [ ] <gate 1>   - [ ] <gate 2>   - [ ] <gate 3>
(see the full checklist in definition-of-done; the lock is in deterministic-gates)

## On-demand context (load when the task needs it)
- Product: VISION.md · PRD.md · ROADMAP.md
- Architecture: ARCHITECTURE.md · docs/adr/ · contracts/
- Execution: spec.md · plan.md · tasks.md
- Quality: CONVENTIONS.md · TESTING.md · SECURITY.md
```

## Architecture decision record template (layer 3)

```markdown
# ADR-NNN: <title>
Status: Proposed | Accepted | SUPERSEDED by ADR-MMM
Context: <the forces and constraints>
Decision: <what was chosen>
Rejected alternatives: <what else was considered, and why it lost>  ← the most valuable field
Consequences: <what this makes easier, and what it makes harder>
```

When a decision changes, set the old record's status to `SUPERSEDED by ADR-MMM` and link
forward — never delete it. The rejected alternatives are the learning that stops the team from
relitigating settled ground.

## Refresh cadence

| Layer | Refresh when |
|---|---|
| 1 — Agent rules | a hard constraint, the constitution, or a gate changes |
| 2 — Product | the roadmap or the goals shift |
| 3 — Architecture | a consequential design decision is made (write the ADR then) |
| 4 — Execution | every slice (this layer is the most short-lived) |
| 5 — Quality | the toolchain, the conventions, or the threat model moves |

## Top failures to avoid

- **Bloated layer 1** — every micro-decision crammed into the always-loaded file; the agent
  skims past the hard rules. Micro-decisions belong in ADRs or the spec.
- **Disconnected layers** — the spec doesn't trace to a requirement, the architecture doesn't
  trace to a goal; the agent guesses the connective tissue.
- **Deleted ADRs** — the rejected-alternatives history is erased and settled questions get
  re-asked.

## Sources

- Progressive disclosure (show only what's needed now; defer the rest) — the principle behind
  always-loaded vs on-demand context — https://www.uxpin.com/studio/blog/what-is-progressive-disclosure/ ,
  https://www.interaction-design.org/literature/topics/progressive-disclosure — retrieved 2026-06-24 — confidence high
- Architecture Decision Records — the canonical ADR form (Status / Context / Decision /
  Consequences) and the "record the rejected alternatives" practice —
  https://adr.github.io/ , https://github.com/joelparkerhenderson/architecture-decision-record — retrieved 2026-06-24 — confidence high
- Agent Skills standard — progressive disclosure as the mechanism that keeps a dormant skill at
  ~0 context (description always loaded, body on demand) — https://agentskills.io — retrieved 2026-06-24 — confidence high

### Notes
- The five-layer taxonomy and the "DoD lives in the always-loaded rules" rule are this
  methodology's own design; the citations above are provenance for the *named concepts* it
  leans on (progressive disclosure, ADRs), not third-party authority for the methodology itself.
