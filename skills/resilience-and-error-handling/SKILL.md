---
name: resilience-and-error-handling
description: "Use when writing code that touches anything that can fail or be slow — a network call, disk or IO, a database, a third-party API, a queue — so the unhappy paths are handled on purpose instead of only the happy one, even when the request says nothing about resilience. It covers the failure-mode toolkit: a timeout on every remote call, retries with exponential backoff and jitter restricted to idempotent operations, idempotency keys for the rest, a retry budget so retries can't amplify into an outage, circuit breakers and bulkheads to contain a failing dependency, and graceful degradation to a fallback rather than a blank screen. For finding the root cause of a specific bug that's systematic-debugging, for seeing failures in production that's production-observability, and for the live incident itself that's incident-response — this is the in-code defense that runs before any of them are needed."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor
  version: 0.1.0
---

## When to Use

I reach for this whenever I'm writing code that touches something that can fail or stall — a network
call, disk or IO, a database, a third-party API, a queue, anything across a process boundary. The
happy path is the easy 80%; the reason software falls over in production is the unhappy paths nobody
coded on purpose. So I treat failure as a first-class case, not an afterthought, even when the ticket
says nothing about resilience.

The instinct I'm fighting is "it'll usually work, I'll add error handling later" — because *later* is
an incident. A stuck call with no timeout exhausts the caller's threads and the failure cascades; a
blind retry on a payment double-charges; backoff without jitter re-synchronizes every client into one
thundering retry spike. Each of those is a default I have to actively replace with a deliberate choice.

The patterns — timeouts, exponential backoff with jitter, retry-only-on-idempotent, idempotency keys,
the retry budget, circuit breaker, bulkhead, graceful degradation, load shedding, actionable errors —
and the example numbers (timeout percentiles, retry budgets, breaker thresholds) are grounded in
`references/resilience-patterns.md`; every number there is a tunable, not a standard. Three boundaries:
chasing the root cause of a specific bug is `[[systematic-debugging]]`; *seeing* failures in production
is `[[production-observability]]`; and running the live incident is `[[incident-response]]`. This skill
is the in-code defense that's already in place before any of those is needed.

## Procedure

1. **Put an explicit timeout on every call that leaves the process.** Bound both connect and read time
   on any network, IO, or external call. *Why:* without a timeout one stuck dependency holds threads
   and connections until the caller itself falls over, and the stall cascades outward into an outage.
2. **Retry only what is idempotent, with exponential backoff and jitter.** Retry transient failures
   (timeouts, throttling, 5xx) on operations safe to repeat; back off exponentially and randomize the
   delay. *Why:* a timeout doesn't prove the side effect didn't happen, so retrying a non-idempotent
   write duplicates it; and backoff *without* jitter just re-synchronizes every client into the same
   spike — the thundering herd that jitter exists to break.
3. **Make repeatable side-effecting operations safe with an idempotency key.** Attach a
   client-supplied key so the server replays the stored result instead of re-running the effect.
   *Why:* it turns an unsafe-to-retry operation — a charge, a create — into one a client can safely
   repeat after a network blip without double-applying.
4. **Bound total retries with a budget, and fail fast when it's spent.** Cap attempts per request and
   cap retries process-wide. *Why:* retries multiply down a call chain — a few per layer across
   several layers becomes orders-of-magnitude amplification — so an unbounded policy turns a transient
   blip into a self-inflicted outage.
5. **Isolate failure with a circuit breaker and bulkheads.** Trip a breaker to fail fast when a
   dependency is down (closed → open → half-open), and give each dependency its own resource pool.
   *Why:* failing fast gives a sick dependency room to recover instead of being hammered, and isolated
   pools stop one slow dependency from starving calls to the healthy ones.
6. **Degrade gracefully and return actionable errors.** Serve a fallback — cached or stale data, a
   queued action, a reduced feature — instead of a blank screen, and write errors that say what
   happened and the next step. *Why:* a partial answer keeps the product usable through a dependency
   outage, and an actionable message lets a user or operator recover instead of guessing.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Just retry on failure." | A timeout doesn't mean the write didn't happen; retrying a non-idempotent op duplicates the effect (double charge). | Retry only idempotent ops; make the rest safe with an idempotency key (steps 2–3). |
| "Exponential backoff is enough." | Capped backoff re-synchronizes every client at the cap — the thundering herd returns. | Add jitter so retries spread out instead of bunching (step 2). |
| "Retry at every layer to be robust." | Retries multiply down the stack (a few per layer compounds into orders of magnitude), turning a blip into an outage. | Retry at one layer, bound per-request, and add a process-wide retry budget (step 4). |
| "The default timeout is fine." | A missing or huge timeout lets one stuck dependency exhaust threads and cascade. | Set an explicit connect + read timeout on every remote call (step 1). |
| "Open circuit → just return an error." | A blank screen or raw 500 is a failure of the pattern, not a use of it. | Return cached/stale data, a queued action, or a degraded response (steps 5–6). |
| "Copy the 5-failure / 60-per-minute / p99.9 numbers — those are standard." | Those are tunable illustrative examples from the sources; copied blindly they miscalibrate the system. | Calibrate thresholds to your own latency and traffic (references). |

## Pitfalls

- **Retrying non-idempotent operations** — a timeout isn't proof the effect didn't happen; the fix is
  an idempotency key or making the operation idempotent, never a blind retry.
- **Backoff without jitter** — capped backoff re-synchronizes clients at the cap and recreates the
  thundering herd; jitter is the load-bearing part, not optional polish.
- **Stacked retries** — retrying at every layer multiplies load on the deepest dependency; retry once,
  bound the count, and use a process-wide retry budget.
- **Missing timeouts** — every cross-process call needs an explicit connect *and* read timeout, or one
  stuck dependency spreads the failure.
- **Open breaker with no fallback** — treating the open state as just an error instead of serving a
  degraded response defeats the purpose of the breaker.
- **Retrying non-retryable errors** — backoff/retry is for transient failures (timeouts, throttling,
  5xx, connection resets); retrying a 4xx, a validation failure, or a permission denial just burns the
  budget.
- **No bulkheads** — sharing one thread/connection pool across all dependencies lets one slow
  dependency starve calls to the healthy ones; isolate resources per dependency.
- **Unactionable errors** — surfacing a stack trace or "something went wrong" with no recovery path
  leaves users and operators unable to act; say what happened and the next step.

## Verification (exit gate — do not advance until these pass)

- [ ] Every call that crosses a process boundary has an explicit connect and read timeout.
- [ ] Retries are restricted to idempotent operations, use exponential backoff **with jitter**, and
      are bounded by a per-request cap and a process-wide budget.
- [ ] Non-idempotent operations that must be repeatable use an idempotency key.
- [ ] A failing dependency is contained — a circuit breaker fails fast, bulkheads isolate resource
      pools — and the open/degraded path serves a fallback, not a blank screen.
- [ ] Failure-path tests exist; fault injection shows graceful degradation, not collapse.
- [ ] Error messages state what happened and the next step, with no raw stack trace or code leaked to
      the user.
