# Complete workflow definition — canonical reference & source of the skills

> Single reference for the methodology: **shipping software with AI, with production discipline**.
> It serves to (a) consult and (b) generate the `SKILL.md` files (see the **Skill catalog**, §6).
> **Voice:** the author's own (1st person, senior). **Tool-agnostic:** "the orchestrator" and "the executor" are **roles**, not products; "most capable model" and "cheapest model" are tiers, not brands.

---

## 0. Thesis & principles

**Thesis:** speed without guardrails isn't fast — it's debt that blows up. AI is the **accelerator**; discipline is the **brake and the steering** that let you floor it safely. Speed and stability **correlate** (DORA/Accelerate) — quality and security aren't a tax on speed, they're what make it **sustainable**.

**The two layers of the methodology (they fuse together):** my methodology has **two complementary layers** that operate as one.
- **Speed layer — how to go fast.** Decompose a large piece of work and run it in **parallel** (subagent fan-out, isolated *worktrees*), delegate from the capable model down to the cheap one, let the agent self-correct and learn across sessions, give it the means to reach any external system, and make the final verification autonomous (E2E as the gate). This is where the order-of-magnitude gain lives: because independent work runs in parallel, wall-clock time tends toward the slowest agent's, not the sum of all of them.
- **Discipline layer — the guardrails that make speed sustainable.** Spec first, failing test first, two review gates in fresh context, Definition of Ready/Done, deterministic gates, agent security, evals.
- **The fusion:** speed **without** the guardrails is debt that blows up — parallelizing garbage just produces more garbage, faster. The guardrails are exactly what lets me **commit to speed**: because the spec, the red test, and the deterministic gates hold the behavior in place, I can release N agents in parallel without fear. Discipline isn't what slows me down; it's what authorizes me to floor it. Every speed pattern here is "safe to accelerate" **only** because a corresponding guardrail anchors it (parallelism ↔ worktrees + E2E; delegation ↔ verifiable check; self-learning ↔ memory-write approval; external tools ↔ vet-before-running).

**Principles (tenets):**
1. Speed without guardrails is debt that blows up.
2. AI is the accelerator; discipline is the brake that lets you floor it.
3. Specification first — the spec is the guardrail AI can't fake.
4. Failing test first — the red proves the request was understood.
5. The orchestrator doesn't touch the code — it plans, delegates, and verifies.
6. Whoever verifies isn't whoever wrote it.
7. "Important" blocks too — don't stop at Critical.
8. Vet before running — installing/running something malicious is irreversible.
9. Lock it in the linter/CI, not in the reminder — prose instruction is advisory.
10. Measure the agent, don't just trust it.
11. Context is the scarce resource — delegate the heavy stuff, keep the plan clean.
12. Proof, not promise.
13. Parallelize what's independent — the time cost is that of the slowest task, not the sum of the parts; isolate so they don't collide.
14. Cost is a knob, not a verdict — tune model split, context budget, and compression.
15. Fix once, record the lesson — the agent sharpens every session, not every training run.
16. Discipline ships faster, not slower — the rigorous mode avoids the debug loops that eat the time.
17. The best form, not the first one that works — a silent hack is debt that blows up; a shortcut is only worth it if documented.
18. A critical rule lives in the always-loaded rules + the deterministic gate — not in the doc nobody loads.
19. Don't fabricate — if you're not sure, say "I don't know" and verify; ground it or mark it as uncertain.
20. Don't leak outward — the agent never externalizes personal data, internal work context, or secrets to external channels; least-disclosure per destination.

---

## 1. Topology: orchestrator → executor

- **Orchestrator** (most capable model): plans, decomposes, delegates via the **standard prompt**, and **verifies**. **Never edits code directly** — it may *read* to check whether what was delivered matches the request.
- **Executor** (cheapest model): implements against a **precise brief + verifiable check**.
- **Why:** (a) whoever verifies isn't whoever wrote it → less bias; (b) the orchestrator's context stays lean; (c) cost drops — **model split** much cheaper, with negligible quality loss *if the plan is good*.
- **Watch out:** the split only pays off because the plan is precise and there's a verifiable check. Vague plan + cheap executor = cheap garbage. **Don't cheap out on the verifier** — keep the review on the strong model.

---

## 2. The workflow in execution order

Each phase has: **what it is · why · how · gate**.
> This sequence is encapsulated in the `dev-workflow` skill (§6.32) — the entry point that triggers the rest.

