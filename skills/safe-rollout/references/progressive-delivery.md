# Progressive delivery, feature flags & rollback — grounding & sources

The patterns and the heuristic numbers kept out of the body. Retrieved 2026-06-24 and confirmed
current as of 2026-06. The body uses the neutral pattern names; people/vendors are cited here only.

## Deploy ≠ release, feature flags, and toggle categories (named patterns)

- **Deploy ≠ release**: deploying code to production and releasing its behavior to users are separate
  events; a flag lets new code ship dormant and be turned on at runtime later.
- A **feature flag / toggle** modifies system behavior at runtime without redeploying, by selecting
  between code paths inside one deployable unit.
- **Toggle categories** (different lifespans): short-lived **release** toggles; long-lived **ops**
  toggles including **kill switches** (gracefully degrade non-vital functionality under load);
  **experiment** toggles; longer-lived **permissioning** toggles.
- Source: "Feature Toggles (aka Feature Flags)", martinfowler.com (Pete Hodgson):
  https://martinfowler.com/articles/feature-toggles.html (retrieved 2026-06-24; categories confirmed verbatim)

## Canary, progressive delivery, blue-green (named patterns)

- **Canary release**: a partial, time-limited rollout to a small traffic subset (the canary),
  evaluated against the unchanged remainder (the control) before proceeding.
  - Source: "Canarying Releases", Google SRE Workbook ch.16:
    https://sre.google/workbook/canarying-releases/ (retrieved 2026-06-24)
- **Progressive delivery**: gradually exposing a change to increasing subsets while watching health
  signals, automating advance or rollback at each stage. (Term coined by James Governor / RedMonk,
  2018; now generic vocabulary.)
  - Source: Argo Rollouts docs, Canary:
    https://argo-rollouts.readthedocs.io/en/stable/features/canary/ (retrieved 2026-06-24)
- **Blue-green deployment**: two near-identical production environments with traffic switched at the
  router, enabling near-instant rollback by switching back.
  - Source: "BlueGreenDeployment", martinfowler.com:
    https://martinfowler.com/bliki/BlueGreenDeployment.html (retrieved 2026-06-24)

## Rollback first, diagnose after (named pattern)

When a release is suspected, the fastest recovery is to roll back to last-known-good first and
investigate afterward, rather than build a forward fix under pressure. Rollbacks are a normal, expected
operation.
- Source: "Reliable releases and rollbacks — CRE life lessons", Google Cloud blog:
  https://cloud.google.com/blog/products/gcp/reliable-releases-and-rollbacks-cre-life-lessons (retrieved 2026-06-24)

## The numbers are heuristics, NOT standards

These are the load-bearing "do not present as a standard" items:

- **Canary stage percentages** (e.g. 5%→25%→50%→100%, or a 1–10% first step): *calibration heuristic.*
  Argo's docs state plainly "there is no agreed upon standard for a canary deployment"; Google SRE
  canary guidance puts the first step at roughly 1–10% depending on user-base size and otherwise
  prescribes no fixed ladder. (The "~1–10% first canary" phrasing recurs across Google SRE's
  release/canary guidance; treat it as a sizing heuristic, not a quote pinned to one chapter.)
- **Promote / hold / rollback decision deltas** (e.g. error within ~10% of baseline → advance, >2× →
  rollback; p95 within ~20% → advance, >50% → rollback): *calibration heuristic.* The SRE Workbook
  prescribes no numeric thresholds — it says roll back when the canary metric is "too far" from the
  control. Argo's success/failure conditions are user-supplied. Treat the numbers in the decision-table
  asset as pick-your-own examples.
- **Flag-cleanup window** (~2 weeks): *calibration heuristic with no consensus.* Fowler/Hodgson say a
  release toggle shouldn't last "much longer than a week or two"; LaunchDarkly's tech-debt guidance
  suggests a 90–120-day / quarterly cadence. They disagree, which proves there is no universal number —
  own the convention.
  - https://launchdarkly.com/docs/guides/flags/technical-debt (retrieved 2026-06-24)
- **"6-month / long-lived zombie" code**: *calibration heuristic.* No authoritative source defines a
  fixed month-count; present any specific staleness window as illustrative.

## Do not confuse with SLO burn-rate alerting

SLO burn-rate alert thresholds (e.g. the 2%-budget/1h and 5%-budget/6h windows from the SRE Workbook's
"Alerting on SLOs") answer *when to page*, not *when to advance a canary*. They are a separate concern
from rollout decision deltas and must not be cross-applied. (See `production-observability`.)

## Provenance note

Attributions (Pete Hodgson / Martin Fowler, Google SRE, James Governor / RedMonk, Argo, LaunchDarkly,
Unleash) are cited here only. The body uses the neutral terms — feature flag, canary, progressive
delivery, blue-green, kill switch — which are standard industry vocabulary.
