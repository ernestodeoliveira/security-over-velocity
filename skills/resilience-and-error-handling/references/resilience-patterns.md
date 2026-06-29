# Resilience & error-handling patterns — grounding & sources

The patterns and the example numbers kept out of the body. Retrieved 2026-06-24 and confirmed current
as of 2026-06. The body uses neutral pattern names; people/vendors are cited here only. **Every number
here is a tunable illustration, not a measured standard.**

## Timeouts (named pattern)

Set an explicit connect and read timeout on every call crossing a process/network boundary, so a stuck
dependency can't block the caller indefinitely.
- Source: AWS Builders' Library, "Timeouts, retries, and backoff with jitter":
  https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ (retrieved 2026-06-24)
- **Heuristic:** deriving a timeout from a high latency percentile (e.g. p99.9 to falsely time out
  ~0.1% of calls) is an *example* in that article, not a fixed rule.

## Retry: exponential backoff + jitter (named pattern)

On a transient failure, wait and increase the wait exponentially (with a cap), and **always add
jitter** (randomize the delay). Jitter exists because clients that fail together and back off to the
same instant re-create the contention — the **thundering herd / retry storm**; randomization breaks
that correlation.
- Source: AWS Architecture Blog, "Exponential Backoff And Jitter" (Full/Equal/Decorrelated variants):
  https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ (orig. 2015, updated 2023; retrieved 2026-06-24)
- Corroboration: Google SRE Book ch.22, "Addressing Cascading Failures" — states "Always use
  randomized exponential backoff when scheduling retries":
  https://sre.google/sre-book/addressing-cascading-failures/ (retrieved 2026-06-24)

## Retry only idempotent operations (named pattern + standard)

Only retry operations whose effect is the same once or many times; an operation with side effects is
not safe to retry unless made idempotent, because a timeout/failure does not prove the side effect
didn't already happen.
- An operation is **idempotent** if multiple identical requests have the same effect as one. Under
  **RFC 9110 (HTTP Semantics, June 2022) §9.2.2**, GET/HEAD/PUT/DELETE/OPTIONS/TRACE are idempotent and
  POST is not: https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods (retrieved 2026-06-24)
  - **Caveat:** PATCH is non-idempotent in general but is defined in **RFC 5789, not RFC 9110** — do
    not cite RFC 9110 as the source for PATCH's classification.
- Source for the retry guidance: AWS Builders' Library (same URL as Timeouts above) — "APIs with side
  effects aren't safe to retry unless they provide idempotency".

## Idempotency keys (named pattern; de-facto convention, NOT a ratified standard)

A client-supplied unique key on one logical operation lets the server detect a retry and replay the
original stored result instead of repeating the side effect — making an otherwise-unsafe operation
(e.g. a payment POST) safe to retry.
- **Currency:** the `Idempotency-Key` HTTP header is an **expired IETF Internet-Draft**
  (draft-ietf-httpapi-idempotency-key-header, latest -07 dated 2025-10-15, status "Expired & archived",
  intended RFC status "None") — implement the behavior but **do not claim RFC/standards backing**. It
  is a de-facto convention (Stripe, PayPal): https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ (retrieved 2026-06-24)

## Bound retries — per-request cap + retry budget (named pattern; numbers are heuristics)

Cap attempts per request and cap retries process-wide with a budget; when the budget is spent, fail
fast instead of adding load. Retries multiply down a call chain: a worked example is 3 retries × 5
layers ≈ **243× (3^5)** load on the deepest dependency — an illustration, not a constant. Google's
example budget of "60 retries per minute per process" is likewise an example to tune.
- Source: Google SRE Book ch.22, "Addressing Cascading Failures" (per-request cap + retry budget):
  https://sre.google/sre-book/addressing-cascading-failures/ (retrieved 2026-06-24)

## Circuit breaker (named pattern)

Wrap a call to a dependency; once failures cross a threshold the breaker trips **open** and fails fast
without attempting the call, then after a cooldown moves to **half-open** to let trial calls through —
success **closes** it, failure re-opens it.
- Source: Azure Architecture Center, "Circuit Breaker pattern" (vendor-neutral on attribution):
  https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker (retrieved 2026-06-24)
- Provenance (references only): introduced in *Release It!* by Michael Nygard; also written up by
  Martin Fowler. **Heuristic:** Fowler's sample uses a 5-failure trip threshold — an example value.

## Bulkhead (named pattern)

Isolate elements into separate resource pools (e.g. a dedicated connection/thread pool per dependency)
so one element's failure or resource exhaustion can't starve the others — the watertight compartments
of a ship's hull.
- Source: Azure Architecture Center, "Bulkhead pattern":
  https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead (retrieved 2026-06-24).
  Provenance: also from *Release It!* (Nygard) — references only.

## Graceful degradation & load shedding (named patterns)

- **Graceful degradation:** when a dependency is unavailable, reduce scope/quality and serve a usable
  fallback (cached/stale data, queued action, reduced feature) rather than failing the whole experience.
- **Load shedding:** as a server nears overload it deliberately rejects a proportion of requests early
  and cheaply, staying healthy for what it does serve.
- Source: Google SRE Book ch.21, "Handling Overload":
  https://sre.google/sre-book/handling-overload/ (retrieved 2026-06-24); the circuit-breaker open state
  returning cached/default responses is from the Azure page above.

## Actionable error messages (named practice)

A good error message uses plain language (no raw codes/stack traces), states precisely what went wrong,
and tells the user how to recover.
- Source: Nielsen Norman Group, "Error-Message Guidelines" (2023-05-14), aligned with the usability
  heuristic "help users recognize, diagnose, and recover from errors":
  https://www.nngroup.com/articles/error-message-guidelines/ (retrieved 2026-06-24). Attribute to the
  organization (the article's byline is Neusesser/Sunwall), not to a named individual.
