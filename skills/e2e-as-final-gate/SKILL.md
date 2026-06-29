---
name: e2e-as-final-gate
description: "Use when closing a step or PR whose behavior crosses the whole application — an end-to-end user journey — where a passing type-check and green unit tests still don't prove the real flow works. It makes the deterministic end-to-end suite the contract the agent must satisfy: green observed in this session as evidence before 'done', never a self-assessment or a prior turn's claim, with no human in the verification loop. For locking this and the other checks into a blocking pipeline, use deterministic-gates."
allowed-tools: Read Grep Glob Bash
license: Apache-2.0
metadata:
  role: reviewer
  version: 0.1.0
---

## When to Use

I reach for this whenever the thing I'm about to call done has behavior that crosses the entire
application — a sign-up, a checkout, a multi-step form, anything where the proof is "the real journey
works," not "the types check and the units pass." Lower layers lie about end-to-end behavior: every unit
can be green while the wired-together flow is broken. So at the closing of such a step, the bar I hold is a
deterministic end-to-end suite that exercises the real journey, and I don't let "done" mean anything other
than *that suite went green and I watched it happen*.

The discipline underneath is evidence over assertion: if I did not run the verification command in *this*
turn and see its output, I do not claim it passes — a prior "done", a subagent's report, or a remembered
green is a claim, not evidence. The check exists precisely to remove the human (and the agent's optimism)
from the verification loop, so the gate has to be something whose result I can observe — an exit code, a
test report, a trace artifact — not something I trust.

This skill holds `Bash` beyond a read-only reviewer's `Read Grep Glob` for one reason: a verification gate
has to *run* the suite to read its result, and that is execution, not inspection. That single widening is
the documented least-privilege exception for this slug (recorded in the lint's `SLUG_TOOL_EXCEPTIONS`),
narrowed to running the test command — it is not a license to edit the code under test. End-to-end tests
are the slowest, most failure-coupled layer, so this gates a *few critical journeys* rather than carpeting
everything; broad coverage belongs to the cheaper unit and integration layers below it. The scripted-suite
contract, the determinism rules, the headless-CI shape, the agent-driven-browser fallback, and the
revert-and-reconfirm recipe live in `references/e2e-runner.md` so this body stays lean.

## Procedure

1. **Express the journey as a scripted, deterministic end-to-end case.** Encode the real flow as
   selectors, actions, and assertions that produce the same result on the same version every run —
   intent-based selectors (role/label/test-id), waits on conditions rather than fixed sleeps, isolated
   per-test state, seeded data. *Why:* a non-deterministic test can't be a gate — if it can go red without
   a code change, a red result carries no information and the team learns to ignore it; determinism is what
   makes the suite a contract rather than a coin toss. Details and the anatomy are in
   `references/e2e-runner.md`.
2. **Run it headless and read the result as evidence, this turn.** Execute the suite headless (the CI
   default), and treat the exit code, the report, and any trace artifact as the proof. *Why:* headless runs
   remove environment variance so the same suite is reproducible on a developer machine and the CI runner;
   and the artifact — not a "done" message — is the evidence that the flow actually worked.
3. **For a flow with no spec yet, drive a real browser step by step, then distill a script.** When there's
   no scripted test, have an agent drive an actual browser, reasoning through the journey live to verify
   it; once the flow stabilizes, distill that session into a scripted, deterministic case. *Why:* an
   exploratory agent can confirm the flow *this turn* even without a spec, but re-reasoning every run is
   slow and non-deterministic, so the one-off verification has to be converted into a repeatable gate to
   keep its value. The browser/automation driver is an adaptable example, not a dependency.
4. **Tie "done" to the observed green — keep the human out of the verification loop.** Mark the step
   complete and open the PR only after the relevant journeys are green in an observed run. *Why:* the entire
   point is that completion is decided by the suite, not by the agent's self-assessment; letting "done"
   precede the green re-inserts exactly the optimistic self-report the gate exists to eliminate.
5. **For a bug fix, prove the regression test is causal with revert-and-reconfirm.** Confirm the test
   passes on the fix, revert the fix and confirm it now fails, then restore the fix and confirm it passes
   again. *Why:* a test that passes both with and without the fix proves nothing about that fix; the
   flip — fails-without, passes-with — is the evidence that the test actually guards the bug rather than
   just happening to be green.
6. **Isolate external resources the journey touches.** Point the flow at mock servers, test rigs, or seeded
   data for third-party systems you don't control, keeping the mocks honest to the real contract. *Why:* a
   gate wired to systems you don't own goes red on their outages and rate limits, so a red result stops
   being attributable to your change — and that erodes the trust that makes the gate worth having.

The concrete runner and browser driver are adaptable examples; the rule is **a deterministic suite is the
contract, its observed green is the only evidence of done, and a regression test must be causal**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "The unit tests and type-check pass — the feature works." | Lower layers can all be green while the wired-together end-to-end flow is broken; they don't prove the real journey. | Gate the critical journeys on a deterministic end-to-end suite (step 1, When to Use). |
| "A previous run / the subagent said the tests pass — ship it." | A prior or delegated "done" is a claim, not evidence; status is unknown until observed in this session. | Run the suite this turn and read the exit code / report / trace as the evidence (step 2). |
| "Wait a few seconds, then assert — that handles the async." | A fixed sleep is simultaneously too long on fast runs (slow) and too short on slow runs (flaky); async waiting is the dominant cause of end-to-end flakiness. | Wait on a deterministic condition, not a duration; use auto-retrying assertions (step 1, reference). |
| "Put broad coverage into the end-to-end layer for safety." | The slow, coupled top layer becomes a maintenance sink with long runs and shrinking trust — the ice-cream-cone anti-pattern. | Keep end-to-end thin: a few critical journeys; push breadth down to unit/integration (When to Use). |
| "The regression test is green, the bug's fixed." | A test that's green with and without the fix proves nothing; it may not touch the bug at all. | Revert-and-reconfirm: passes-on-fix, fails-on-revert, passes-on-restore (step 5). |
| "Hit the real third-party API so it's realistic." | Their outages and rate limits turn your gate red for reasons unrelated to your change, and the team stops trusting it. | Isolate external systems with mocks/test rigs kept honest to the real contract (step 6). |

## Pitfalls

- **Trusting an unobserved "done"** — taking a prior turn's or a subagent's "tests pass" as truth without
  re-running this turn; the single failure mode the evidence rule targets.
- **Hard-coded sleeps** — waiting a fixed duration instead of on a condition; the dominant source of
  end-to-end flakiness.
- **Fragile selectors** — deep CSS/XPath or auto-generated classes that break on cosmetic edits, producing
  maintenance churn mistaken for real failures; prefer selectors that encode intent.
- **The ice-cream cone** — piling broad coverage into the slow end-to-end layer instead of unit/integration,
  so the suite becomes slow, flaky, and ignored.
- **A non-causal regression test** — skipping revert-and-reconfirm, so a test that proves nothing gives
  false confidence.
- **Flake laundering** — retrying or quarantining flaky tests until green instead of fixing or deleting
  them, which quietly turns the gate into theater.
- **Un-isolated externals** — letting a third party's reliability decide your gate's color, so red stops
  meaning "my change broke something".

## Verification (exit gate — do not advance until these pass)

- [ ] A deterministic end-to-end suite covers the critical journey(s) of the step being closed.
- [ ] The suite was run and observed green **in this session**; the evidence is the exit code / report / trace, not a "done" claim.
- [ ] "Done" / the PR is tied to that observed green, with no human required in the verification loop.
- [ ] For a bug fix, the regression test was shown to be causal via revert-and-reconfirm (fails on revert, passes on restore).
- [ ] External systems the journey touches were isolated (mocks/test rigs/seeded data), so a red result is attributable to the change.

See also: `[[deterministic-gates]]` — the hook + CI lock that makes this suite (and the other checks) a
blocking, unskippable gate rather than an advisory step.