1. **Intake — discovery + Definition of Ready.** Discover the right intent (interview before coding) and only let the step **enter** once it's ready. *Intake gate (DoR):* clear spec, acceptance criteria defined, dependencies and edge cases known, out-of-scope explicit.
2. **Initial context files (5 layers).** Load the right context before coding (see §4.3).
3. **Cadence — clean sessions per step.** Decompose into **vertical slices**; **plan in one session, implement in another**; **plan saved as an artifact** (the **Research → Plan → Implement** pattern with intentional compaction; context-usage target of 40–60%). A bad output is cheap when the reasoning is saved separately from the code.
4. **Orchestrator → executor.** The orchestrator delegates implementation to the executor via the standard prompt (§4.2); model split applied (capable model plans/reviews, cheap one implements).
5. **Two review gates — code + security.** They run in **fresh/adversarial context** (they see only the diff + criteria, not the history). **Critical AND Important block the merge** — don't stop at Critical/High. Whoever applies the feedback brings technical rigor, not performative agreement.
6. **Definition of Done before every PR / step completion** (see §4.1). A PR/step gate, not a per-commit one (commits stay atomic, including TDD's "red" one).
7. **Deterministic gates — hooks + CI.** A prose rule/reminder is *advisory*; **a hook/CI is deterministic**. They turn the DoD into a **lock**, not a request.
8. **Agent security.** Protect the agent itself, not just the code (see §5).
9. **Evals & observability.** Measure the workflow, don't just trust it: golden tasks + regression + trace-based evaluation + LLM judge on a sample; the agent that writes isn't trustworthy as a judge of itself.

---

## 3. Cross-cutting levers (efficiency)

- **Subagents for context hygiene** (not just speed): delegate *read-heavy/disposable* work (research, reading many files, review, verification) to isolated windows that return **condensed summaries (~1–2k tokens)**; keep only the **plan + the decisions** in the main one.
- **Model split:** capable model plans/reviews; cheap model executes.
- **Research → Plan → Implement:** the plan as an artifact reused across fresh sessions; compact the status back into the plan after each verified phase.

### 3.1 Speed levers (throughput)

These are the levers of the **speed layer** — each becomes a skill in §6. The common thread: **independent work runs in parallel, and each instance of parallelism is only safe because a guardrail anchors it.**

- **Parallel fan-out → synthesis:** an **orchestrator** decomposes a large piece of work across N specialists that run in parallel and **synthesizes once**. *The time cost is that of the slowest task, not the sum of the parts* (e.g., map a large repo in a fraction of the time). Two forms: **isolated subagents** (map/reduce, cheaper) vs. **a team/crew that debates** competing hypotheses (pricier). See `parallel-orchestration`.
- **Parallel isolation (worktrees):** N filesystems, **one history** — multiple agents implement in parallel without colliding on the index/branch; the merge comes afterward, in a single place. See `parallel-worktrees`.
- **E2E as the autonomous final gate:** the end-to-end suite is the **contract** the agent must satisfy before the merge; it reads the green, marks the task done, and opens the PR — with no human in the verification loop. See `e2e-as-final-gate`.
- **Procedural memory (self-learning):** correct once → the agent records the lesson in the right memory file → future sessions read it back (reactive/proactive/analytic modes). See `self-learning-memory`.
- **External tools as "hands":** the skills are the **brain**; external tools are the **hands**; reach any system through three rungs (native tool protocol → API key + REST → drive a real browser). See `external-tools-and-mcp`.
- **Cost knobs:** three dials — model split, context budget, and token compression. See `cost-dials`.
- **Design as code:** brand/identity also have a spec (tokens, voice, layout grammar, banned words) — the same agent that ships code ships on-brand UI from a contract. See `design-as-code`.
- **Team pipeline with AC traceability:** milestone = feature, issue = acceptance criterion, PR closes the loop; **Think → Build → Check → Ship** pipeline. See `ac-traceability-pipeline`.
- **Autonomous and scheduled fleet:** many agents in flight on a single dashboard; scheduled/recurring autonomous runs triggered by schedule/issue/webhook (not by a human typing); spend observability per project/model/session. See `scheduled-autonomous-agents`.

---

## 4. Key artifacts

### 4.1 Definition of Ready (DoR) and Definition of Done (DoD)
**DoR (intake gate):** clear spec · acceptance criteria defined · dependencies known · edge cases mapped · out-of-scope explicit.
**DoD (exit gate, per PR/step):**
- Code review with no open **Critical/Important** findings.
- Security review with no **Critical/Important** findings.
- Test suite green (including the test that failed first).
- The step's acceptance criteria, all met.
- Lint + type-check clean.
- Docs/decisions (ADR) updated when a decision was made.
- Observability present (logs/metrics/tracing) when the code runs in production.
- Reversible change: compatible/reversible migration and failure paths handled, when applicable.
- No silent shortcut — every tradeoff/shortcut is documented (ADR or technical debt with an owner and a removal trigger).
- **Where the DoD lives:** in the always-loaded rules (`CLAUDE.md`/`AGENTS.md`) + the deterministic gates (hooks/CI), not just in this reference — a rule that lives only in the doc gets forgotten.

### 4.2 The standard prompt (delegation brief) — every change goes like this
```
## TASK: <step id> — <short title>

OBJECTIVE (1 sentence): <what to deliver and why>

CONTEXT: touches <module> — see @<architecture>, @<step spec>; follow the pattern of @<example-file>

REQUIREMENTS (numbered): 1) … 2) …

FILES that must change: <list>   |   OUT OF SCOPE: <list>

CONSTRAINTS: don't touch the unrelated; don't add packages; don't alter the domain unless the spec requires it; follow the conventions.

EDGE CASES: <unhappy paths to handle>

UNCERTAINTY: if you don't know or something is unclear, say so and ask/research — don't fill the gap with a guess.

ACCEPTANCE CRITERIA (= the task's DoD): [ ] <verifiable AC>  [ ] tests green  [ ] lint + types

VERIFICATION: TDD — write the failing test first; run <test cmd>; attack the root cause; show the evidence.

OUTPUT: diff + test output. Stop when AC and check pass.
```
Prompt principles: **self-contained** (names files/interfaces, says what's out of scope, ends with verification) · **specific > vague** · **positive > negative** (say what to do + the alternative).

### 4.3 Initial context files (5 layers)
1. **Agent rules** (always loaded): `AGENTS.md` / project context file · `constitution.md` (immutable principles).
2. **Product** (why & what): `VISION.md` · `PRD.md` · `ROADMAP.md`.
3. **Architecture** (how): `ARCHITECTURE.md` · ADRs (`docs/adr/`) · `data-model.md` · `contracts/`.
4. **Execution** (do): `spec.md → plan.md → tasks.md` · `research.md` · `quickstart.md`.
5. **Quality & conventions:** `CONVENTIONS.md`/`STYLE.md` · `TESTING.md` · `SECURITY.md`/`THREAT-MODEL.md` · `GLOSSARY.md`.

### 4.4 How to write the rules (inside those files)
- **Specific > vague** — "use specific types; `any` is forbidden", not "follow best practices".
- **Positive > negative** — say what to do + the alternative; a negative only as a pointed hard boundary.
- **Codify once** — distill the language best-practices research into `CONVENTIONS.md` or a skill; don't repeat it in every prompt.
- **Lock it in the linter, not in the reminder** — the real rule is the linter/type-checker + hook (deterministic); prose is advisory.

---

## 5. Agent security (threat model)

**Threats (OWASP Top 10 for agentic applications):** prompt injection (leads the failures), insecure tool execution & excessive agency, memory poisoning, and **supply chain** of skills/external tools (a malicious component posing as trusted; tool/description "poisoning").

**Defenses:** sandbox/least-privilege (minimal tool scope, validate arguments), **vet/sign/pin** dependencies (SBOM), external content = **untrusted** (delimit instruction vs. data), approve memory/skill writes, kill switch.

**The no-return rule — "vet before running":** a **vulnerable** dependency is a future risk and **reversible** (fix/update → gate at the PR + scheduled scan). A **malicious** dependency **executes the instant of install/run** (post-install script, a skill that exfiltrates secrets, a poisoned tool) — **immediate and irreversible**. Therefore: **every new dependency/skill/tool runs first in an isolated sandbox (no network, no secrets), goes through a supply-chain audit, and only then is promoted.** Running = consummating.

**When to run each thing:** code verification against the OWASP Top 10 → at the PR (lock); supply-chain audit → at adoption (sandbox) + at the PR + **scheduled** (a CVE appears on its own); agent-security re-verification → on every material change to prompts/tools/memory/policies.

---

## 6. Skill catalog (source for the `SKILL.md` files)

Each entry becomes a skill in the open **agentskills.io** standard: a `<slug>/SKILL.md` folder with frontmatter (`name` + `description`) and a body in the **When to Use / Procedure / Pitfalls / Verification** sections. Tool-agnostic; concrete examples flagged as adaptable.
> **Role:** each skill indicates a role — `planner` (orchestrator), `executor` (whoever codes), `reviewer` (verifier), or `operator` (operations/process) — to make clear who loads it: role, not product.
> **Authoring best practices** (e.g., the `skill-creator` skill):
> - **The `description` is the trigger.** Concentrate the whole "when to use" in it (not just the "what it does") and be slightly *pushy* to fight under-triggering — e.g., *"…use whenever the user mentions X/Y/Z, even without asking explicitly."* The `When to Use` in the body is elaboration; the `description` has to fire on its own.
> - **Bundle resources:** `scripts/` for deterministic/repeated work, `references/` for large docs (with an index if >300 lines), `assets/` for templates/icons/fonts. If every invocation would rewrite the same helper, turn it into a script.
> - **Ground every skill:** `context7` (the current official doc of the tool/lib the skill touches) + **web** research (current best practices, standards like OWASP, real pitfalls) + similar skills — avoids outdated/hallucinated content. The version-specific stuff goes in `references/` (updatable).
> - **Complete frontmatter:** `name` (required, ≤64 chars, lowercase/numbers/hyphens, **same as the folder name**) and `description` (required, ≤1024 chars, in **3rd person** — what it does + when to use, slightly *pushy*). Useful optionals: **`allowed-tools`** (least-privilege — declare only the tools the skill needs; e.g., audit = `Read/Grep/Glob`, deploy = `Bash` with a narrow matcher), `license`, `metadata` (author/version — and where the `Role` can live), `compatibility`.
> - **Progressive disclosure:** keep the `SKILL.md` lean (ideally <500 lines; metadata ~100 words) and point to the reference files instead of bloating.
> - **Style:** imperative, with **examples** (Input/Output) and **the why** of each step — avoid rigid `MUST`/`ALWAYS`.
> - **Validate:** test the skill with 2–3 real prompts (quality) and, separately, **optimize the `description` for triggering** (an eval loop with cases that should and shouldn't fire). See `skill-authoring`.
> - **Anti-shortcut table:** include in each skill a short *tempting shortcut → why it fails → what to do* table — it stops the agent from rationalizing skipping the discipline (the anti-hack principle, operationalized per skill).
> - **Explicit exit criteria:** the `Verification` is a gate — the agent doesn't advance without completing it; keep the exit criteria objective.
> - **Anchor in named principles** where they fit (Chesterton's Fence, test pyramid, Hyrum's Law, trunk-based, Shift Left) — for concreteness and authority.

> `description` convention (frontmatter): start with "Use when…" and keep it in a single sentence (activation trigger).

> **Why this format (lazy-loading / progressive disclosure):** the frontmatter `description` is the only thing **always loaded** — it's the routing layer the agent indexes. The body (Procedure etc.) only enters the context **on a match** with the task; auxiliary references are even lazier (loaded only if the body asks). That's what lets a shelf with hundreds of skills cost ~0 context while dormant — capabilities loaded on demand keep the window lean. It mirrors the distinction between the **always-present rules file** (identity/hard constraints, §4.3) and the **skills** (procedures fetched when needed). Hence the discipline of keeping the `description` sharp: it's the activation trigger.

### 6.1 `discovery-and-definition-of-ready`
- **description:** Discovers the right intent through interview before any code and gates entry on readiness (DoR), so you build the thing actually wanted instead of the first interpretation. Use whenever you open a new feature or step, before any spec or code — even if the user already shows up "knowing what they want" and doesn't ask for a discovery phase.
- **When to Use:** every new step/feature.
- **Procedure:** 1) interview (implementation, UX, edge cases, trade-offs); 2) write the spec; 3) check the DoR (clear spec, AC, dependencies, edge cases, out-of-scope); 4) only then release for implementation; ask one question at a time and state a **confidence number (0–100%)** before advancing — only move to DoR near ~95% (if you can't predict the next 3 questions/answers, the number is too high); close with a short restate including an **"Out of scope"** line.
- **Pitfalls:** skipping discovery and building the wrong thing; entering without AC.
- **Verification:** a spec exists + a checked DoR checklist.

### 6.2 `context-files-bootstrap`
- **description:** Assembles and validates the 5 layers of context files, keeping the agent rules file short and specific and placing the DoD and the quality gates in it (always loaded), not just in the documentation. Use when starting or organizing a repo, or whenever the agent seems to "forget" the project's conventions and patterns — even if no one asks to configure the context.
- **Procedure:** create/validate the 5 layers (§4.3); keep the agent rules file short and specific; **place the DoD and the quality gates in the rules file** (`CLAUDE.md`/`AGENTS.md`, always loaded), not just in the documentation.
- **Pitfalls:** bloating the rules file (the agent ignores it); missing `constitution.md`/ADRs.
- **Verification:** the 5 layers exist; the rules file is lean.

### 6.3 `clean-session-cadence`
- **description:** Keeps each session clean by working in vertical slices with the plan persisted as a durable artifact, so a bad output is cheap and the context window stays lean. Use whenever a task is big enough to tempt a big-bang, or when the context window starts to fill — even without anyone explicitly asking for this cycle or a clean session.
- **Procedure:** decompose into vertical slices; plan in one session; implement in another; save the plan as an artifact; compact status back into the plan; keep context at 40–60%.
- **Pitfalls:** big-bang instead of slices; letting context fill up.
- **Verification:** a plan-artifact exists per step; sessions are separated.

### 6.4 `orchestrator-executor`
- **description:** Separates planning, decomposition, delegation, and review (capable model) from implementation (cheap model), applying the model split and keeping the orchestrator out of code editing. Use whenever you're delegating implementation to an executor or running a fleet of agents — even if the request is just "make this change" and no one mentions model split.
- **Procedure:** the orchestrator plans/decomposes/delegates via the standard prompt/verifies; the executor implements; apply model split; keep the review on the strong model.
- **Pitfalls:** orchestrator editing code; cheapening the verifier; vague plan.
- **Verification:** writes only by the executor; reviews on the strong model.

### 6.5 `standard-change-prompt`
- **description:** Packages every delegated change into a self-contained, verifiable brief instead of free text, so the executor has no gap to fill with a guess. Use whenever you write a request for an executor or subagent, even when the task seems simple enough to send "in one sentence".
- **Procedure:** fill in the brief (§4.2): objective/context/requirements/files/constraints/edge cases/AC/verification/output.
- **Pitfalls:** free-text prompt; no verifiable check; negative framing; filling uncertainty with a guess instead of saying "I don't know"/asking.
- **Verification:** the prompt has all the sections and a verifiable check.

### 6.6 `spec-driven-development`
- **description:** Generates and validates the specification (what/why + acceptance criteria) before writing code, enumerating edge cases and tying commits to the AC to pin down the behavior the model would otherwise fill in with guesses. Use whenever you're implementing a feature or non-trivial change, or when the correct behavior could be ambiguous — even if the user only describes the result and doesn't ask for a "spec".
- **When to Use:** every non-trivial feature/step; whenever the correct behavior could be ambiguous (the model fills ambiguity with confident guesses).
- **Procedure:** spec first; enumerate AC and edge cases; tie commits to the AC.
- **The three modes (and why the disciplined one wins):** with the same request there are three modes.
  1. **Code on the spot** (no plan, no spec): the fastest to put something on screen, the slowest to reach **correct** — no test/reviewer catches the silent bug; it ships and dies days later.
  2. **Plan in the chat, then code**: right thinking, right form, atomic commits — but the plan is **prose, not an executable contract**; no failing test pins the behavior, and saving to disk is optional.
  3. **Spec → failing tests → green, on disk** (the disciplined mode): names the bug from the first card, enumerates edge cases, ties commits to the AC, leaves a **durable contract** the next agent/human reuses months later. It costs more artifact — overkill only if you're going to throw it away.
  **The counterintuitive flip:** the disciplined mode usually **ships faster, not slower** — because it avoids the **debug loops** that "code on the spot" pays for mid-flight. Rigor isn't the tax on speed; it's the shortcut.
- **Pitfalls:** coding before specifying; vague AC; treating the prose plan as if it were a contract; throwing the spec away when the work is durable.
- **Verification:** a spec with AC exists; the code traces back to them; the critical behavior is pinned by a test that failed first.

### 6.7 `test-driven-development`
- **description:** Drives implementation from a failing test first, so the red proves the request was understood before any code exists and the behavior stays pinned. Use whenever you're implementing a feature or fixing a bug, before any implementation code — even without an explicit request for "TDD" or "write the test first".
- **Procedure:** 1) failing test (red); 2) minimum to pass (green); 3) refactor; atomic commit tied to the AC (favor the base of the test pyramid: more unit, fewer E2E) (~80% unit / 15% integration / 5% E2E); size tests by cost (SMALL no I/O, ms · MEDIUM localhost, s · LARGE external, min); prefer test doubles in the order real > fake > stub > mock; in tests, clarity (DAMP) over DRY.
- **Pitfalls:** implementing before the test; mocking what should be tested.
- **Verification:** the diff shows the test added before the implementation; suite green.

