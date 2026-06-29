---
name: systematic-debugging
description: "Use when something breaks, errors, or behaves unexpectedly and the cause isn't yet known — a 500 that started after a deploy, a test gone red or flaky, 'works locally but fails in CI', a creeping memory leak, an intermittent heisenbug — before reaching for any change. The discipline drives a defect down to its actual cause and locks it behind a regression test that was red for the true reason and is now green, so the same failure can't slip back unseen. For building brand-new behavior test-first, use test-driven-development instead; for an active production outage where you stop the bleeding before you diagnose, mitigation leads and the root-cause hunt follows."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor
  version: 0.1.0
---

## When to Use

I reach for this the instant something is wrong and I don't yet know *why* — an exception in
production, a test that flipped red, output that's subtly off, a leak, a "works on my machine"
report. The temptation under pressure is to start changing code until the symptom disappears.
I resist that, because a symptom that vanishes is not the same as a defect that's gone: the bug
I can't explain is a bug I'll meet again. My goal is the **root cause**, captured by a test, so
the fix is **evidence** and not a hope.

This is the repair-facing twin of `[[test-driven-development]]`: TDD drives *new* behavior from
a test written first; here I'm chasing an *existing* defect, and the reproducing test I write is
the proof I found and killed the real thing. When the trail runs through history — "it worked at
v2.1, broke by v2.3" — I lean on bisection, and the git-level mechanics live in
`[[git-workflow-and-versioning]]`. The bisection method, the minimal-reproducible-example
technique, the hypothesis-driven loop, and the named anti-patterns I avoid are grounded in
`references/debugging-method.md`.

One boundary: if production is actively on fire — users down, money stopping — stopping the
bleeding comes first and the unhurried root-cause hunt comes after; that mitigate-first ordering
is its own discipline, `[[incident-response]]`.

## Procedure

1. **Reproduce the failure reliably before anything else.** Find the smallest set of conditions
   that triggers it on demand. *Why:* a bug you can't reproduce can't be diagnosed or proven
   fixed — a reliable repro turns "it's weird sometimes" into an observation I can act on and
   later show I resolved.
2. **Shrink it to a minimal reproducible example.** Strip away unrelated code, data, and config —
   binary-search the input or the change history — until only the failing core remains. *Why:*
   narrowing the surface removes false suspects, and the reduced case very often reveals the
   cause on its own.
3. **Form a hypothesis and test it — don't scatter speculative changes.** State what I believe is
   wrong, predict what I'd observe if I'm right, then check that prediction. *Why:* a
   hypothesis-driven loop converges on the cause; changing things at random sometimes masks the
   symptom and usually adds new defects while teaching me nothing about what actually failed.
4. **Follow the evidence to the true root cause, past the first plausible suspect.** Actively
   look for the observation that would *disprove* my current theory, not just confirm it. *Why:*
   the first plausible explanation is frequently a downstream symptom, and confirmation bias ends
   the search too early — fixing the symptom leaves the real defect free to resurface elsewhere.
5. **Capture the bug in an automated test that fails for the right reason — before the fix.**
   Encode the reproduction as a test and watch it go red *because the defect is present*, not
   because of a typo. *Why:* a test that was red for the true reason is the evidence the fix
   addresses *this* bug, and it becomes the regression guard that stops the same failure
   returning unseen.
6. **Fix the cause, then confirm that test and the full suite are green.** Make the change at the
   root and re-run the new test plus everything around it. *Why:* a root-level repair with a
   green suite is the proof the behavior is corrected without collateral, and the kept-green test
   is what keeps the bug gone.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Wrap it in a try/catch and move on." | Suppressing the symptom leaves the underlying defect intact to resurface in other cases. | Trace to the root cause and repair it there (step 4). |
| "Change a few things and see if the error goes away." | Shotgun debugging adds new defects and teaches nothing about the actual fault. | Form a hypothesis and test it before touching code (step 3). |
| "I found a plausible cause — ship the fix." | The first plausible suspect is often a downstream symptom; confirmation bias stops the search early. | Seek the evidence that would disprove the theory before committing to it (step 4). |
| "Just fix it — I can see it works now, no test needed." | A fix with no reproducing test silently regresses the next time someone touches that code. | Capture the bug in a red-for-the-right-reason test first (step 5). |
| "Debug it straight in prod under pressure." | With no reliable repro there's no way to prove the fix and every hasty patch compounds the problem. | Reproduce reliably in a safe environment first (step 1). |
| "It's intermittent — just retry until it passes." | A flaky failure hidden by retries is an unsolved defect that will fail for a user instead. | Reproduce the intermittency, then isolate the race/state that causes it (steps 1–2). |

## Pitfalls

- **Symptom suppression** — the most common slip: the visible error goes quiet while the real
  defect survives, ready to reappear in a path you didn't patch.
- **Shotgun debugging** — undirected edits in the hope one sticks; it introduces fresh bugs and
  leaves you no wiser about the cause.
- **Confirmation bias** — collecting only the evidence that fits the first theory; the fix for a
  misidentified cause is itself a new defect.
- **Fixing without a regression test** — the change looks fine locally and the same failure walks
  back in later because nothing guards it.
- **Debugging blind** — no logs, metrics, or trace to reason from; without observability the
  hypothesis loop has nothing to test against, so add the instrumentation first.
- **Trusting the apparent location** — races, external dependencies, and hidden state put the
  symptom far from the cause; the place it surfaces is a lead, not a verdict.

## Verification (exit gate — do not advance until these pass)

- [ ] The failure was reproduced reliably **before** any fix was attempted.
- [ ] A test that reproduces the bug exists, was observed failing **for the true reason**, and is
      now green.
- [ ] The fix addresses the root cause, not a downstream symptom (the disproving evidence was
      sought, not just the confirming kind).
- [ ] The full suite is green, including the new regression test.
- [ ] No speculative, unexplained edits are left in the diff — every change traces to the
      diagnosed cause.
