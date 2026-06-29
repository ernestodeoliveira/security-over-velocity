---
name: incident-response
description: "Use when production is actively broken or degrading — an alert firing, error rates climbing, a customer-visible outage, or the user just says it 'went down', 'is on fire', or 'broke in prod' — and the job is to drive the response, not to write more code. It carries the incident from detection through a single commander, mitigation-first (roll back, flag off, or reroute to stop the bleeding before the root cause is known), steady status updates, and a blameless postmortem whose owned action items return to the backlog and the durable memory so it can't recur. Reaching for the rollback or flag here is mitigation; designing that flag and canary up front is safe-rollout, instrumenting the alerts that surface this is production-observability, and the unhurried root-cause hunt afterward is systematic-debugging."
allowed-tools: Read Bash Write
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this the moment production is actively broken or degrading — an alert firing, error rates
climbing, a customer-visible outage, or someone saying it "went down", "is on fire", or "broke in
prod". The job here is to *run the response*, not to keep coding. The discipline I hold is one
counter-intuitive rule above all: **mitigate first, diagnose later.** Users want the errors to stop,
not an explanation, and the time-to-mitigate clock is the one that matters during the event.

The trap is the engineer's instinct to find the root cause while the service is still down — every
minute spent diagnosing is a minute users keep failing. So I stop the bleeding with the bluntest
available lever (roll back the recent release, flip the flag off, reroute traffic), *then* investigate
in the calm afterward. I also put exactly one person in command so responders don't step on each other,
and I keep stakeholders informed on a steady cadence even before I know the cause.

The roles, the declaration criteria, the blameless-postmortem discipline, and the metric definitions
(time-to-mitigate vs. the ambiguous "MTTR") are grounded in `references/incident-response-method.md`,
with a copyable record in `assets/postmortem-template.md`. The one artifact I author here is that
postmortem record — the single write capability this skill carries beyond an operator's read-and-run;
the lesson it yields is persisted by `[[self-learning-memory]]`. Three boundaries: designing the flag
and canary that make rollback *possible* is `[[safe-rollout]]` (rollback here is a mitigation, not a
planned release); instrumenting the alerts that detect this is `[[production-observability]]`; and the
unhurried root-cause hunt afterward is `[[systematic-debugging]]`.

## Procedure

1. **Detect from an alert or SLO burn, and declare an incident when it qualifies.** Treat it as a
   managed incident if a second team is needed, the impact is customer-visible, or it stays unsolved
   after concentrated effort (the time bar is a team convention, not a standard). *Why:* an explicit
   declaration pulls in the right people and a single owner before the response sprawls into a dozen
   uncoordinated responders.
2. **Put one person in command.** Name an incident commander who holds the high-level state and, until
   they delegate, holds every role; the one person modifying the system is the operations lead. *Why:*
   a single coordinator with one hand on the controls stops responders from making conflicting changes
   that deepen the outage.
3. **Mitigate first — restore service before hunting the cause.** Roll back the recent release, flip
   the flag off, or reroute traffic to stop the impact, then diagnose afterward. *Why:* the ability to
   mitigate before the cause is understood is what keeps time-to-mitigate short; diagnosing while the
   service is down just prolongs the harm.
4. **Communicate status on a steady cadence.** Have a communications lead post periodic updates to
   stakeholders and users, even before the cause is known. *Why:* silence during an outage erodes
   trust faster than the outage itself, and a known cadence frees the responders to actually work the
   problem.
5. **Run a blameless postmortem that produces owned actions.** Afterward, write up impact, timeline,
   trigger, contributing causes, and what went well, badly, and lucky — naming systems and processes,
   never individuals — and give every corrective action an owner and a tracking ticket. *Why:* blaming
   people drives the truth underground so the failure recurs, and a postmortem whose actions have no
   owner is indistinguishable from no postmortem.
6. **Route the lessons back so the same incident can't return unseen.** Send the corrective actions
   into the backlog and the durable memory the next session reads. *Why:* a lesson that never becomes
   a change is a postmortem that wasted everyone's time — the loop only closes when the fix lands.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Let me find the root cause first." | Diagnosing while the service is down lengthens customer impact; users want it to stop, not an explanation. | Mitigate first (roll back / flag off / reroute), diagnose in the calm afterward (step 3). |
| "Everyone jump in and fix it." | Multiple people changing the system at once collide and deepen the outage. | One incident commander; the ops lead is the only one modifying the system (step 2). |
| "We'll write the postmortem if it was bad enough." | Undeclared, unreviewed incidents teach nothing and recur. | Define declaration + postmortem triggers in advance; write it up blamelessly (steps 1, 5). |
| "Name who caused it so it doesn't happen again." | Blame drives future incidents underground; you can't fix people, only systems and processes. | Keep the postmortem blameless — fix the system/process gap (step 5). |
| "Our MTTR was 20 minutes." | "MTTR" is ambiguous (respond/repair/recover/resolve); a bare number is meaningless. | Report time-to-mitigate explicitly, distinct from time-to-resolve (references). |
| "Postmortem's written — done." | Action items with no owner are never completed; the loop stays open and it recurs. | Give every action an owner + ticket and route it into the backlog/memory (steps 5–6). |

## Pitfalls

- **Diagnosing before mitigating** — hunting the root cause while the service is down prolongs the
  impact; restore first, root-cause after.
- **No single commander** — multiple responders acting on the system at once collide; the ops lead
  should be the only party modifying it during the incident.
- **Treating severity tiers as a universal standard** — SEV1/2/3 boundaries are organization-specific
  and should be metric-driven (e.g. % of users affected), not copied verbatim from another company.
- **Ambiguous metrics** — reporting a bare "MTTR" without saying which "R", or conflating
  time-to-mitigate with time-to-resolve, makes the numbers non-comparable and hides whether you
  actually stop the bleeding quickly.
- **Blameful postmortems** — naming an individual drives honesty underground; focus on the
  system/process gap that allowed the failure.
- **Actions without owners** — corrective items with no owner and no ticket are never done; a
  postmortem without follow-up equals no postmortem.
- **Skipping communication** — going quiet during the incident; stakeholders need periodic updates
  from a designated comms lead even before the cause is known.
- **Open loop** — letting the postmortem be the end; the lessons must feed back into the backlog and
  durable memory, or the same incident returns.

## Verification (exit gate — do not advance until these pass)

- [ ] Service was restored by mitigation (rollback / flag off / reroute) **before** root-cause
      analysis began; time-to-mitigate is recorded.
- [ ] A single incident commander was in charge, with one operations lead modifying the system.
- [ ] Stakeholders received status updates on a steady cadence during the incident.
- [ ] A blameless postmortem exists — impact, timeline, trigger, contributing causes, what went
      well/badly/lucky — naming systems and processes, not individuals.
- [ ] Every corrective action has an owner and a tracking ticket, and is routed into the backlog and
      durable memory so the incident can't recur unseen.