### 6.8 `systematic-debugging`
- **description:** Attacks the root cause of a defect captured by a reproducing test, rather than suppressing the symptom. Use whenever something breaks, fails, or behaves unexpectedly — when the user says "it errored", "it doesn't work", or "it's weird" — before proposing any fix.
- **Procedure:** reproduce → isolate → root cause → write the test that reproduces it → fix → confirm green.
- **Pitfalls:** suppressing the symptom; fixing without a regression test.
- **Verification:** a test that used to reproduce the bug exists, now green.

### 6.9 `code-review-gate`
- **description:** Reviews a change in fresh, adversarial context with an anti-hack lens, blocking the merge until Critical and Important findings are resolved — because whoever verifies isn't whoever wrote it, and Important is not "later". Use before any merge or when closing a step — even when the change looks "too simple to review".
- **Procedure:** an isolated reviewer sees only the diff + criteria; classify Critical/Important/Minor; fix Critical and Important before proceeding. Apply the anti-hack lens — flag hardcode, a special-case that should be general, a suppressed error, copy-paste, a bypassed abstraction, and "temporary" with no ticket; block or demand the documented tradeoff (see solution-design); review across **5 axes** (correctness, readability, architecture, security, performance); **size the change** (~100 lines ideal, ~300 acceptable, ~1000 → request a split: stacked/by-file-group/horizontal/vertical); label non-blocking findings Nit/Optional/FYI alongside Critical/Important/Minor.
- **Pitfalls:** skipping because "it's simple"; stopping at Critical/High and leaving Important as debt; hunting only bugs and missing over-build/unrequested features (a defect class); a stated rationale ("YAGNI", "the plan asked") never downgrades severity; pre-judging findings (an orchestrator biasing its own reviewer).
- **Verification:** no open Critical/Important; Critical **and** Important were resolved/implemented before merge — Important is not "later".

