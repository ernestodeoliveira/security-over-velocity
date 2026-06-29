# End-to-end runner — reference for `e2e-as-final-gate`

The skill body keeps the discipline; this file holds the scripted-suite anatomy, the determinism rules,
the headless-CI shape, the agent-driven-browser fallback, and the revert-and-reconfirm recipe, so a change
of tooling is an edit here rather than a rewrite of the skill. Everything is tool-agnostic — the runner
named below (Playwright) is **one adaptable example**, never a dependency. The transferable rule is: a
deterministic suite is the contract, its observed green is the only evidence of done.

## Contents
- [1. Scripted-case anatomy: selectors, actions, asserts](#1-scripted-case-anatomy-selectors-actions-asserts)
- [2. Determinism rules](#2-determinism-rules)
- [3. Headless-CI invocation](#3-headless-ci-invocation)
- [4. Agent-driven-browser fallback](#4-agent-driven-browser-fallback)
- [5. Revert-and-reconfirm (causal regression test)](#5-revert-and-reconfirm-causal-regression-test)
- [6. Keep the layer thin (pyramid framing)](#6-keep-the-layer-thin-pyramid-framing)
- [Sources](#sources)

## 1. Scripted-case anatomy: selectors, actions, asserts

A deterministic end-to-end case is three parts:

- **Selectors — encode intent, not appearance.** Prefer role/accessibility or test-id locators
  (e.g. "the button named *Sign in*") over deep CSS/XPath. Intent-based selectors survive cosmetic markup
  changes; appearance-based ones break on unrelated styling edits, generating maintenance churn that looks
  like real failures.
- **Actions — one user journey, isolated state.** Drive a single critical journey per case, in a fresh
  per-test environment (a clean browser context/profile, isolated data), so order-independence holds and
  parallel runs don't cross-contaminate.
- **Asserts — wait on a condition, never on a clock.** Use web-first / auto-retrying assertions that
  re-check the condition until it's met or a timeout elapses, instead of sleep-then-assert.

## 2. Determinism rules

- **Auto-waiting / actionability.** Before acting, wait until the element is visible, stable (not
  animating), able to receive events (not obscured), and enabled — not a fixed delay. This is the
  structural deflaking mechanism.
- **No hard sleeps.** A fixed sleep is simultaneously too long on fast runs (slow) and too short on slow
  runs (flaky); async waiting is the dominant root cause of end-to-end flakiness.
- **Deterministic data + seeded randomness.** Same test, same software version → same result. Fixtures are
  deterministic; any randomness comes from a reproducible seed.
- **Two distinct timeout budgets** (don't conflate them — in the example runner): a **per-test timeout**
  (default **30 s**) bounds the whole test; a **per-assertion / `expect` timeout** (default **5 s**) bounds
  one auto-retrying assertion; individual **actions have no own timeout by default** (bounded only by the
  test timeout). Raising one does not change the other.
- **Network interception** turns async, externally-driven behavior into deterministic assertions.

## 3. Headless-CI invocation

- Headless is the **default in CI**; that removes display-server/window-focus variance so the same suite is
  reproducible on a developer machine and on the runner.
- Minimal CI job shape: install the browser(s) → run the suite → upload the report **and** a trace
  artifact. Capture the trace on the first retry of a failed test (e.g. `trace: 'on-first-retry'` →
  `trace.zip`). The artifact *is* the evidence; a "done" message is not.

## 4. Agent-driven-browser fallback

When a flow has no scripted test yet:

1. An agent drives a real browser (via an automation API / tool protocol), reasoning through the journey
   step by step — no pre-written script — and confirms it works *this turn*.
2. Once the flow stabilizes, **distill** a scripted, deterministic case from the session (a plan of the
   journey → an executable test that verifies selectors and assertions as it replays). This converts a
   one-off verification into a repeatable gate; re-reasoning every run is slow and non-deterministic, so it
   is a bootstrap, not the permanent gate.

## 5. Revert-and-reconfirm (causal regression test)

For a bug fix, prove the regression test actually guards the bug:

1. With the fix in place, confirm the test **passes**.
2. **Revert** the fix; confirm the test now **fails** (this is the proof of causality).
3. **Restore** the fix; confirm the test **passes** again.

A test that is green both with and without the fix proves nothing about that fix.

## 6. Keep the layer thin (pyramid framing)

End-to-end tests exercise the whole integrated stack, so they are the slowest and most failure-coupled
layer — well-suited to **gating a few critical journeys**, poorly suited to exhaustive coverage. Reduce
them to a bare minimum (one or two crucial journeys) and push breadth down to unit/integration. The
inverted shape — broad, slow UI tests with few unit tests (the "ice-cream cone") — becomes a maintenance
sink with shrinking trust.

> Note on numbers: there is **no canonical ratio** (no "70/20/10") for the unit/integration/end-to-end
> split — the pyramid is a principle ("fewer the higher you go"), so treat any percentage as illustrative
> reasoning, never a cited threshold.

## Sources

- Test pyramid — the principle that end-to-end/UI tests are brittle, slow, non-deterministic and should be
  few; explicitly no prescriptive ratios — https://martinfowler.com/articles/practical-test-pyramid.html ,
  https://martinfowler.com/bliki/TestPyramid.html — retrieved 2026-06-24 — high
- Pyramid origin is Mike Cohn (*Succeeding with Agile*, 2009), popularized by Martin Fowler; the inverted
  "ice-cream cone" anti-pattern originated with Alister Scott —
  https://alisterscott.github.io/TestingPyramids.html — retrieved 2026-06-24 — high
- Headless-by-default in CI, auto-waiting/actionability, web-first assertions, the per-test (30 s) vs
  `expect` (5 s) timeout budgets, test isolation (fresh context), intent-based locators, and trace capture
  on first retry — Playwright docs (the adaptable example runner) —
  https://playwright.dev/docs/running-tests , https://playwright.dev/docs/actionability ,
  https://playwright.dev/docs/test-timeouts , https://playwright.dev/docs/test-assertions ,
  https://playwright.dev/docs/locators , https://playwright.dev/docs/trace-viewer — retrieved 2026-06-24 — high
- Agent-driven browser exploration that produces a plan and distills executable tests (the
  no-spec fallback) — https://playwright.dev/docs/test-agents — retrieved 2026-06-24 — med
- Isolating external systems with mocks/test rigs so the gate stays attributable; determinism requirement
  (same version → same result) — https://madewithlove.com/blog/mocking-external-systems-in-e2e-tests/ ,
  https://www.ranger.net/post/ultimate-guide-to-e2e-testing-in-ci-cd — retrieved 2026-06-24 — med

### Notes
- The "deterministic suite is the contract" framing, the evidence-this-turn rule, and the
  revert-and-reconfirm recipe are this methodology's own; the citations above are provenance for the
  *named techniques* it reuses (the test pyramid, headless CI, auto-waiting, trace artifacts), not
  third-party authority for the methodology. The runner defaults (30 s / 5 s) are tool-specific examples,
  not standards — re-pin them if you adopt a different runner.
