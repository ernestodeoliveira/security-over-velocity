# Incident response & blameless postmortems — grounding & sources

The roles, doctrine, and metric definitions kept out of the body. Retrieved 2026-06-24 and confirmed
current as of 2026-06. The body uses neutral practice names; people/companies are cited here only.

## Mitigate first, diagnose later (named pattern)

Restoring service is the first priority during an active incident — roll back, flag-off, or reroute —
before investigating the root cause.
- Source: "Incident Response", Google SRE Workbook — verbatim: "first responders must prioritize
  mitigation above all else"; and "Having the ability to mitigate an outage before its cause is fully
  understood is crucial for running robust services":
  https://sre.google/workbook/incident-response/ (retrieved 2026-06-24)
- Rolling back a recent release is the canonical generic mitigation when an outage correlates with a
  deploy; pipelines may even auto-roll-back on a high-severity alarm before a human is paged (AWS
  Builders' Library, "Automating safe, hands-off deployments":
  https://aws.amazon.com/builders-library/automating-safe-hands-off-deployments/).

## Command roles (named pattern)

- **Incident Commander (IC):** one person who holds the high-level state, coordinates, delegates, and
  by default holds every role not yet delegated.
- **Operations Lead:** the *only* party modifying the system during the incident.
- **Communications Lead:** the public face issuing periodic status updates.
- **Planning Lead:** longer-term tasks, handoffs, tracking.
- **The three Cs:** Coordinate, Communicate, Control.
- Source: "Managing Incidents", Google SRE Book ch.14: https://sre.google/sre-book/managing-incidents/
  and the Workbook chapter above (retrieved 2026-06-24). The IC role derives from the emergency-services
  Incident Command System (ICS).

## Declaring an incident (criteria; the time bar is a heuristic)

Escalate to a managed incident if **any** hold: a second team is needed, the outage is customer-
visible, or it is unsolved after concentrated analysis. The "after about an hour" bar is Google's
**example** trigger, not an industry standard — set your own.
- Source: Google SRE Book ch.14 (same URL), retrieved 2026-06-24.

## Severity levels (organization-specific examples, NOT a standard)

SEV1 (critical/full outage) / SEV2 (major feature broken for a subset) / SEV3 (minor with a
workaround) is a near-universal *structure*, but the exact boundaries are defined per organization and
should be metric-driven (e.g. % of users affected).
- Source: PagerDuty Incident Response docs — states verbatim that its severity descriptions are generic
  examples and "you are encouraged to make your definitions very specific… metric driven":
  https://response.pagerduty.com/before/severity_levels/ (retrieved 2026-06-24). **Calibration
  heuristic, not a measured standard.**

## Blameless postmortem (named pattern)

A written post-incident record that identifies contributing causes **without indicting any
individual**, assuming everyone acted in good faith with the information they had, so fixes target
systems and processes.
- Source: "Postmortem Culture", Google SRE Book ch.15 — verbatim: "focus on identifying the
  contributing causes… without indicting any individual"; "You can't fix people, but you can fix
  systems and processes": https://sre.google/sre-book/postmortem-culture/ (retrieved 2026-06-24)
- Provenance (references only): popularized for software by John Allspaw / Etsy (2012), grounded in
  Sidney Dekker's "Just Culture" from aviation/healthcare safety, where punishing individuals makes
  people hide what happened: https://www.etsy.com/codeascraft/blameless-postmortems (retrieved 2026-06-24)

### Postmortem contents & follow-up

A conventional record captures **impact, timeline, trigger, root/contributing causes, what went well /
poorly / where you got lucky, and corrective action items.** Every action item needs **an owner and a
tracking number** — "a postmortem without subsequent action is indistinguishable from no postmortem"
(Google SRE Workbook, Postmortem Culture: https://sre.google/workbook/postmortem-culture/). Define
postmortem **triggers** in advance (user-visible downtime past a threshold, any data loss, on-call
intervention such as a rollback, a monitoring miss). The specific thresholds are org-defined; the
trigger *categories* are the durable practice. Present the contents as a conventional template, not a
rigid numbered checklist.

## Metrics (define which you mean)

- **MTTD** (Mean Time To Detect): time from incident start to identification.
- **Time-to-mitigate / MTTM:** time from detection until customer impact stops (service restored) —
  distinct from, and usually shorter than, time to fully resolve the root cause.
- **MTTR is ambiguous:** the "R" can mean respond, repair, recover, or resolve — always state which.
- Source: Atlassian "Incident management KPIs":
  https://www.atlassian.com/incident-management/kpis/common-metrics (retrieved 2026-06-24), corroborated
  by Splunk/FireHydrant.

## Error budgets (the link to reliability targets)

- **Error budget = 100% − SLO**; consumed as the service fails. **100% is not the right target** — it's
  unattainable and more reliability than users notice. An exhausted budget canonically **halts
  releases** while effort shifts to resilience (slowing/rolling back are subtler options).
- Source: "Embracing Risk", Google SRE Book ch.3: https://sre.google/sre-book/embracing-risk/ and
  "Error Budget Policy", SRE Workbook: https://sre.google/workbook/error-budget-policy/ (retrieved 2026-06-24)