### 6.10 `security-review-gate`
- **description:** Runs the security review over the diff against the OWASP Top 10 (injection, XSS, authn/authz, insecure data, vulnerable deps), includes a supply-chain audit (SCA/SBOM), and handles the Critical/Important findings. Use before any merge, and whenever the change touches authentication, user input, sensitive data, or new dependencies — even without the user asking for a security review.
- **Procedure:** run the security review on the diff; handle Critical/Important; include a supply-chain audit (SCA/SBOM).
- **Pitfalls:** running it only at the end; ignoring Important findings.
- **Verification:** review clean of Critical/Important; SCA with no pending alerts; Critical **and** Important findings were fixed before merge — Important blocks, it does not become backlog.

### 6.11 `agent-security`
- **description:** Protects the agent itself, treating external content as untrusted and vetting-before-running, because a malicious component executes the instant it runs — immediate and irreversible. Use whenever you're adopting, installing, or running any external skill, tool, MCP, or dependency — before the first `run`, even if the source looks trustworthy.
- **Procedure:** treat external content as untrusted; run the new component first in a sandbox with no network/secrets; audit (sign/pin/SBOM); least-privilege of tools; only then promote; **egress control (least-disclosure):** treat external channels (messages, web, tools/MCP, logs, public artifacts) as untrusted sinks and **do not externalize personal data, internal work context, or secrets** — send only the minimum needed for the destination, redacting/omitting the rest.
- **Pitfalls:** installing/running before vetting (irreversible); a lazy allowlist; broad permissions; leaking PII/internal context/secrets via message, log, web, or artifact — especially in an autonomous run.
- **Verification:** every new component passed through the sandbox + audit before promotion; no internal/sensitive data leaves for an external channel without explicit authorization for that destination.

### 6.12 `definition-of-done`
- **description:** Runs the full Definition of Done checklist as the exit gate before generating the PR, anchored in the agent's always-loaded rules and locked by the deterministic gates — not just in the documentation. Use whenever you're close to opening a PR or declaring a step complete, even if it seems like it's "already done".
- **Procedure:** run the DoD checklist (§4.1); only then generate the PR. The DoD **lives in the agent's always-loaded rules** (`CLAUDE.md`/`AGENTS.md`) **and** is locked by the **deterministic gates** (see `deterministic-gates`) — not just in this doc.
- **Pitfalls:** treating DoD as a per-commit gate; skipping items; leaving the DoD only in the doc/skill (loaded on demand) → forgotten.
- **Verification:** the entire DoD checklist checked off.

### 6.13 `deterministic-gates`
- **description:** Turns advisory prose rules into a real lock via hooks and CI that block until the gates pass — because a prose reminder is advisory and a hook/CI is deterministic. Use whenever something needs to be absolute and not merely advised in prose — when setting up the quality pipeline or when "advisory" rules are being ignored, even without a request to "automate the gates".
- **Procedure:** configure a hook that runs lint/types/tests (and the security review) and blocks until it passes; mirror the same gates in CI; local pre-commit; order the gate pipeline (LINT→TYPE→UNIT→BUILD→INTEGRATION→E2E→SECURITY→BUNDLE) with no gate skipped; **Shift-Left** (fail early, cheaper); an owner ("Build Cop") unblocks CI when it breaks; inject the routing skill (`dev-workflow`) via a **session-start hook** and **re-inject on compaction** — skill discovery becomes a gate, not a habit; a test fails if any action happens before the skill loads.
- **Pitfalls:** relying on a rule/prose (advisory) for something that needs to be absolute.
- **Verification:** the gate actually blocks (turn/merge) when something fails.

### 6.14 `workflow-evals`
- **description:** Measures the agent's workflow instead of just trusting it, so you can tell improvement from regression — and the agent that writes is never trusted as judge of itself. Use whenever you need to know whether the agent is improving or regressing, or before changing prompts/skills at scale — even if no one asks for "evals".
- **Procedure:** build golden tasks + a regression suite; score traces (tool calls, handoffs, planner outputs); LLM judge on a sample; failing production traces become new cases.
- **Pitfalls:** the agent judging itself; measuring only cost, not quality; **metric honesty** — an agent reading static code cannot measure runtime latency/CWV: mark it "not measured" and label findings "potential impact", not fact.
- **Verification:** the same evals run local/CI/production; regressions are caught.

### 6.15 `subagent-context-hygiene`
- **description:** Delegates research, heavy-reading, and verification to subagents in isolated windows, returning only condensed summaries to the main context and keeping only the plan and decisions there. Use whenever a task is read-heavy or messy — sweeping many files, exploring a large repo, checking long outputs — before dumping all of that into the main session.
- **Procedure:** delegate research/heavy-reading/verification to isolated windows; receive condensed summaries; keep only the plan + decisions in the main one; pass brief/report/diff as a **file path, never pasted into the prompt** (anything pasted stays resident and is re-read every turn); keep a `progress.md` that **survives compaction** (else the controller re-dispatches completed tasks).
- **Pitfalls:** dirtying the main context with dumps; delegating what needs the whole context.
- **Verification:** the main one kept the plan/decisions; the heavy stuff ran isolated.

### 6.16 `writing-rules`
- **description:** Writes concrete, positive rules and conventions (with the alternative explicit), distills them once into `CONVENTIONS.md`/a skill, and makes the linter/CI the lock — specific instead of vague, codified instead of repeated in every prompt. Use whenever you're defining standards for the agent or catch yourself repeating the same correction, even without the user mentioning "writing rules".
- **Procedure:** write concrete, positive rules with the alternative; distill into `CONVENTIONS.md`/a skill; make the linter/CI the lock.
- **Pitfalls:** "follow best practices" (vague); only a negative; repeating in every prompt; relying on the reminder.
- **Verification:** the rules are concrete + there's a corresponding automated enforcement.

---

### Speed layer — throughput skills

> The entries below (6.17–6.25) are the **speed layer**. Each one is only "safe to accelerate" because a guardrail from the discipline layer anchors it — the fusion described in §0.

### 6.17 `parallel-orchestration`
- **description:** Runs independent work across N agents in parallel and synthesizes the returns once, so wall-clock time tends toward the slowest task, not the sum of the parts. Use whenever the task is large and divisible without shared state — mapping a huge repo, sweeping many files, generating/reviewing several hypotheses — instead of processing everything in series.
- **When to Use:** large, divisible tasks (mapping a huge repo, sweeping many files, generating/reviewing several hypotheses) where the parts don't share state.
- **Procedure:** 1) the orchestrator decomposes the task into N independent briefs; 2) fires N agents in parallel, each isolated with its prompt; 3) synthesizes the returns **once** into an artifact (e.g., `RESEARCH.md`); 4) choose the topology — **isolated subagents** (map/reduce, no cross-talk, lower token cost) for focused lookups/code search/structured reports, or **a team/crew that debates** (competing hypotheses, parallel review, cross-layer refactor, higher cost) when the discussion is worth it.
- **Pitfalls:** parallelizing work with dependencies/shared state (it collides); decomposing wrong and paying tokens for nothing; using an expensive team where a cheap map/reduce would do; forgetting to synthesize (N loose outputs aren't a result); **named anti-patterns:** router persona, persona-calls-persona, paraphrasing orchestrator, deep subagent trees — issue all subagent calls in a single turn or parallelism is defeated.
- **Verification:** the parts were in fact independent; wall-clock time ≈ that of the slowest agent (not the sum); a single synthesis exists.

### 6.18 `parallel-worktrees`
- **description:** Gives each agent its own worktree and branch (N filesystems, one history), letting each work in an isolated filesystem and integrating later in a single place via merge. Use whenever there's more than one agent writing to the same repo at the same time — it's a prerequisite of parallelism, not a luxury; without isolation, no real parallelism.
- **When to Use:** whenever there's more than one agent writing to the same repo at the same time. Without isolation, **no parallelism**.
- **Procedure:** 1) create a worktree per agent, each on its branch; 2) each agent works in its isolated filesystem; 3) integrate later, **in a single place**, via merge. Adaptable: the concrete worktree mechanism is an example — the rule is "N filesystems, one history".
- **Pitfalls:** multiple agents in the same directory/branch/index (manifest conflict, dirty index, branch thrash); treating this as a detail — it's a prerequisite of parallelism, not a luxury.
- **Verification:** each agent has its own filesystem; the history stays single; the merge is an explicit and clean step.

