---
name: production-observability
description: "Use when any code is heading to production — a new service, an endpoint, a job, or a change to one — even when nobody asked for monitoring, because the time to make a system answerable is before it breaks, not during the outage. It makes a service able to answer 'is it healthy?' and 'where did it break?' without reading the source: structured logs correlated by a request id, the signals that reflect real user pain (the four golden signals, with RED for request-driven services and USE for resources), bounded metric labels, trace context carried across boundaries, and alerts that page on a user-facing symptom and an SLO budget rather than a raw cause. Making a system observable up front is this skill; reacting to an alert that already fired is incident-response, making something measurably faster is performance-optimization, and handling the failure in code is resilience-and-error-handling."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor+operator
  version: 0.1.0
---

## When to Use

I reach for this whenever code is going to production — a new service or endpoint, a background
job, or a change to something already live. I don't wait for a ticket that says "add monitoring":
the moment to make a system answerable is *before* it breaks, because during an outage I won't have
the calm or the access to add the instrumentation I wish I'd had. The bar I hold every service to is
simple — at 3am, can an on-call responder answer "is it healthy?" and "where did it break?" *without
opening the code*. If not, it isn't done.

The failure mode I'm guarding against is instrumentation-as-decoration: a flood of logs nobody can
correlate, a wall of dashboards full of vanity counts, and alerts that page on a high CPU number no
user ever felt. So I instrument to answer real questions, track the signals that reflect user pain,
and keep alerts tied to a user-facing symptom and a reliability target.

The named methods I lean on — the **four golden signals**, the **RED** method for request-driven
services, the **USE** method for resources, the high-cardinality label rule, symptom-based alerting,
SLOs and error budgets, and W3C Trace Context for correlation — and the example burn-rate numbers
are grounded with their sources in `references/observability-signals.md`, so a tooling or threshold
change is a reference edit, not a body rewrite. Three boundaries: *reacting* to an alert that already
fired is `[[incident-response]]`; making something measurably faster is `[[performance-optimization]]`;
and the in-code handling of a failure is `[[resilience-and-error-handling]]`. This skill is what makes
all three observable in the first place.

## Procedure

1. **Write the on-call questions first, then instrument to answer them.** Before adding a single
   metric, list the two-to-four questions a responder must answer mid-incident — "is it healthy?",
   "where did it break?", "who is affected?" — and treat that list as a calibration set, not a
   measured standard. *Why:* instrumentation chosen to answer a real question stays lean and gets
   read; instrumentation added "to be safe" becomes noise that buries the signal when it matters.
2. **Emit structured, correlatable logs stamped with a request/trace id.** Log machine-parseable
   fields rather than free text, and put the id generated at the entry boundary on every line. *Why:*
   without a correlation id you cannot pivot from a metric spike or a trace span to the exact log
   lines that explain it, and an uncorrelated log is archaeology, not observability.
3. **Track the signals that reflect user pain, not vanity counts.** Cover the four golden signals —
   latency (as a distribution, separating success from failure, not an average), traffic, errors,
   saturation — using RED (rate, errors, duration) for request-driven services and USE (utilization,
   saturation, errors) for resources. *Why:* the average hides the slow tail where users actually
   suffer, and these named sets are the minimum that reflects real health instead of activity.
4. **Keep metric labels bounded — never a userID, raw URL, or raw error string.** Push
   high-cardinality detail onto trace spans instead of metric dimensions. *Why:* every distinct label
   combination is a separate time series, so an unbounded label explodes storage and slows every
   query — a real, measured cost, not a style preference.
5. **Propagate trace context across every service boundary.** Forward the trace id at each hop (the
   W3C Trace Context headers are the interoperable default) so one request stays one trace. *Why:*
   dropping the header at a boundary fragments a single logical request into disconnected traces and
   hides exactly where the latency or the error actually originated.
6. **Alert on a user-facing symptom, gated on an SLO and its error budget; test-fire each alert.**
   Page on "users are failing" — an SLO burn — not on "CPU is high"; keep cause metrics as debugging
   aids, fire each alert once to prove it works, and link it to a runbook. *Why:* symptom alerts catch
   real harm and stay quiet otherwise, while cause alerts page at 3am for things no user noticed and
   train responders to ignore the pager.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Log everything — we'll grep it later." | Unstructured, uncorrelated logs can't be pivoted from a metric or trace; volume buries the one line that matters. | Emit structured logs with a request/trace id, chosen to answer the on-call questions (steps 1–2). |
| "Alert when CPU or memory is high." | That's a cause, not a symptom; it pages for load no user felt and misses real user-facing failure. | Alert on a user-facing symptom gated on an SLO budget; keep cause metrics for debugging (step 6). |
| "Label the metric by userID so we can slice per user." | Each unique label value is a new time series; unbounded labels cause a cardinality explosion that degrades the backend. | Keep labels bounded; put per-user detail on trace spans, not metric labels (step 4). |
| "Report average latency — it looks fine." | The mean hides the slow tail and lumps failed requests in with successful ones, exactly where pain hides. | Track latency as a distribution (p95/p99), success separated from failure (step 3). |
| "Copy the published burn-rate numbers (14.4×, 1h/5m) — those are the standard." | Those are a worked example for a 99.9% SLO, explicitly starting parameters to tune, not an industry constant. | Set the SLO and burn-rate windows from your own budget; treat the published numbers as a starting point (step 6, references). |
| "It'll be obvious where it broke." | Without propagated trace context a request fragments into disconnected traces and the broken hop is invisible. | Propagate the trace id across every boundary so the request stays one trace (step 5). |

## Pitfalls

- **Alerting on causes, not symptoms** — paging on CPU, memory, or a pod restart produces noise and
  misses real user impact; page on the user-facing symptom and keep cause signals as debugging aids.
- **Cardinality explosion** — putting userID, email, session token, raw URL, raw error message, or a
  commit SHA into a metric label; each combination is a new series. High-cardinality dimensions belong
  on trace spans.
- **Confusing the three methods** — RED is request/service-scoped, USE is resource/infrastructure-
  scoped, and the four golden signals are the user-facing superset. Applying USE to a stateless
  service or RED to a disk misframes the metrics.
- **Treating example thresholds as standards** — the burn-rate multipliers and windows, the 99.9%→
  ~43-min/30-day arithmetic, the short-window-is-1/12-the-long guideline: all are starting points to
  calibrate per service, not fixed industry numbers (see references).
- **Broken trace propagation** — a hop that doesn't forward the trace headers (a queue, a worker, a
  service that re-originates requests) splits one logical request into pieces and hides the slow hop.
- **Conflating SLA, SLO, and SLI** — the SLA is an external contractual commitment, the SLO an
  internal reliability target, the SLI the measured indicator; alerting and error-budget policy key
  off the SLO, not the SLA.

## Verification (exit gate — do not advance until these pass)

- [ ] An on-call responder can answer "is it healthy?" and "where did it break?" without opening the
      source, for this service.
- [ ] Logs are structured and carry a request/trace id that correlates them to metrics and traces.
- [ ] The golden signals (or RED for requests / USE for resources) are tracked, with latency as a
      distribution that separates success from failure — no unbounded metric labels.
- [ ] Trace context propagates across every service boundary the request crosses.
- [ ] At least one alert fires on a user-facing symptom (an SLO burn), has been test-fired once, and
      links to a runbook — no page is wired to a bare cause metric.
