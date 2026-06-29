---
name: scheduled-autonomous-agents
description: "Use when the ceiling on output becomes 'one person in front of one session at a time', or there's recurring work that shouldn't depend on someone remembering to start it — even without an 'automate this' request. It runs the agent fleet unattended on a single observable dashboard, fired by schedule, issue, or webhook rather than by a person typing, with autonomy earned through isolation, budget caps, controlled egress, and a kill switch. It owns the cost-and-safety side of unattended operation; for the quality side use workflow-evals, and for per-connector vetting and the egress rules use agent-security."
allowed-tools: Read Bash
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this when the bottleneck stops being the agent's capability and becomes *me* — the ceiling is
"one person can drive one session at a time," or there's recurring work (a nightly sweep, a triage on every
new issue) that only happens if someone remembers to kick it off. The move is to take the human off the
per-step critical path so runs fire on their own and a person is pulled in only where judgment is actually
required. I do this even when nobody said "automate it" — the recurring, attention-dependent work is the
signal.

But taking the human out of the loop removes the last-line filter on everything that can go wrong unattended,
so the controls a person would have provided have to be made mechanical. An unattended run that loops or
gets hijacked compounds with no one watching until something stops it; an agent with no human to sanity-check
its outbound traffic can externalize secrets or context to anywhere it's told. So autonomy is *earned*: it
comes with isolation, a budget, controlled egress, and a kill switch — never as a default.

This skill owns the cost-and-safety axis of unattended operation, and it composes with two siblings rather
than duplicating them. The quality axis — is the agent's output actually good — is `[[workflow-evals]]`;
an agent can stay under budget and still be wrong, or be right and overspend, so cost and quality are
orthogonal and both need watching. The per-connector vetting, the instruction-vs-data boundary, and the
least-disclosure egress rule are the canonical `[[agent-security]]` (running unattended is exactly where its
controlled-egress and isolation rules earn their keep), and the spend dials it leans on are `[[cost-dials]]`.
The named risks underneath — denial-of-wallet / unbounded consumption (cost), sensitive-information
disclosure (egress), excessive agency, and rogue agents (the kill-switch case) — and their threat IDs live
in `[[agent-security]]`'s threat list; I don't re-pin them here.

## Procedure

1. **Put the whole fleet on one dashboard, each in-flight run a card.** Show every running session with what
   it's doing, how long it's been going, and how much it has spent, in one place. *Why:* unattended runs are
   only as safe as they are observable; a single view lets a human triage in seconds and catch a runaway
   *in flight* — an aggregate-only cost report shows the problem after the run has already finished and
   posted its bill.
2. **Fire runs by schedule, issue, or webhook — and treat the trigger as untrusted input.** Drive runs from
   events (a cadence, a new issue, a webhook) instead of a human typing, and validate and scope what a
   trigger is allowed to start. *Why:* event-driven firing is what removes the "someone has to remember"
   dependency; but a trigger an attacker can influence (anyone who can open an issue or POST a webhook) is
   untrusted input that can start an autonomous run with attacker-chosen content, so the trigger path needs
   the same authentication, scoping, and input-validation discipline as a prompt. The concrete scheduler is
   an adaptable example.
3. **Attribute spend per project, model, and session, with a budget cap on each.** Track cost at that
   granularity and set a hard cap per session/project that stops the run when hit. *Why:* without
   attribution you can't tell which agent is burning budget, so an overrun is found late (by the bill)
   instead of early (by a per-session cap); a budget cap is the cost analogue of a sandbox — it bounds the
   worst-case spend the way isolation bounds the worst-case blast radius, so it's set before the run, not
   after. (The dials are `[[cost-dials]]`.)
4. **Run each agent isolated, with a hard timeout, a max-action ceiling, and a kill switch.** Give every
   autonomous run a disposable, network-restricted environment (sandbox / worktree / ephemeral VM), bound it
   with a timeout and a maximum number of actions/loops, and keep an out-of-band way to stop it and revoke
   its credentials. *Why:* isolation confines the damage of a wrong or hijacked run to something disposable
   rather than the host or shared workspace; the timeout and action ceiling stop the unattended-loop
   denial-of-wallet failure; and a kill switch is the only way to halt a misbehaving agent that no human is
   watching step by step.
5. **Control egress: default-deny outbound, a destination allowlist, and redaction.** Route the agent's
   outbound traffic through a chokepoint that denies by default and allows only approved destinations, and
   redact secrets/PII/context before anything leaves. *Why:* with no human to notice an anomalous outbound
   connection, a default-deny posture fails safe (an unanticipated destination is blocked, not allowed), and
   it's what stops a hijacked agent from exfiltrating data even when instructed to — but only if the allowed
   destinations aren't themselves open relays, and the telemetry pipeline doesn't quietly log the raw
   pre-redaction payload. This is the least-disclosure rule of `[[agent-security]]`, applied with no human in
   the loop.