### 6.19 `e2e-as-final-gate`
- **description:** Uses the deterministic end-to-end suite as the contract the agent must satisfy — runs it headless in CI (or an agent-driven browser for flows without a spec), and only with the green does the agent mark done and open the PR, with no human in the verification loop. Use whenever you're closing a step whose behavior crosses the entire application, where type-check and unit tests don't prove that the real flow works — instead of trusting the agent's self-assessment.
- **When to Use:** before closing a step/PR whose behavior crosses the entire application (end-to-end flows), where type-check and unit tests aren't enough to prove the real flow works.
- **Procedure:** 1) write the **scripted, deterministic** E2E (selectors, actions, asserts) as the contract to satisfy; run it headless in CI; 2) for flows that don't have a spec yet, use an **agent-driven browser** (no script — it reasons step by step) to validate and, if you want, **distill the scripted E2E** from the session; 3) the agent reads the green result, marks the task complete, and opens the PR — with no human in the verification loop. The concrete browser/test-runner drivers are adaptable examples; **Iron Law:** if you didn't run the verification command in THIS turn, don't claim it passes — verify by **evidence** (VCS diff, test output), not a subagent's "done"; for a bug fix, **revert-and-reconfirm** (test passes → revert → must fail → restore → passes).
- **Pitfalls:** trusting type-check/unit as proof of a flow (they lie about end-to-end behavior); letting the agent declare "done" without the E2E green; not isolating when the E2E touches external resources.
- **Verification:** a green E2E suite that covers the flow exists; the agent's "done" is tied to that green, not to its self-assessment.

### 6.20 `self-learning-memory`
- **description:** Captures corrections as lessons and triages them to the right memory file (project memory, cross-project platform gotchas, or permanent rules), rereading them at the start of the next sessions — with every memory write going through approval. Use whenever you correct the agent about something recurring (a platform gotcha, a project convention, a known trap) that shouldn't need to be explained again, even without a "note this down" request.
- **When to Use:** whenever you correct the agent about something recurring (a platform gotcha, a project convention, a known trap) that shouldn't need to be explained again.
- **Procedure:** three modes — **reactive** (user corrects → record the lesson), **proactive** (session start → read the lessons → apply), **analytic** ("what did you learn" → review + table). Triage of **where the lesson lands**: project-specific lesson memory (e.g., `.self-improvement/lessons.md`) · cross-project platform-gotchas repository (e.g., `KNOWLEDGE.md`) · permanent rules/conventions (the agent rules file). **Guardrail:** memory writes go through **approval** (memory is a poisoning vector — see `agent-security`); the "instruction vs. data" delimitation applies to the captured content.
- **Pitfalls:** letting the agent write memory without approval (memory poisoning); dumping everything in a single file (the triage is what makes it work); recording noise instead of reusable lessons.
- **Verification:** the lesson landed in the right file; a future session reads it back and avoids the error; every memory write was approved.

### 6.21 `external-tools-and-mcp`
- **description:** Connects the agent to external systems by descending three rungs in order — native tool protocol, then API key + REST, and lastly driving a real browser — with least-privilege and treating external content as untrusted. Use whenever the task requires acting on something outside the code (sending a message, reading a database, operating a SaaS, navigating a UI) — the agent can reach any system a human could, without jumping straight to browser-driving.
- **When to Use:** the task requires acting on a system outside the code (sending a message, reading a database, operating a SaaS, navigating a UI).
- **Procedure:** descend the three rungs in order — 1) **native tool protocol** (typed actions for the system, when one exists); 2) **API key + REST** (the skill calls the API when there's no native protocol); 3) **drive a real browser** (when there's no API at all). Rule: *the agent can reach any system a human could.* The concrete protocols/products are adaptable examples. **Guardrail:** every external tool/connector is supply chain — vet-before-running, least-privilege, external content is untrusted (see `agent-security`).
- **Pitfalls:** jumping to browser-driving when there was a clean API; granting broad tool scope; treating an external tool's output as trusted; adopting a connector without vetting.
- **Verification:** the agent reaches the system through the highest available rung; minimal scope; the connector passed the supply-chain audit.

### 6.22 `cost-dials`
- **description:** Controls spend without losing quality by tuning three dials — model split (capable plans/reviews, cheap executes), context budget (compact and open a fresh session before the cache-window limit), and token compression (cut filler and verbose schemas). Use in long sessions or fleets of agents where cost can explode, or whenever "spend became a problem" — without cheapening the verifier.
- **When to Use:** long sessions or fleets of agents where cost can explode; whenever "spend became a problem".
- **Procedure:** tune the three dials. 1) **Model split** — the most capable model plans/reviews, the cheaper one executes (much lower cost, quality preserved *if the plan is good*); **don't duplicate here** — see `orchestrator-executor`, which is the canonical source of the split. 2) **Context budget** — compact long sessions; persist into state what's worth keeping; open a fresh session before **exceeding the cache window** (the cost jumps when you go past it); keep context at 40–60% (see `clean-session-cadence`). 3) **Token compression** — cut filler/noise and trim verbose tool schemas (~30–60% off in long sessions). The concrete compression hooks are adaptable examples.
- **Pitfalls:** cheapening the **verifier** (the split only pays off with a good plan + verifiable check — see `orchestrator-executor`); letting context fill up to the cache-window limit; compressing to the point of losing information the plan needs.
- **Verification:** the split keeps the review on the strong model; context stays below the cache-window limit; compression reduces tokens without losing the plan/decisions.

### 6.23 `design-as-code`
- **description:** Treats design as a spec — writes the brand contract (tokens, voice/tone, layout grammar, banned words) as the single source of truth, gates it at the PR (banned-word filter + token diff), and generates the surfaces from it. Use whenever the deliverable has visible UI or identity — app, site, deck, docs — so the agent ships on-brand from a contract instead of "vibe" in prose, even without an explicit design-system request.
- **When to Use:** any feature with visible UI/identity, or generation of surfaces (app, site, deck, docs) that need to be consistent with the brand.
- **Procedure:** 1) write the **brand contract** (design tokens, voice/tone, banned words, layout grammar); 2) treat it like the other context/convention files — a single source of truth; 3) **gate at the PR**: banned-word filter + token diff, mirroring the code's deterministic gates; 4) generate the surfaces from the same contract. Adaptable: the agent can consume finalized designs (e.g., variables → tokens, auto-layout → flex/grid) as additional context — always subordinate to the brand contract; for UI, follow a **state-management tree** (useState → lift → context → URL → server-state → global store; avoid prop drilling >3 levels); ensure **WCAG 2.1 AA accessibility** (contrast ≥4.5:1, touch targets ≥44×44px, visible focus, keyboard nav); **avoid the AI aesthetic** (purple gradients, shadow/rounded-everything).
- **Pitfalls:** letting the brand become "vibe" in prose instead of checkable tokens/rules; adopting a design tool's built-in aesthetic without repainting with your own tokens (its DNA leaks into the outputs); not gating on-brand at the PR (it becomes advisory).
- **Verification:** a brand contract exists as a file; the PR gates banned words + token diff; the generated surfaces trace back to the contract.

