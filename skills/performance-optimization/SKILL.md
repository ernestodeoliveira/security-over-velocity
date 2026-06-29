---
name: performance-optimization
description: "Use when something is slow or about to be — a page that loads sluggishly, an INP or LCP regression, a p95 latency spike, a bundle that ballooned, or a feature shipping under real load — even with no explicit 'optimize' ask. It refuses to guess at the cause: the real bottleneck is found by profiling real data, the change is shown to move the number with before/after evidence, and a budget is locked into CI so the win can't silently erode. Core Web Vitals (LCP, INP, CLS) and backend p95 latency are the yardsticks; for chasing a functional defect rather than a speed problem use systematic-debugging, and for an active outage, mitigation leads."
allowed-tools: Read Grep Glob Write Edit Bash
license: Apache-2.0
metadata:
  role: executor+reviewer
  version: 0.1.0
---

## When to Use

I reach for this whenever speed is the problem or the risk — a page that feels slow, a latency or
bundle-size regression, an interaction that lags, or a feature about to meet real traffic. The
failure mode I'm guarding against is optimizing by intuition: rewriting the part that *feels* slow,
declaring victory because it looks faster, and never proving it helped a real user. So I work from
numbers, end to end — measure, find the real bottleneck, fix it, prove the number moved, and lock
the result so it can't slip back.

My yardsticks are the metrics users actually feel: **Core Web Vitals** — LCP (loading), INP
(responsiveness), CLS (visual stability) — on the front end, and p95 latency on services, because
the average hides the slow tail where frustration lives. The current "good" thresholds, how
they're measured (at the 75th percentile), and the example CI budgets are grounded in
`references/web-vitals.md` so a standards change is a reference edit, not a body rewrite.

The CI budget that makes a win durable is built with `[[deterministic-gates]]`. Two boundaries:
this is for *speed*, so a functional defect is `[[systematic-debugging]]`, and an active outage is
mitigate-first — that's `[[incident-response]]` — methodical optimization comes after the fire is
out.

## Procedure

1. **Measure against real data before changing anything.** Capture the current numbers under
   production-like conditions — Core Web Vitals for the front end, p95 latency for services, bundle
   size for delivery — instead of a hunch about where it's slow. *Why:* optimization with no
   baseline is guesswork, and the baseline is exactly what the "after" gets compared against.
2. **Identify the real bottleneck from a profile or trace, not the suspect.** Read a flame
   graph, a trace, or a query plan to see where the time actually goes, and confirm it's on the
   critical path. *Why:* the part that feels slow is often not the part that is slow — the hot path
   is usually a small fraction of the code, and effort spent anywhere else buys complexity, not
   speed.
3. **Fix the cause and leave the rest alone.** Change the one thing the profile pointed at. *Why:*
   a targeted change stays reviewable and attributable, and it avoids the scattered
   micro-optimizations that trade readability for no measurable gain.
4. **Verify the number moved, with before/after evidence on the real metric.** Re-measure under the
   same conditions and compare; confirm the *field* metric improved and that no other key metric
   regressed. *Why:* a lab score that rises while field data doesn't (or while a sibling metric
   falls) isn't a win — the evidence is the moved number, measured the same way as the baseline.
5. **Lock a performance budget into CI so it can't regress.** Set a threshold the build enforces and
   fail the build when it's exceeded. *Why:* an unenforced target drifts back the first busy week;
   a budget gated in CI is what makes the improvement durable. Example budgets — initial JS ≤200KB
   gzipped, service p95 ≤200ms, a minimum Lighthouse score — are starting points to calibrate per
   app, not universal thresholds (see `references/web-vitals.md`).

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "I'm pretty sure it's the database — optimize that." | The part that feels slow usually isn't the bottleneck; you add complexity for no measured gain. | Profile first and optimize what the trace actually points at (steps 1–2). |
| "Lighthouse went up — ship it." | A lab score can rise while field metrics for real users don't, or while another metric regresses. | Verify the field metric moved, before/after under the same conditions (step 4). |
| "It's faster on my laptop, done." | Local data volume and network differ from production; the win can vanish or invert at real scale. | Measure against production-like data, not a dev machine (steps 1, 4). |
| "We hit the target — no need to gate it." | An unenforced target quietly drifts back the next busy sprint. | Lock the budget in CI so a regression fails the build (step 5). |
| "Micro-optimize this loop while I'm here." | Optimizing off the critical path trades readability for nothing measurable. | Spend effort only on the profiled hot path (steps 2–3). |
| "Average latency looks fine." | The mean hides the slow tail; the p95/p99 sessions are where users feel the pain. | Track the tail percentile (p95), not the average (steps 1, 4). |

## Pitfalls

- **Optimizing without measuring** — changing code on assumption; without a profile you can't know
  the bottleneck and usually fix the wrong thing.
- **Measuring the wrong percentile** — averages mask the slow 5–10% of sessions; alert and target on
  p95/p99 where frustration concentrates.
- **Environment drift** — profiling against tiny dev data hides the real cost; production volume,
  caches, and network change where the time goes.
- **Lab-versus-field confusion** — a synthetic score (e.g. Lighthouse) is a guide, not the truth;
  the durable target is the field metric real users generate.
- **Unenforced budgets** — a target nobody gates is advisory, and advisory performance erodes;
  the lock is what keeps it.

## Verification (exit gate — do not advance until these pass)

- [ ] A baseline was measured against real/production-like data **before** any change.
- [ ] The bottleneck was identified from a profile or trace, not assumed.
- [ ] The target number improved with before/after evidence on the real (field) metric, and no key
      metric regressed.
- [ ] A performance budget is enforced in CI and fails the build on regression.
- [ ] The tail percentile (p95/p99), not the average, was used for latency targets.
