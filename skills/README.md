# Skill catalog

Every skill is a self-contained `<slug>/SKILL.md` (frontmatter + a five-section body)
following the open Agent Skills standard. Cross-references between skills are *see-also*
pointers, never runtime dependencies — each skill's Procedure stands on its own.

**License:** all skills are Apache-2.0 (SPDX `license: Apache-2.0` in each frontmatter; see
the repo `LICENSE` and `NOTICE`).

## Shipped

| Slug | Role | Phase | One line |
|---|---|---|---|
| `skill-authoring` | planner+executor | 0 — authoring harness | Creates, grounds, and packages SKILL.md files built for triggering and locked by a CI lint. |
| `agent-security` | reviewer | 1 — security core | Protects the agent itself: vet-before-running, least-privilege, controlled egress, against the OWASP agentic threats. |
| `security-review-gate` | reviewer | 1 — security core | The dedicated security pass over a diff against the OWASP Top 10 + a supply-chain audit; Critical and Important block. |
| `code-review-gate` | reviewer | 1 — security core | The general five-axis review in fresh, adversarial context with an anti-hack lens; Critical and Important block. |
| `discovery-and-definition-of-ready` | planner | 2 — discipline spine | Interviews for the real intent and gates entry on a Definition of Ready before any spec or code. |
| `spec-driven-development` | planner | 2 — discipline spine | Pins behavior in a written spec with acceptance criteria before code, so ambiguity isn't filled with guesses. |
| `solution-design` | planner | 2 — discipline spine | Weighs two or three approaches against explicit trade-offs and records the chosen design and its reasoning. |
| `test-driven-development` | executor | 2 — discipline spine | Drives implementation from a failing test first (red→green→refactor), respecting the test pyramid. |
| `standard-change-prompt` | planner | 2 — discipline spine | Packages every delegated change into a self-contained, verifiable brief with no gap left to guess. |
| `orchestrator-executor` | planner | 2 — discipline spine | Splits planning/review (capable model) from implementation (cheap model); the canonical home of the model split. |
| `definition-of-done` | reviewer | 2 — discipline spine | Runs the full Definition of Done as the exit gate before a PR; lives in the always-loaded rules. |
| `deterministic-gates` | operator | 2 — discipline spine | Turns advisory prose rules into a real lock via hooks + CI that block until an ordered pipeline passes. |
| `receiving-code-review` | executor+reviewer | 2 — discipline spine | Processes review feedback with rigor — implement the valid (Critical and Important), rebut the rest with evidence. |
| `context-files-bootstrap` | planner | 3 — context & efficiency | Assembles the five layers of context files and keeps the always-loaded rules lean, with the Definition of Done and gates living inside them. |
| `clean-session-cadence` | planner | 3 — context & efficiency | Works a task in thin vertical slices with the plan persisted as a durable artifact, so a bad output is cheap and the context window stays lean. |
| `subagent-context-hygiene` | planner | 3 — context & efficiency | Pushes read-heavy work into isolated subagent windows that return only condensed summaries; references long material by path, never pasted. |
| `writing-rules` | operator | 3 — context & efficiency | Turns vague guidance into concrete, positive rules, distilled once and locked by the linter rather than repeated in every prompt. |
| `cost-dials` | operator | 3 — context & efficiency | Controls spend with three dials — model split, context budget, token compression — without ever cheapening the verifier. |
| `workflow-evals` | reviewer | 3 — context & efficiency | Measures the agent's workflow with golden tasks, trace scoring, and an independent judge, with honest "not measured" labels. |
| `self-learning-memory` | operator | 3 — context & efficiency | Captures corrections as reusable lessons triaged to the right memory layer, read back next session, every write approval-gated. |
| `parallel-orchestration` | planner | 4 — speed layer | Fans independent, state-free work across many agents at once and synthesizes the returns in a single pass, so latency tends toward the slowest part not the sum. |
| `parallel-worktrees` | operator | 4 — speed layer | Gives each concurrent agent its own working directory and branch (many filesystems, one history), so their edits never collide and integrate via ordinary merges. |
| `e2e-as-final-gate` | reviewer | 4 — speed layer | Makes the deterministic end-to-end suite the contract for "done" — green observed this session as evidence, with no human in the verification loop. |
| `external-tools-and-mcp` | executor | 4 — speed layer | Reaches systems outside the code by descending three rungs in order (native protocol > API > browser), least-privilege, treating every return as untrusted. |
| `design-as-code` | executor | 4 — speed layer | Treats design as a contract (tokens, voice, layout grammar, banned defaults), gated deterministically at the PR, with accessibility held to the AA bar. |
| `ac-traceability-pipeline` | operator | 4 — speed layer | Makes the backlog the system of record so every test/review/commit traces back to an acceptance criterion and is accepted on evidence, not a status flag. |
| `scheduled-autonomous-agents` | operator | 4 — speed layer | Runs the agent fleet unattended on one dashboard, fired by schedule/issue/webhook, each run isolated and budget-capped with controlled egress. |
| `systematic-debugging` | executor | 5 — engineering-craft | Drives a defect to its root cause and pins it with a regression test that was red for the true reason and is now green, so the symptom can't return unseen. |
| `code-simplification` | reviewer+executor | 5 — engineering-craft | Removes accidental complexity while holding behavior constant — understand each part before removing it (Chesterton's Fence), suite green before and after. |
| `api-and-interface-design` | planner+executor | 5 — engineering-craft | Designs contracts for their future callers — minimal surface, additive and versioned change, tested — because under Hyrum's Law every observable behavior becomes a dependency. |
| `doubt-driven-development` | executor+reviewer | 5 — engineering-craft | Treats confidence as a hypothesis: verifies load-bearing assumptions against evidence before building, and marks the unverifiable uncertain rather than trusting it. |
| `performance-optimization` | executor+reviewer | 5 — engineering-craft | Optimizes from measurement, not intuition — profile the real bottleneck, prove the number moved on the field metric, lock a CI budget so it can't regress. |
| `documentation-and-adrs` | planner+executor | 5 — engineering-craft | Captures the why behind an architectural decision as a short, versioned ADR with its rejected alternatives; supersedes rather than deletes when it changes. |
| `git-workflow-and-versioning` | executor | 5 — engineering-craft | Treats history as an engineering tool — atomic commits, Conventional Commits, trunk-based branches, semver releases, and bisect to locate a regression. |
| `production-observability` | executor+operator | 6 — operations (day-2) | Makes a service answer "is it healthy?" and "where did it break?" before it breaks — correlated structured logs, golden-signal metrics (RED/USE), propagated trace context, and alerts that page on a user-facing symptom and an SLO budget, not a raw cause. |
| `safe-rollout` | executor+operator | 6 — operations (day-2) | Decouples deploy from release behind a feature flag, canaries against the live baseline, and keeps flag-off/revert the first response — a bad change reverts in seconds with no redeploy — then retires the flag. |
| `safe-migrations` | executor | 6 — operations (day-2) | Changes a schema or persisted format with zero downtime via expand-contract — old and new readable at once, idempotent resumable backfill, and the old shape dropped only once telemetry proves it cold, with a tested restore first. |
| `resilience-and-error-handling` | executor | 6 — operations (day-2) | Codes the unhappy paths on purpose — timeouts everywhere, backoff+jitter retries on idempotent operations only, idempotency keys, circuit breaker and bulkhead to contain a failing dependency, and graceful degradation to a fallback. |
| `incident-response` | operator | 6 — operations (day-2) | Drives a live incident mitigate-first (rollback/flag off before the root cause), under a single commander with steady status comms, to a blameless postmortem whose owned actions feed back so it can't recur. |
| `dev-workflow` | planner | 7 — entry point | The entry-point master loop: routes each task to the single sub-skill that fits, loads only that one on demand, drives the work in thin vertical slices, and refuses any speed pattern without the guardrail that anchors it. |

## Phase plan (complete)

The full catalog is **40 skills, all shipped** across the security-first phases: Phase 0
(authoring harness), Phase 1 (security core), Phase 2 (discipline spine), Phase 3 (context &
efficiency levers), Phase 4 (speed layer), Phase 5 (engineering-craft), Phase 6 (operations /
day-2), and Phase 7 (the `dev-workflow` entry point — shipped last so its routing table resolves
to already-shipped slugs). No phases remain.

## Forward references (all resolved)

There are no open forward-references: every `[[cross-ref]]` in every skill body now resolves to a
shipped skill. As each phase shipped, the links earlier phases had opened against it were
reconciled. The last open one — `dev-workflow` (Phase 7), linked from `deterministic-gates` for
the session-start routing-skill injection — is now resolved: `dev-workflow` has shipped and its
routing table resolves to all 39 other slugs.

Phase-2 targets that earlier phases forward-referenced — `solution-design`,
`receiving-code-review`, and `deterministic-gates` — have shipped; those links resolve. The
Phase-3 targets `cost-dials` (referenced from `orchestrator-executor`) and `self-learning-memory`
(linked from `agent-security`) have shipped as well. The Phase-4 targets `parallel-orchestration`
(referenced from `orchestrator-executor` and `subagent-context-hygiene`), `external-tools-and-mcp`
and `scheduled-autonomous-agents` (linked from `agent-security`, the latter also from
`workflow-evals`) have shipped. The Phase-5 targets `systematic-debugging` (referenced from
`test-driven-development`) and `documentation-and-adrs` (linked from `solution-design` and
`api-and-interface-design`) have now shipped, and all those links are reconciled. The Phase-6 skills
(`production-observability`, `safe-rollout`, `safe-migrations`, `resilience-and-error-handling`,
`incident-response`) have now shipped too; their cross-references resolve among themselves and to
earlier-shipped slugs (for example `incident-response` → `self-learning-memory`, `safe-migrations` →
`api-and-interface-design`, `resilience-and-error-handling` → `systematic-debugging`), so Phase 6
introduces no new forward-references. Phase 7 then shipped `dev-workflow`, reconciling the final
forward-reference from `deterministic-gates`; its routing table links every other shipped slug, so
the catalog now closes with zero open forward-references.

## Validation status

All three deterministic gates pass over the full catalog (run them yourself — see the repo
[`README.md`](../README.md)):

- **`lint_frontmatter.py skills` — 40/40.** Frontmatter, least-privilege `allowed-tools`, the
  five-section body, and no step-walk descriptions.
- **`scan_forbidden_terms.py` — 0 deny-list matches** (out-of-domain vocabulary) and **1 known
  assurance advisory, benign and accepted.** It is a single *noun* in the verbatim canonical
  source (`reference/workflow-definition-complete.md:442`) — **not a shipped skill** — in this
  phrase from the `api-and-interface-design` excerpt:

  ```text
  document guarantees and deprecations
  ```

  The advisory is non-fatal by design: it flags authoring *prose* drifting toward assurance
  language, and this lone hit is a legitimate noun in source we keep unedited. No shipped skill
  carries it; every skill uses "evidence"/"proof". The honest count is **1 advisory, not 0**.
- **`check_self_containment.py skills` — 40/40, 0 open forward-references.**

## Future expansion (second-level candidates, out of the current 40)

Logged for later consideration, not yet scoped: `threat-modeling`, `data-privacy-and-secrets`,
`test-strategy`, `reproducible-environments`, `human-in-the-loop-gates`,
`api-contracts-and-versioning`.
