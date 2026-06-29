---
name: safe-rollout
description: "Use when shipping a change that could hurt production if it's wrong — a risky feature, a behavior change, anything where putting it in front of every user at once would be the regret — even if the request was just 'ship it' or 'do the deploy'. The point is that deploying code and turning it on for users are two separate events: the change goes out behind a feature flag, rolls to a small canary judged against the live baseline, and flips off in seconds if the canary looks wrong — a config revert, not a redeploy — with a kill switch for shaky dependencies and the flag retired once it's fully live. For altering a schema or moving persisted data without downtime that's safe-migrations; for reacting to an incident already in progress that's incident-response; and for the in-code failure handling a dependency needs that's resilience-and-error-handling."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor+operator
  version: 0.1.0
---

## When to Use

I reach for this whenever I'm shipping a change that could hurt production if it's wrong — a risky
feature, a behavior change, a refactor under real traffic — even when the ask was just "ship it". The
mental model I hold is that **deploying code and releasing its behavior to users are two separate
events**. If they're the same event, my only recovery from a bad change is another deploy, and that's
minutes I don't have while users are failing.

So I put the change out behind a feature flag, dark; release it gradually to a canary I watch against
the live baseline; and keep flag-off or revert as the first response, not the last. The win I'm after
is concrete: a bad release reverts in *seconds* with a config flip, and a regression gets caught on a
handful of users instead of all of them.

The patterns I lean on — deploy-≠-release, feature flags and their categories, canary release,
progressive delivery, blue-green, the kill switch, and flag debt — and the heuristic numbers (stage
sizes, promote/hold/rollback deltas, the flag-cleanup window) are grounded in
`references/progressive-delivery.md`; a calibratable decision table lives in
`assets/rollout-decision-table.md`. There is no industry-standard ladder or threshold here, so those
numbers are starting points, not laws. Three boundaries: changing a schema or moving persisted data
without downtime is `[[safe-migrations]]`; reacting to an incident already in progress is
`[[incident-response]]` (rollback there is a mitigation, not a planned canary); and the in-code
handling a flaky dependency needs is `[[resilience-and-error-handling]]`.

## Procedure

1. **Separate deploy from release: ship the change behind a feature flag, dark.** Deploying the code
   and turning it on for users become two events, with the new path off by default. *Why:* a runtime
   flag is an off-switch, so recovering from a bad change is a config flip rather than a redeploy —
   the difference between seconds and minutes of user pain.
2. **Release gradually to a canary, judged against the concurrent control.** Expose the change to a
   small, representative slice first and widen in stages while watching the SLOs, comparing the canary
   to the live baseline rather than an absolute target. *Why:* a small canary catches a regression on
   a few users, and comparing to the running control filters out normal daily variation that would
   otherwise cause false rollbacks or mask a real one. (Stage sizes and decision deltas are calibration
   choices — there is no standard ladder; see the decision table.)
3. **Keep rollback the first response, and keep it fast.** When the canary looks wrong, flip the flag
   off or revert to last-known-good *before* diagnosing. *Why:* returning to a known-good state
   restores users immediately, whereas building a forward-fix under incident pressure lengthens the
   outage and risks shipping a second broken change.
4. **Add a kill switch for risky dependencies.** Give operators a runtime switch to degrade or disable
   a failing dependency without a deploy. *Why:* a degraded downstream should shed to a fallback, not
   trigger retry storms and cascading failure — and a human shouldn't need a release to stop the bleed.
5. **Verify the rollback path actually works — including side effects already written.** Confirm that
   flag-off and revert genuinely undo the change, accounting for data or schema the new path already
   touched. *Why:* a flag only disables the *new code path*; rows already written or a migration
   already run are not undone by toggling, so an unrehearsed rollback fails exactly when it's needed.
6. **Retire the flag once the change is fully rolled out.** Assign an owner and a removal task at
   flag-creation time, and delete the dead branch promptly after 100%. *Why:* a stale flag is an
   untested dead code path that accumulates as debt; the right cleanup window is a team convention
   (authoritative sources range from "a week or two" to "quarterly"), so own the number rather than
   inherit someone else's.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Just deploy it to everyone — it's tested." | Deploy = release means no off-switch; a bad change needs another deploy to undo, while users fail. | Ship behind a flag, dark, and release gradually (steps 1–2). |
| "Roll forward a fix — faster than reverting." | A forward-fix under pressure raises time-to-recover and risks a second broken deploy. | Roll back to last-known-good first; diagnose afterward (step 3). |
| "Use the standard 5→25→50→100 canary steps." | There is no agreed-on standard ladder; stage size depends on your traffic and risk, and a too-small canary hides regressions in noise. | Pick representative stages and decision deltas for *this* service (step 2, decision table). |
| "Compare the canary against our target SLO." | Comparing to an absolute target lets diurnal swings trigger false rollbacks or mask a real regression. | Judge the canary against the concurrent control/baseline (step 2). |
| "Flag's off — we're fully rolled back." | A flag disables the new path but doesn't undo writes/migrations the new code already performed. | Rehearse the rollback including side effects before relying on it (step 5). |
| "Leave the flag in — it's harmless." | Stale flags are permanent untested branches; flag debt compounds into unremovable mega-flags. | Assign an owner + removal task at creation and delete after 100% (step 6). |

## Pitfalls

- **Conflating deploy with release** — shipping straight to all users with no runtime off-switch, so
  the only recovery is another deploy.
- **Roll-forward reflex** — building a forward fix under incident pressure instead of rolling back
  first; it lengthens the outage and risks a second bad change.
- **Treating example numbers as standards** — hardcoding canary percentages or decision deltas as if
  they were universal; the authoritative guidance leaves stage size and thresholds context-dependent.
- **Unrepresentative canary** — a population too small or too short to be statistically meaningful, so
  a real regression hides and gets promoted to everyone.
- **Untested rollback path** — schema changes, incompatible data, or stale automation make the "fast"
  rollback fail precisely when it's needed; flag-off and code-revert are not equivalent when the new
  code already had side effects.
- **No kill switch for dependencies** — a degraded downstream causes retry storms and cascading
  failure instead of graceful degradation.
- **Flag debt** — temporary flags never removed, leaving dead branches and untested code paths; assume
  one universal cleanup deadline and you'll either churn or accumulate zombies (sources disagree, so
  own the convention).

## Verification (exit gate — do not advance until these pass)

- [ ] The change ships behind a feature flag and is off by default — deploy is decoupled from release.
- [ ] It rolls out gradually to a canary that is judged against the concurrent control, not an
      absolute target.
- [ ] Rollback (flag-off or revert) is the first response and completes in seconds without a redeploy.
- [ ] The rollback path has been rehearsed, including any side effects the new path already wrote.
- [ ] Risky dependencies have a runtime kill switch.
- [ ] Every flag has an owner and a removal task recorded at creation; fully-rolled-out flags are
      retired, not left behind.
