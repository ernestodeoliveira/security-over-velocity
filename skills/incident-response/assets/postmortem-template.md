# Postmortem — <short incident title>

A blameless record. Name **systems and processes, never individuals** — assume everyone acted in good
faith with the information they had. The goal is a fixed system, not a found culprit. Keep it to a page
or two. One incident per record.

- **Status:** Draft | In review | Final
- **Date of incident:** YYYY-MM-DD
- **Severity:** <your org's metric-driven tier — e.g. SEV2; define it, don't copy someone else's>
- **Incident commander:** <role>
- **Authors:** <roles>

## Impact

What users experienced and for how long: which functionality, how many users / what percentage, the
business effect. State **time-to-mitigate** (detection → impact stopped) and **time-to-resolve**
(→ root cause fixed) separately.

## Timeline

UTC timestamps, terse, factual. Include detection, declaration, each mitigation action, status
updates, and recovery.

| Time (UTC) | Event |
|---|---|
| HH:MM | Alert fired / incident detected |
| HH:MM | Incident declared; commander assigned |
| HH:MM | Mitigation applied (rollback / flag off / reroute) — impact stops |
| HH:MM | … |
| HH:MM | Root cause confirmed; full resolution |

## Trigger

The specific change or event that set the incident off (a deploy, a config change, a traffic spike, a
dependency failure).

## Contributing causes

The chain of conditions and gaps that let the trigger become an incident — written about the system and
the process. Go past the first cause: what made it possible, what let it through undetected, what made
it hard to mitigate.

## What went well / poorly / where we got lucky

- **Well:** what helped detection, mitigation, or coordination — keep doing it.
- **Poorly:** what slowed or worsened the response — a process/system gap to close.
- **Lucky:** what happened to save us this time but can't be relied on — turn it into something
  deliberate.

## Corrective action items

Every item has an **owner** and a **tracking ticket** — an action without both is unlikely to happen,
and a postmortem without follow-up is indistinguishable from no postmortem. Route these into the
backlog and durable team memory so the same incident can't recur unseen.

| Action | Owner (role) | Ticket | Type (prevent / detect / mitigate) |
|---|---|---|---|
| … | … | #… | … |

---

*Conventions:* blameless throughout; one incident per record; define what triggers a postmortem in
advance (user-visible downtime past a threshold, any data loss, an on-call intervention such as a
rollback, a monitoring miss). The contents above are a conventional template to adapt, not a rigid
checklist.
