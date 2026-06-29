# Core Web Vitals & performance budgets — grounding & sources

Version-specific thresholds kept out of the body so a standards change is a reference edit. All
values verified current as of 2026-06-24.

## Core Web Vitals "good" thresholds

Measured at the **75th percentile** of page loads, across mobile and desktop:

| Metric | Measures | "Good" threshold |
|---|---|---|
| LCP — Largest Contentful Paint | loading | ≤ 2.5 s |
| INP — Interaction to Next Paint | responsiveness | ≤ 200 ms |
| CLS — Cumulative Layout Shift | visual stability | ≤ 0.1 |

- Source: "Web Vitals", web.dev — https://web.dev/articles/vitals (retrieved 2026-06-24)
- Source: "Core Web Vitals", Google Search Central —
  https://developers.google.com/search/docs/appearance/core-web-vitals (last updated 2025-12-10, retrieved 2026-06-24)
- How the thresholds were chosen (HCI research + achievability on real origins via field data):
  https://web.dev/articles/defining-core-web-vitals-thresholds (last updated 2025-05-07, retrieved 2026-06-24)

## INP replaced FID

INP became a Core Web Vital and **replaced First Input Delay (FID) on 2024-03-12**; FID is
deprecated. Do not target FID in new work.
- Source: https://web.dev/blog/inp-cwv-march-12 (retrieved 2026-06-24)

These thresholds were unchanged between the time the source draft was written and 2026-06-24; a
proposal to tighten CLS to 0.05 has been discussed but **not** adopted, so 0.1 stands.

## Lab vs field

- **Field** data (real users, e.g. CrUX) is the source of truth for pass/fail.
- **Lab** tools (e.g. Lighthouse) are diagnostic guides; a lab improvement that doesn't appear in
  the field is not a win. As of recent Lighthouse versions, LCP and Total Blocking Time together
  carry roughly half the performance score weight — useful for diagnosis, not a substitute for
  field metrics.

## Example CI performance budgets (calibrate per app — NOT universal thresholds)

These are illustrative starting points to lock in CI, not standards:

- Initial JavaScript ≤ **200KB gzipped** for first load (a commonly cited frontend budget; some
  teams run tighter, e.g. ~170KB JS / ~20KB CSS).
- Service/API **p95 ≤ 200ms** (an example backend latency budget — distinct from the INP 200ms
  Core Web Vital, which is a front-end responsiveness metric).
- A minimum Lighthouse performance score (e.g. ≥ 90) as a coarse regression tripwire.

- Background on performance budgets: https://addyosmani.com/blog/performance-budgets/ and
  https://www.codewithseb.com/blog/performance-budgets-frontend-engineers-guide (retrieved 2026-06-24)

## Why p95 over the average

The mean latency hides the slow tail; the 95th/99th percentile reflects the sessions where users
actually feel pain and where SLA breaches occur, so alerting and budgets target the tail.
- Background: https://www.dotcom-monitor.com/blog/api-latency-monitoring/ (retrieved 2026-06-24)