### 6.24 `ac-traceability-pipeline`
- **description:** Makes the backlog the source of truth — milestone = feature, issue = acceptance criterion, PR closes the loop — so every test/review/commit traces back to an AC and "tasks done" is never confused with "goals achieved". Use in team work (not single-dev) where tasks need to trace back to goals, even without anyone asking for traceability.
- **When to Use:** **team** work (not single-dev) where tasks need to trace back to goals, and "tasks done" can't be confused with "goals achieved".
- **Procedure:** map **milestone = feature, issue = AC, PR closes the loop**; every test/review/commit ties back to the issue's AC (no drift). Run the four-verb pipeline: **Think** (scan · research · propose) → **Build** (implement · test) → **Check** (review · verify — *verify-before-shipping with evidence*; here lives the distinction between "tasks done" and "goals achieved") → **Ship** (verify · test · commit · PR). Sync the state with the backlog in start/end-of-session rituals, across the whole team.
- **Pitfalls:** confusing "tasks completed" with "AC met" (skipping the Check); commits/tests that tie to no AC (drift); assuming single-dev in a team flow.
- **Verification:** each issue is an AC; each test/review/commit traces back to an AC; the Check produced **evidence**, not just a "done" mark.

### 6.25 `scheduled-autonomous-agents`
- **description:** Takes the human off the critical path — puts the agent fleet on a single dashboard, fires autonomous runs by schedule/issue/webhook (not by someone typing), gives spend observability per project/model/session, and runs each agent isolated and within budget. Use when the ceiling becomes "one person per session at a time" or there's recurring work that shouldn't depend on you remembering to start it, even without an "automate" request.
- **When to Use:** when the ceiling becomes "only one person sits in front of one session at a time"; recurring work that shouldn't depend on your memory of starting it.
- **Procedure:** 1) **one dashboard, all the agents** — each in-flight session on a card (what it's doing, for how long, how much it spent) for triage in seconds; 2) **scheduled/recurring runs** — pick the project, budget, prompt, and cadence (hourly/daily/weekly) or trigger by **issue/webhook**, not by a human typing; 3) **spend observability** per project/model/session (find the leak before it bleeds) — this **complements** `workflow-evals` (cost is one dimension; quality/traces is the other); 4) the human only unblocks what needs judgment, with a notification when an agent asks for help. **Guardrail:** an unrestricted autonomous agent runs **isolated** (sandbox/worktree/VM) and within budget — see `agent-security` and `cost-dials`; **controlled egress:** with no human in the loop, the agent does not externalize PII/context/secrets — destination allowlist + redaction.
- **Pitfalls:** running an autonomous fleet with no isolation/budget (an unrestricted shell on its own is dangerous); measuring only cost and not quality (see `workflow-evals`); letting the trigger depend on a human remembering; an autonomous agent leaking internal data with no one to catch it.
- **Verification:** the agents fire by schedule/issue/webhook without intervention; spend is observable per project/model/session; autonomous runs run isolated and with a budget.

### Operations skills (day-2)

> The *runtime* layer: how the software survives reality after the deploy. Pattern: the **executor** applies it in the code; the **orchestrator** demands it in the DoR/DoD and **verifies**; the **operator** runs the process ones.

### 6.26 `production-observability`
- **Role:** executor (instruments) + operator (SLOs/alerts/dashboards).
- **description:** Instruments the service with correlatable structured logs, key metrics (rate/errors/duration, utilization/saturation), and distributed tracing, and defines SLOs and actionable alerts (user symptom, not cause) with a dashboard per service. Use when implementing any code that goes to production, so you can answer "is it healthy?" and "where did it break?" without opening the code — even without an observability request.
- **When to Use:** any code that goes to production.
- **Procedure:** 1) correlatable structured logs (request/trace id); 2) key metrics (rate, errors, duration; utilization/saturation); 3) distributed tracing at service boundaries; 4) SLOs + **actionable** alerts (user symptom, not cause); 5) one dashboard per service; write **2–4 on-call questions** first and instrument to answer them; cover **RED** (Rate/Errors/Duration) + **USE** (Utilization/Saturation/Errors); **cardinality rule** — never use userID/raw URL/error message as a metric label; generate a correlation ID at the boundary and propagate it; **test-fire each alert once** and link a runbook.
- **Pitfalls:** noisy log with no correlation; non-actionable alert; vanity metric instead of user symptom.
- **Verification:** you can answer "is it healthy?" and "where did it break?" without opening the code; the alert fires on a real symptom.

### 6.27 `safe-rollout`
- **Role:** executor (wraps in a flag) + operator (rollout/rollback strategy).
- **description:** Decouples deploy from release with feature flags, releases gradually (canary/percentage) watching the SLOs, and keeps fast rollback (flag off / revert) as the first response, with a kill switch for dependencies. Use whenever you ship a change with risk of production impact, to revert in seconds without a redeploy — even if the request is just "do the deploy".
- **When to Use:** any change with risk of production impact.
- **Procedure:** 1) deploy ≠ release — hide behind a feature flag; 2) gradual rollout (canary/percentage) watching the SLOs; 3) **fast rollback** (flag off / revert) as the first response; 4) kill switch for dependencies; 5) clean up dead flags; use a per-stage **decision table** (error within ~10% of baseline → advance; 10–100% → hold; >2× → rollback; p95 within ~20% → advance, >50% → rollback); promote in stages (5%→25%→50%→100%); **clean up the feature flag within ≤2 weeks** of 100%.
- **Pitfalls:** deploy = release (all or nothing); a rollback that depends on a slow redeploy; eternal flags become debt.
- **Verification:** it reverts in seconds without a redeploy; the canary catches a regression before reaching 100%.

### 6.28 `safe-migrations`
- **Role:** executor.
- **description:** Runs migrations without downtime via the expand-contract pattern — adds the new while keeping the old (code reads both), does an idempotent and resumable backfill, migrates readers/writers, and only removes the old when nothing uses it anymore, with a tested backup before any destructive step. Use whenever you alter a schema, data format, or persisted contract, even if it seems like a small change you can "do in a single step".
- **When to Use:** any alteration of a schema, data format, or persisted contract.
- **Procedure:** 1) **expand** — add the new while keeping the old; the code reads both; 2) **idempotent and resumable** backfill; 3) migrate readers/writers; 4) **contract** — remove the old only when nothing uses it anymore; 5) tested backup before any destructive step; treat code as a **liability** — before removing, apply the **Churn Rule** (the infra owner migrates their own users) and identify **zombie code** (no commits in 6+ months, no owner); **compulsory vs. advisory** deprecation with a removal trigger.
- **Pitfalls:** destructive migration in a single step; non-resumable backfill; assuming downtime.
- **Verification:** the app runs on both versions during the migration; a rollback path exists; the backup restores.

### 6.29 `resilience-and-error-handling`
- **Role:** executor.
- **description:** Handles the unhappy paths on purpose — timeouts on everything, retry with backoff + jitter only on what's idempotent, idempotency keys, circuit breaker/bulkhead to isolate failure, graceful degradation, and actionable errors. Use whenever you integrate with anything that can fail or repeat (network, I/O, external services), instead of coding only the happy path — even without the user mentioning resilience.
- **When to Use:** every external call, I/O, or operation that can fail/repeat.
- **Procedure:** 1) timeouts on everything; 2) retry with backoff + jitter **only on what's idempotent**; 3) idempotency keys for repeatable operations; 4) circuit breaker / bulkhead to isolate failure; 5) graceful degradation (fallback, not a blank screen); 6) actionable errors.
- **Pitfalls:** only the happy path; retry on a non-idempotent operation (duplicated effect); absence of a timeout (cascading hang).
- **Verification:** tests of the failure paths exist; fault injection shows graceful degradation, not collapse.

### 6.30 `incident-response`
- **Role:** operator (orchestrator / ops agent / human).
- **description:** Conducts the response to production incidents — detect via alert/SLO, triage severity and impact, mitigate first (rollback/flag off) before hunting the root cause, communicate status, and do a blameless postmortem that becomes corrective action and feeds the memory. Use whenever there's an alert, degradation, or failure in production, or when the user says it "went down", "is out", or "broke in prod".
- **When to Use:** a production incident (alert, degradation, failure).
- **Procedure:** 1) detect via alert/SLO; 2) triage severity and impact; 3) **mitigate first** (rollback / flag off) — restore the service before finding the root cause; 4) communicate status; 5) **blameless postmortem** → corrective actions → feeds `self-learning-memory`.
- **Pitfalls:** hunting the root cause before mitigating (prolongs the impact); a postmortem that blames a person instead of a process; a lesson that doesn't become a change.
- **Verification:** time-to-mitigate recorded; each incident generates a traceable corrective action.