6. **Reserve the human for judgment via narrow, real escalation.** Let the agent pause and ask a human only
   when a decision is genuinely outside its authorized scope, with a notification — not a constant stream,
   not never. *Why:* if it can't escalate it either blocks forever or guesses on judgment calls; if it asks
   too often, humans rubber-stamp — both defeat the "human only for judgment" model, so the escalation has to
   be narrow and the agent must actually halt and wait.

The concrete dashboard, scheduler, and sandbox are adaptable examples; the rule is **fire by event not by
memory, make every run observable, and earn autonomy with isolation, a budget, controlled egress, and a
kill switch**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Let it run unattended — it's a trusted agent." | No human watches a runaway loop, a hijack, or a leak; failure compounds until a mechanical control stops it. Autonomy without guardrails is the risk. | Earn autonomy with isolation + budget cap + controlled egress + kill switch before letting it run unattended (steps 3–5). |
| "One global spend cap on the account is enough." | A single runaway exhausts the shared budget, and you can't attribute or isolate the overrun until the bill arrives. | Attribute spend per project/model/session with a per-session/project cap that stops the run (step 3). |
| "A container is a fine sandbox for it." | Plain containers are insufficient for autonomous/generated code (escape, disk-fill, network exfiltration); they aren't a real boundary. | Use a disposable, network-restricted environment (stronger isolation / ephemeral VM) with timeout + action ceiling (step 4). |
| "Allowlist egress on the tools; the agent's own outbound is fine." | The exfiltration path is the agent's *outbound* traffic; skip redaction there and a hijacked agent leaks secrets/PII/context. | Default-deny the agent's outbound, allowlist destinations, and redact before anything leaves (step 5). |
| "Trust the webhook/issue that triggered the run." | A trigger an attacker can fire starts an autonomous run with attacker-chosen content — untrusted input. | Authenticate, scope, and validate the trigger like a prompt (step 2). |
| "Skip escalation — let it decide everything itself." | It guesses on judgment calls (or blocks forever); over-asking trains humans to rubber-stamp. | Narrow, real escalation: it pauses and asks only when truly out of scope, with a notification (step 6). |

## Pitfalls

- **Unguarded autonomy** — running a fleet with no isolation, budget, or kill switch; an unattended failure
  compounds with no one to catch it.
- **Account-level-only budgets** — one global cap instead of per-project/model/session, so a single runaway
  exhausts the shared budget and can't be attributed or isolated until the bill.
- **No loop/timeout guard** — no hard timeout or max-action ceiling, so a confused or injected agent loops on
  expensive calls (the unattended denial-of-wallet failure).
- **Weak isolation** — treating a plain container as a security boundary for autonomous/generated code.
- **Egress gaps** — allowlisting tools but not the agent's own outbound; allowlisting a destination that's an
  open relay; or a telemetry pipeline that logs the raw pre-redaction payload, undoing the redaction.
- **Untrusted triggers trusted** — accepting webhook/issue payloads as benign, letting an attacker start a
  run with chosen content.
- **Aggregate-only observability** — a dashboard that shows total cost but not in-flight per-session spend,
  so a runaway is invisible until it has finished.
- **Broken escalation** — no pause-and-ask path (it guesses or blocks), or too many asks (humans
  rubber-stamp).

## Verification (exit gate — do not advance until these pass)

- [ ] Every in-flight run is observable on one dashboard (task, elapsed time, accrued spend), so a runaway is catchable before it finishes.
- [ ] Runs fire by schedule/issue/webhook without a human typing, and the trigger path is authenticated, scoped, and validated as untrusted input.
- [ ] Spend is attributed per project/model/session, with a hard per-session/project budget cap that stops the run.
- [ ] Each run is isolated (disposable, network-restricted), bounded by a timeout + max-action ceiling, with a working kill switch and revocable credentials.
- [ ] Outbound is default-deny with a destination allowlist and pre-egress redaction; no allowed destination is an open relay and no raw payload is logged downstream.
- [ ] The human is reserved for judgment via a narrow escalation the agent actually pauses for.

See also: `[[agent-security]]` (the canonical isolation / least-privilege / controlled-egress gate and the
threat list this leans on), `[[cost-dials]]` (the spend dials behind the budget caps), and
`[[workflow-evals]]` (the quality axis that complements this cost-and-safety one).
