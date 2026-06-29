# Canary rollout decision table (template — calibrate per service)

A copyable per-stage decision table for a canary/progressive rollout. **The numbers below are example
calibration values, not an industry standard.** Authoritative guidance is explicit that there is *no
agreed-upon canary ladder or threshold* (Argo Rollouts: "no agreed upon standard"; Google SRE: roll
back when the canary is "too far" from the control). Replace every number with values derived from
*this* service's traffic volume, baseline SLOs, and risk tolerance, and always compare the canary
against the **concurrent control**, not an absolute target.

## Stage ladder (example — set your own stages)

| Stage | Traffic on the new path | Minimum soak before advancing |
|---|---|---|
| 1 | ~1–5% (large enough to be statistically representative) | long enough to see a full traffic cycle |
| 2 | ~25% | … |
| 3 | ~50% | … |
| 4 | 100% (fully released) | — |

A too-small or too-short canary hides a real regression in the noise. Size the first stage so a
regression is visible, not just present.

## Per-stage decision (example deltas vs. the live control)

| Signal (canary vs. control) | Advance | Hold / investigate | Roll back now |
|---|---|---|---|
| Error rate | within ~10% of baseline | ~10%–100% worse | > ~2× baseline |
| Latency (p95/p99) | within ~20% of baseline | ~20%–50% worse | > ~50% worse |
| Saturation / resource | within normal band | trending toward a limit | limit breached |
| Any SLO burn | none | elevated | fast burn |

**These deltas are illustrative.** Pick thresholds from your own error budget and historical variance;
a noisy service needs wider bands, a critical one tighter. The decision is always *canary vs. the
concurrent control*, so normal diurnal variation doesn't trigger a false rollback.

## Standing rules (not tunable — these are the point of the pattern)

- **Rollback is the first response.** If a stage says "roll back", flip the flag off or revert to
  last-known-good *before* diagnosing. Do not roll forward a fix under pressure.
- **Judge against the control, never an absolute target.**
- **Rollback must be rehearsed**, including any side effects (writes, migrations) the new path already
  performed — flag-off does not undo those.
- **Record an owner and a removal task for the flag at creation**, and retire it once at 100%.

See `references/progressive-delivery.md` for the sources and why each number is a heuristic. Do not
confuse these rollout deltas with SLO burn-rate *alerting* thresholds — they answer different
questions.