### 6.31 `solution-design`
- **Role:** planner.
- **description:** Generates 2–3 viable approaches, weighs the trade-offs (simplicity, maintainability, blast radius, reversibility, cost), and picks the best fit for the real requirement — neither the first that compiles nor the most gold-plated — recording the choice and the why, and any shortcut as a conscious decision with an owner. Use before coding any non-trivial change, in the plan, even when an obvious solution that "works" already exists.
- **When to Use:** any non-trivial change, before coding (in the plan).
- **Procedure:** 1) generate 2–3 viable approaches; 2) weigh trade-offs (simplicity, maintainability, blast radius, reversibility, cost); 3) pick the best fit for the **real** requirement — neither the first that compiles nor the most gold-plated (YAGNI applies); 4) record the choice and the why (in the plan/ADR); 5) if you take a shortcut, let it be a **conscious, documented decision** (technical debt with an owner and a removal trigger), never a silent default.
- **Pitfalls:** implementing the first option that works (a hack); the opposite — over-engineer/gold-plate; an undocumented shortcut that becomes permanent.
- **Verification:** the plan shows the alternatives considered + the justification for the chosen one; no silent shortcut (every tradeoff documented).

### 6.32 `dev-workflow`
- **Role:** planner (entry point — the "master loop" that sequences and triggers the rest of the skills).
- **description:** Drives the entire development cycle per vertical slice as the master loop, routing each task to the right sub-skill and never running a speed pattern without the guardrail that anchors it. Use at the start of any feature or step; it's the first skill to load, even if the user only describes the task and doesn't ask for a "workflow".
- **When to Use:** when starting any feature/step; it's the first skill to load.
- **Procedure:** first **route by the task that arrived** (load only the relevant entry skill, on demand — not all of them): vague idea → `discovery-and-definition-of-ready`; new feature/change → `spec-driven-development` (+`solution-design`); implementing → `orchestrator-executor`/`test-driven-development`; something broke → `systematic-debugging`; slowness/regression → `performance-optimization`; API/contract change → `api-and-interface-design`; unverified assumption → `doubt-driven-development`; confusing code → `code-simplification`; architecture decision → `documentation-and-adrs`; commit/branch → `git-workflow-and-versioning`; going to production → `safe-rollout`/`safe-migrations`; incident → `incident-response`. Then drive the cycle **per step (vertical slice)**, triggering each phase's sub-skill:
  1. **Intake** → `discovery-and-definition-of-ready` (discovery + DoR).
  2. **Context** → `context-files-bootstrap` (5 layers).
  3. **Cadence** → `clean-session-cadence` (clean sessions, plan as an artifact).
  4. **Build** → `solution-design` (choose the approach, not the first one) + `spec-driven-development` + `orchestrator-executor` + `standard-change-prompt` + `test-driven-development` + `api-and-interface-design` (contracts) + `doubt-driven-development` (verify assumptions) + `code-simplification` (simplify without breaking); `systematic-debugging` when it breaks.
  5. **Review** → `code-review-gate` + `security-review-gate` (Critical and Important block).
  6. **Exit** → `definition-of-done` (before the PR).
  7. **Lock** → `deterministic-gates` (hooks + CI).
  8. **Protect** → `agent-security` (vet-before-running, supply chain).
  9. **Measure** → `workflow-evals`.
  — **Production (day-2):** `production-observability`, `safe-rollout`, `safe-migrations`, `resilience-and-error-handling`, `incident-response`.
  — **Cross-cutting levers:** `subagent-context-hygiene`, `cost-dials`, `parallel-orchestration`/`parallel-worktrees`, `self-learning-memory`, `external-tools-and-mcp`.
- **Pitfalls:** skipping phases; treating it as one linear pass instead of per fine-grained step; not loading the sub-skills; running a speed pattern without the guardrail that anchors it; treating the phase order as a fixed route instead of routing by task type; loading all skills instead of just the relevant one.
- **Verification:** each step passed through its gate; clean intake (DoR) → clean exit (DoD + deterministic gates); no speed pattern without the corresponding guardrail.

### 6.33 `skill-authoring`
- **Role:** planner + executor.
- **description:** Creates, reviews, and packages skills (`SKILL.md`) grounded in current sources and built for triggering — so the description fires when it should and the body stays lean and least-privilege. Use whenever you're writing a new skill or improving an existing one, even if the request is just "document this process" and no one mentions a "skill".
- **When to Use:** when authoring/editing any skill, or when generating the skill package.
- **Procedure:** 1) capture the intent (what the skill enables, when it triggers, output format); 2) **research and ground** — for skills that touch a lib/framework/tool, pull the current official doc via **context7**; research the **web** for current best practices, authoritative standards (e.g., OWASP) and the real common errors (for the Pitfalls); look at similar skills (agentskills.io) to align convention; adversarially verify whatever is load-bearing and **cite the source or say you don't know (mark as uncertain)**; the version-specific content goes in `references/` (updatable); 3) write the `SKILL.md` — frontmatter (`name` ≤64 lowercase/hyphens = folder name; `description` in **3rd person** ≤1024, **slightly *pushy* trigger** carrying the "when to use"; minimal **`allowed-tools`** = least-privilege; optional `license`/`metadata`) + body (When to Use / Procedure / Pitfalls / Verification), imperative, with examples, the why, an **anti-shortcut table** (temptation → why it fails → what to do) and **objective exit criteria**; 4) package `scripts/`/`references/`/`assets/` when there's repeated work or large docs; keep the body lean (progressive disclosure); 5) **validate:** run 2–3 real prompts (quality) and **optimize the `description` in a triggering eval loop** (cases that should and shouldn't fire); 6) version it and keep it tool-agnostic; **match the form to the failure** (skips-a-rule → prohibition table; wrong-shaped output → positive recipe, not prohibition; omits-element → REQUIRED slot); the `description` states **what + when** but **does not summarize the procedure** (a summarizing description becomes a shortcut the agent takes); respect spec limits (`name` `[a-z0-9-]` no `--`, closed frontmatter key-set, space-separated `allowed-tools`, ~100/<5000 tokens); validate with a **no-skill control** (variance is a metric).
- **Pitfalls:** a `description` that only says "what it does" (under-triggering); a giant `SKILL.md` instead of progressive disclosure; rewriting the same helper instead of bundling a script; rigid `MUST`/`ALWAYS` without explaining the why; publishing without testing the trigger; frontmatter without `allowed-tools` (too broad a permission); a skill with no anti-shortcut table or exit criteria → the agent rationalizes the shortcut.
- **Verification:** the `description` fires in the right cases and does **not** fire on near-misses; the `SKILL.md` is lean with pointers; repeated resources became a script; the skill was tested on real prompts; load-bearing claims were grounded (context7/web), not from memory; the frontmatter declares minimal `allowed-tools`; authoring is locked in a **CI lint** (valid frontmatter, `name`=folder, `description` ≤1024, required sections present, cross-refs resolve) — convention as a gate, not a reminder.

### 6.34 `code-simplification`
- **Role:** reviewer + executor.
- **description:** Removes accidental complexity without changing behavior — disciplined simplification, not blind deletion. Use whenever code gets hard to follow, or before stacking more onto a confusing base — even without an explicit "refactor" request.
- **When to Use:** when touching code that grew/tangled; before stacking features on a confusing base.
- **Procedure:** 1) understand why each part exists (Chesterton's Fence) before removing; 2) apply YAGNI — cut what has no real use; 3) consolidate duplication, clarify names/flows; 4) preserve behavior (tests green before and after); 5) small, isolated commit.
- **Pitfalls:** removing code whose reason you don't understand (silent break); mixing "refactor" with behavior change; simplifying without a test net.
- **Verification:** identical behavior (tests green); lower complexity; nothing removed blindly whose reason was unknown.

### 6.35 `api-and-interface-design`
- **Role:** planner + executor.
- **description:** Designs contracts and interfaces for whoever will depend on them, so they stay stable and safe to evolve. Use whenever you create or change an API, contract, public schema, or module interface — even if it seems internal and "no one else uses it".
- **When to Use:** when designing/changing APIs, contracts, schemas, module interfaces.
- **Procedure:** 1) define the contract (inputs/outputs/errors) before implementation; 2) assume Hyrum's Law — minimize the observable surface; 3) prefer additive changes + versioning; 4) document guarantees and deprecations (with a removal trigger); 5) cover the contract with tests.
- **Pitfalls:** leaking internal details into the surface (they become dependencies via Hyrum's Law); breaking change with no version/deprecation; contract with no test.
- **Verification:** explicit, tested contract; backward-compatible or versioned changes; minimal observable surface.

### 6.36 `doubt-driven-development`
- **Role:** executor + reviewer.
- **description:** Treats its own confidence as suspect, verifying assumptions before building on them instead of trusting them. Use whenever a decision rests on an unverified assumption ("I think this function does X", "it's probably configured this way") — even (especially) when it seems obvious.
- **When to Use:** when you notice an unverified assumption holding up a decision.
- **Procedure:** 1) list the assumptions the task takes for granted; 2) verify each load-bearing one (read the source/doc, run a quick test); 3) whatever can't be verified, mark as uncertain and ask/research (see no-fabrication / tenet 19); 4) only then build on what's confirmed.
- **Pitfalls:** stacking code on an unchecked assumption; mistaking familiarity for verification; proceeding with "it should work".
- **Verification:** no load-bearing assumption was left unverified or unmarked as uncertain.

