# Observability signals, alerting & tracing — grounding & sources

Version-specific facts and the named methods kept out of the body so a tooling or threshold change is
a reference edit. All values verified current as of 2026-06-24. The body names only the neutral
patterns; the people/projects that authored them are cited here for provenance.

## The signal methods (named patterns)

| Method | Scope | The signals |
|---|---|---|
| **Four golden signals** | a user-facing service (superset) | latency (success and failure measured separately), traffic, errors, saturation |
| **RED** | request-driven services | Rate, Errors, Duration (latency distribution) |
| **USE** | each infrastructure resource (CPU, memory, disk, network) | Utilization, Saturation, Errors |

- Four golden signals — "Monitoring Distributed Systems", Google SRE Book ch.6:
  https://sre.google/sre-book/monitoring-distributed-systems/ (retrieved 2026-06-24; stable since 2016)
- RED method — Grafana Labs, "The RED Method: how to instrument your services" (originated by Tom
  Wilkie, 2015): https://grafana.com/blog/the-red-method-how-to-instrument-your-services/ (retrieved 2026-06-24)
- USE method — Brendan Gregg, "The USE Method" (2012):
  https://www.brendangregg.com/usemethod.html (retrieved 2026-06-24)

RED is request-scoped, USE is resource-scoped, the golden signals are the user-facing superset — they
complement rather than compete. Latency should be a distribution (track the tail, p95/p99), with
successful and failed request latency separated.

## Symptom-based alerting (named pattern)

Page on user-facing symptoms (a problem already causing real impact) rather than internal causes;
keep cause-oriented signals as debugging aids. Source: Google SRE Book ch.6 (same URL as above),
retrieved 2026-06-24.

## SLO and error budget (named pattern + the 1−SLO definition)

- An **SLO** is an internal reliability target; the **error budget = 100% − SLO** is the allowed
  unreliability over a window before reliability work takes priority over features.
- Source: "Implementing SLOs", Google SRE Workbook:
  https://sre.google/workbook/implementing-slos/ (retrieved 2026-06-24; defines the budget as 100% minus the SLO)
- **SLA ≠ SLO ≠ SLI**: the SLA is an external/contractual commitment with penalties; the SLO is the
  internal target; the SLI is the measured indicator. Alerting keys off the SLO.

### Error-budget arithmetic — an example, NOT a prescribed standard

A 99.9% availability SLO leaves a 0.1% budget; over a 30-day (~43,200-minute) window that is
(1 − 0.999) × 43,200 ≈ **43 minutes** of allowed downtime, shrinking ~10× per added nine (99.99% ≈ 4
min). **Calibration heuristic, not a measured threshold:** the 43-min figure is derived arithmetic,
not a quote from the SRE Workbook (which illustrates budgets with an errors-per-requests example), and
99.9% is illustrative — pick the SLO your users actually need.

### Burn-rate alerting numbers — example starting parameters, NOT a standard

The Google SRE Workbook's worked example for a **99.9% SLO** (multiwindow multi-burn-rate):

| Tier | Burn rate | Long / short window | Budget consumed |
|---|---|---|---|
| Page | 14.4× | 1h / 5m | ~2% |
| Page | 6× | 6h / 30m | ~5% |
| Ticket | 1× | 3d / 6h | ~10% |

Both a long and a short window must be over threshold (the Workbook's stated guideline is the short
window ≈ 1/12 the long). Source: "Alerting on SLOs", Google SRE Workbook, Table 5-8:
https://sre.google/workbook/alerting-on-slos/ (retrieved 2026-06-24). **Calibration heuristic, not a
measured threshold:** the multipliers and windows are Google's recommended *starting* parameters for a
99.9% SLO, to tune per service — not industry constants.

## High-cardinality label rule (measured standard)

Never use unbounded values — user IDs, emails, raw URLs, raw error messages — as metric labels;
every distinct combination is a new time series, which explodes storage and query cost. High-
cardinality dimensions belong on trace spans, not metric labels.
- Source: Prometheus docs, "Metric and label naming":
  https://prometheus.io/docs/practices/naming/ (retrieved 2026-06-24; docs say plainly not to store
  high-cardinality dimensions such as user IDs or email addresses in labels)

## Trace context propagation (standard + named pattern)

- **W3C Trace Context** defines the `traceparent` (version, trace-id, parent-id, trace-flags) and
  `tracestate` HTTP headers that carry trace context across service boundaries. The trace-id is a
  16-byte / 32-hex globally-unique value (all-zero is invalid).
  - Source: W3C Recommendation, "Trace Context": https://www.w3.org/TR/trace-context/ (Level 1 REC,
    2020-02-06, editorially updated 2021-11-23; current stable Recommendation as of 2026-06-24. Level 2,
    adding a random-trace-id flag, is at Candidate Recommendation — Level 1 remains the deployed baseline.)
- Context propagation across services follows one request by carrying the shared trace id (with
  per-operation span ids) in transport headers; each service emits spans at its boundaries.
  - Source: OpenTelemetry docs, "Context propagation":
    https://opentelemetry.io/docs/concepts/context-propagation/ (retrieved 2026-06-24; the default
    propagator uses W3C Trace Context)

## Provenance note

Person/project attributions (Google SRE, Tom Wilkie, Brendan Gregg, the Prometheus project, the W3C
Distributed Tracing WG, OpenTelemetry/CNCF) are cited here only. The body uses the neutral, widely
adopted terms — "four golden signals", "RED", "USE", "error budget", "burn rate", "W3C Trace Context"
— which are standard industry vocabulary, not proprietary coinages.
