# Routing table — task type → entry skill, and the per-slice phase sequence

This is the lookup `dev-workflow` routes against. Every entry resolves to a shipped sub-skill.
Load **only** the skill a slice actually needs, on demand — never the whole catalog at once.
The method (route by task → drive the slice → pair each accelerator with its guardrail → close
on evidence) lives in `SKILL.md`; this file is the lookup it consults.

## 1. Route by the task that actually arrived

Pick the single entry skill that matches what the work *is* right now. This is a router, not a
fixed sequence — a bug is not a new-feature spec, and forcing the wrong route applies the wrong
discipline.

| The task that arrived | Entry skill |
|---|---|
| A vague idea or unclear ask; intent not yet pinned | `[[discovery-and-definition-of-ready]]` |
| New feature or behavior change to specify | `[[spec-driven-development]]` |
| More than one viable approach, with a real trade-off | `[[solution-design]]` |
| Delegating implementation, or running a fleet of agents | `[[orchestrator-executor]]` |
| Packaging one delegated change into a self-contained brief | `[[standard-change-prompt]]` |
| Implementing a unit of behavior | `[[test-driven-development]]` |
| Something broke, errored, or behaves unexpectedly | `[[systematic-debugging]]` |
| Perceived slowness, a latency or bundle-size regression | `[[performance-optimization]]` |
| Creating or changing an API, contract, schema, or interface | `[[api-and-interface-design]]` |
| A decision resting on an unverified assumption | `[[doubt-driven-development]]` |
| Code that has grown confusing or tangled | `[[code-simplification]]` |
| An architectural decision worth recording | `[[documentation-and-adrs]]` |
| A commit, branch, release, or hunting a regression | `[[git-workflow-and-versioning]]` |
| UI / visual / design-system work | `[[design-as-code]]` |
| Going to production (a deploy/release) | `[[safe-rollout]]` |
| A schema or persisted-format migration | `[[safe-migrations]]` |
| Coding the unhappy paths around a failing dependency | `[[resilience-and-error-handling]]` |
| Production is actively broken or degrading | `[[incident-response]]` |
| Authoring or improving a skill itself | `[[skill-authoring]]` |
| Processing review or security-review feedback | `[[receiving-code-review]]` |

## 2. Drive the slice through its phase sequence

Once routed, drive each thin vertical slice through these phases, loading each phase's sub-skill
as you reach it. The order is a sensible default, not a rail — skip what the slice genuinely
doesn't need, and re-route if the task changes under you.

| Phase | Sub-skill(s) to load |
|---|---|
| **Intake** — pin intent, gate on Definition of Ready | `[[discovery-and-definition-of-ready]]` |
| **Context** — assemble the five layers, keep rules lean | `[[context-files-bootstrap]]` |
| **Cadence** — thin slices, plan persisted as an artifact | `[[clean-session-cadence]]` |
| **Build** — choose the approach, pin behavior, delegate, test, design contracts, verify assumptions, simplify | `[[solution-design]]` · `[[spec-driven-development]]` · `[[orchestrator-executor]]` · `[[standard-change-prompt]]` · `[[test-driven-development]]` · `[[api-and-interface-design]]` · `[[doubt-driven-development]]` · `[[code-simplification]]` (and `[[systematic-debugging]]` the moment something breaks) |
| **Review** — fresh adversarial passes; process the feedback | `[[code-review-gate]]` · `[[security-review-gate]]` · `[[receiving-code-review]]` |
| **Exit** — the Definition of Done, with the end-to-end suite as the contract | `[[definition-of-done]]` · `[[e2e-as-final-gate]]` |
| **Lock** — turn the rules into a deterministic gate | `[[deterministic-gates]]` · `[[writing-rules]]` |
| **Protect** — vet the agent's own trust boundary | `[[agent-security]]` |
| **Measure** — score the workflow; trace tasks back to goals | `[[workflow-evals]]` · `[[ac-traceability-pipeline]]` |

## 3. Production (day-2)

After a slice ships, the runtime layer. Reach for these when the work touches a live service.

| Concern | Sub-skill |
|---|---|
| Can it answer "is it healthy?" and "where did it break?" | `[[production-observability]]` |
| Releasing safely behind a flag, with fast rollback | `[[safe-rollout]]` |
| Changing a schema with zero downtime | `[[safe-migrations]]` |
| Surviving a failing dependency | `[[resilience-and-error-handling]]` |
| Driving a live incident to a blameless postmortem | `[[incident-response]]` |

## 4. Cross-cutting levers (apply across every slice)

These are not a phase — they tune *how* the loop runs (context, cost, scale, learning, reach)
without changing the route. Keep them in reach the whole way.

| Lever | Sub-skill |
|---|---|
| Push read-heavy work into isolated subagent windows | `[[subagent-context-hygiene]]` |
| Control spend without cheapening the verifier | `[[cost-dials]]` |
| Fan independent work across many agents at once | `[[parallel-orchestration]]` |
| Give each concurrent agent its own worktree + branch | `[[parallel-worktrees]]` |
| Capture corrections as reusable, triaged lessons | `[[self-learning-memory]]` |
| Reach systems outside the code, least-privilege | `[[external-tools-and-mcp]]` |
| Run the fleet unattended on one dashboard, budget-capped | `[[scheduled-autonomous-agents]]` |

## 5. The one rule — no accelerator without its guardrail (the §0 fusion)

Never run a speed pattern without the guardrail that makes it safe. Each accelerator below
loads *with* its anchoring guardrail, not before it.

| Accelerator | Anchoring guardrail (load first) |
|---|---|
| `[[parallel-orchestration]]` (fan-out) | `[[parallel-worktrees]]` (isolation) + `[[e2e-as-final-gate]]` (the contract) |
| `[[external-tools-and-mcp]]` (reach external systems) | `[[agent-security]]` (vet-before-running, controlled egress) |
| `[[scheduled-autonomous-agents]]` (unattended runs) | `[[agent-security]]` + `[[cost-dials]]` + `[[workflow-evals]]` |
| `[[safe-rollout]]` (ship fast) | `[[production-observability]]` + a tested rollback |
| `[[design-as-code]]` (ship UI fast) | `[[deterministic-gates]]` (the PR design gate) |