### 6.37 `performance-optimization`
- **Role:** executor + reviewer.
- **description:** Optimizes performance with method — measured against real metrics and protected by a CI budget, instead of guessing where the bottleneck is. Use whenever there's perceived slowness, a latency or bundle-size regression, or before shipping something performance-sensitive — even without an explicit "optimize" goal.
- **When to Use:** perceived slowness, latency/bundle regression, or before shipping something performance-sensitive.
- **Procedure:** 1) **measure** with real data (Core Web Vitals — LCP ≤2.5s, INP ≤200ms, CLS ≤0.1; API p95; bundle size) before touching anything; 2) **identify** the real bottleneck via profile/trace, not the suspect; 3) **fix** the cause; 4) **verify** the number improved (before/after); 5) **guard** with a performance budget in CI (e.g., initial JS <200KB gz, p95 <200ms, Lighthouse ≥90) so it can't regress.
- **Pitfalls:** optimizing without measuring (guesswork); micro-optimizing what isn't the bottleneck; improving locally and regressing in prod; not gating the budget in CI (stays advisory).
- **Verification:** the target number improved with evidence; the performance budget is locked in CI; no regression on key metrics.

### 6.38 `documentation-and-adrs`
- **Role:** planner + executor.
- **description:** Captures architectural decisions and the "why" behind them — not the "what" the code already shows — as durable, versioned records. Use whenever you make an architecture decision, choose between alternatives with a tradeoff, or reverse an earlier decision — even without an explicit "document this" request.
- **When to Use:** when deciding architecture, choosing between alternatives, or superseding an earlier decision.
- **Procedure:** 1) record it in a short **ADR**: Status, Context (forces), Decision, **Rejected alternatives (with why)**, Consequences; 2) document the **why**, not the what (the code already shows the what); 3) version the ADR alongside the code; 4) when you change your mind, **don't delete** — mark the old one SUPERSEDED and link the new; 5) keep README and changelog coherent.
- **Pitfalls:** documenting the "what" (redundant with code); deleting old decisions instead of marking them SUPERSEDED; an ADR with no rejected alternatives (loses the learning).
- **Verification:** the decision has an ADR with alternatives and consequences; the why is explicit; superseded decisions are linked, not deleted.

### 6.39 `git-workflow-and-versioning`
- **Role:** executor.
- **description:** Treats git history as an engineering tool — reversible, traceable, and readable — rather than a dump of changes. Use whenever you commit, branch, or investigate when and where something broke — even on small changes.
- **When to Use:** when committing/branching, or hunting when/where a regression landed.
- **Procedure:** 1) **atomic commits** — each commit is a coherent, revertible save-point (don't mix refactor with feature); 2) **trunk-based** — short branches, integrate early, avoid long divergence; 3) the message explains the **why** in **Conventional Commits** (`type(scope): description` — feat/fix/docs/refactor/chore…; `!` or a `BREAKING CHANGE:` footer for breaks), which enables automatic semver/changelog, + a change summary ("what I did **not** touch, intentionally"); 4) to hunt a regression, use **git-bisect** (binary search over history); 5) tags/semantic versioning for releases.
- **Pitfalls:** a giant commit mixing several changes (effectively unrevertible); a long-lived divergent branch; a message that just restates the diff; eyeballing a regression instead of bisecting; a message outside Conventional Commits (no `type:`), breaking automatic semver/changelog.
- **Verification:** each commit is atomic and revertible; the message says why; branches are short; regressions are located by bisect; messages follow Conventional Commits.

### 6.40 `receiving-code-review`
- **Role:** executor + reviewer.
- **description:** Receives review feedback with technical rigor, not flattery or automatic acceptance. Use whenever you receive code-review or security-review feedback, automated or human — even when you agree at first glance.
- **When to Use:** when receiving review feedback (human or agent).
- **Procedure:** 1) **no flattery** — no "thanks/you're right"; state the fix; 2) treat each finding as a **rebuttable suggestion**: is it correct for THIS codebase? does it break something existing? was there a reason it's this way? do you have full context?; 3) **implement the valid ones — Critical AND Important** (Important is not "later"); 4) **rebut the rest with evidence**, not opinion; 5) ambiguous → **stop and ask**, don't half-implement.
- **Pitfalls:** performative agreement ("thanks/great point"); accepting every finding without judging; **deferring Important items**; rebutting with opinion instead of proof; half-implementing when ambiguous.
- **Verification:** each Critical and Important was **implemented** or **rebutted with evidence**; nothing performatively accepted or silently dropped.

**Additional candidates (second level):** `threat-modeling` (planner, design-time), `data-privacy-and-secrets` (executor), `test-strategy` (executor/reviewer — the pyramid, contract tests), `reproducible-environments` (executor), `human-in-the-loop-gates` (operator — human approval on irreversible actions), `api-contracts-and-versioning` (executor/reviewer).

---

## 7. How this reference becomes the skills
Each §6 entry becomes a `<slug>/SKILL.md` folder (frontmatter `name`+`description` + a body with the 4 sections). Keep it tool-agnostic; concrete examples flagged as adaptable.

**Suggested v1 — discipline core (the guardrails first):** `spec-driven-development`, `test-driven-development`, `definition-of-ready` (from 6.1), `definition-of-done`, `code-review-gate`, `security-review-gate`, `agent-security`, `standard-change-prompt`, `subagent-context-hygiene`, `orchestrator-executor`.

**Suggested v1 — speed core (the accelerators those guardrails unlock):** `parallel-orchestration`, `parallel-worktrees`, `e2e-as-final-gate`, and `cost-dials` — they're the highest-leverage ones and each already comes anchored by a guardrail from the discipline core (worktrees + E2E anchor the parallelism; the cost split only pays off with the verifiable check of `orchestrator-executor`). `self-learning-memory`, `external-tools-and-mcp`, `design-as-code`, `ac-traceability-pipeline`, and `scheduled-autonomous-agents` enter in sequence.

General order: start with the guardrails, then wire up the accelerators — **never release a speed pattern without the guardrail that makes it safe** (that's the §0 fusion). The rest enters in sequence. The `dev-workflow` skill (6.32) is the **entry point** of the package: it sequences the phases above and triggers the rest — an agent loads it first.
