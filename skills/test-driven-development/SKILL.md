---
name: test-driven-development
description: "Use when about to implement any feature, endpoint, function, validator, parser, or bug fix — before writing implementation code, even for a change that looks small or straightforward, and even without an explicit request for 'TDD' or 'write the test first'. It drives the work from a failing test so the red proves the request was understood and the behavior stays pinned through refactors; for diagnosing an existing defect with a reproducing test, use systematic-debugging instead."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor
  version: 0.1.0
---

## When to Use

I reach for this the moment I'm about to add or change behavior — a feature, an enhancement, a
bugfix — and *before* any implementation code exists. The discipline is the red→green→refactor
loop: I write a test that fails first, watch it fail for the right reason, then write the
minimum code to make it pass, then refactor with the test holding the behavior in place. The
failing test is the point: a red I can explain is **evidence** that I understood the request,
and a green I kept is **evidence** the behavior survives every later refactor.

I run this even when no one said the words "TDD" or "write the test first" — "implement X",
"add Y", "fix this bug" all qualify, because the cheapest moment to pin a behavior is before
the code that produces it exists. This is the loop for *new or changed* behavior. It is not
`[[spec-driven-development]]`, which produces the spec and acceptance criteria my test
*encodes*; and it is not the reproduce-first discipline for *diagnosing an existing defect*
(`[[systematic-debugging]]`) — though that discipline's reproducing test flows straight
into this loop once the cause is understood.

The anchor is the **test pyramid**: most tests live at the fast, narrow base (unit), fewer in
the middle (integration), and very few at the slow, broad top (end-to-end). The pyramid shape,
the SMALL/MEDIUM/LARGE size taxonomy, and the test-double preference order are in
`references/test-doubles.md`.

## Procedure

1. **Write a failing test first (red).** Encode one slice of the acceptance criteria as a test,
   run it, and confirm it fails — and fails *for the expected reason*, not a typo or a missing
   import. *Why:* a red I can explain proves the test actually exercises the new behavior and
   that I understood the request; a test written after the code only proves the code matches
   itself.
2. **Write the minimum code to pass (green).** Add just enough implementation to turn that one
   test green — no speculative extras, no unrequested generality. *Why:* the minimum keeps the
   design honest (YAGNI) and ensures every line exists because a test demanded it, so the suite
   stays a true description of behavior.
3. **Refactor with the test green.** With the bar green, improve names, structure, and
   duplication in both the code and the test, re-running the suite after each change. *Why:* the
   green test is the safety net that lets refactoring change *shape* without changing
   *behavior* — without it, "refactor" is just untested rewriting.
4. **Place the test at the right level of the pyramid.** Default to a SMALL unit test at the
   base; add an integration (MEDIUM) or end-to-end (LARGE) test only for the behavior that
   genuinely needs cross-component or full-system coverage. *Why:* a base-heavy suite is fast
   and pinpoints faults; an E2E-heavy "ice-cream cone" is slow and flaky and tells you *that*
   something broke, not *where*. See `references/test-doubles.md`.
5. **Choose test doubles in the order real > fake > stub > mock.** Use the real collaborator
   when feasible; drop to a fake (e.g., in-memory store), then a stub, then a mock only when
   each prior option is impractical — and never double the unit *under test* itself. *Why:* real
   dependencies give the highest fidelity (the test runs production code); each step down trades
   fidelity for convenience, and over-mocking yields a test that asserts only its own script.
6. **Keep the test DAMP, not DRY.** Write each test as a self-contained arrange→act→assert
   story, readable top-to-bottom; accept a little redundancy rather than hiding intent behind
   shared helpers. *Why:* tests are executable documentation — readability at the call site
   matters more than deduplication, so a failure reads as a clear sentence, not a treasure hunt.
7. **Commit atomically, tied to the acceptance criterion.** Make one focused commit per
   behavior slice, referencing the AC it satisfies, with the test and its implementation
   together. *Why:* an atomic, AC-linked commit makes the history a behavior-by-behavior record
   and lets a single slice be reverted or bisected without collateral.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "I'll write the code now and add the test after." | A test written after the code only proves the code equals itself; it never witnessed a failure, so it pins nothing. | Write the failing test first and watch it go red for the right reason (step 1). |
| "The test passed on the first run — good enough." | A test that was never red may be asserting nothing, or testing the wrong thing. | Confirm the red *before* the green; if it can't fail, it can't prove (step 1). |
| "Mock the thing I'm building so the test goes green." | Doubling the unit under test makes the test assert the mock's script, not the real behavior — green, proving nothing. | Double only collaborators, prefer real > fake > stub > mock, never the unit itself (step 5). |
| "Mock everything so the test is fully isolated." | Over-mocking asserts *how* code was called, not *what* it produced; it stays green while production breaks. | Use the highest-fidelity double that works; reserve mocks for genuine interaction needs (step 5). |
| "Drive it all through one big end-to-end test." | An E2E-heavy ice-cream cone is slow and flaky and tells you that something broke, not where. | Put the test at the base (SMALL unit) by default; reserve E2E for the few full-system paths (step 4). |
| "DRY out the tests like production code." | Hiding setup in shared helpers makes a failing test unreadable — you can't see what it was asserting. | Keep tests DAMP: a self-contained arrange→act→assert story per test (step 6). |

## Pitfalls

- **Implementing before the test** — the most common slip; without a witnessed red the test
  pins nothing, and the loop has already been abandoned.
- **Mocking the very thing under test** — the test then asserts its own scaffolding; doubles
  belong on collaborators only.
- **Over-mocking so the test passes but proves nothing** — interaction assertions stay green
  while real behavior regresses; favor higher-fidelity doubles.
- **Skipping the refactor step** — green-and-move-on lets duplication and poor names accrete;
  the green bar is exactly the moment refactoring is safe.
- **Inverting the pyramid** — leaning on slow, broad tests yields a flaky suite that localizes
  nothing; keep the base fast and wide.

## Verification (exit gate — do not advance until these pass)

- [ ] The diff (or commit history) shows the test added **before** its implementation, and the
      test was observed failing first for the expected reason.
- [ ] The full suite is green, including the test that failed first.
- [ ] The implementation is the minimum that satisfies the test — no unrequested generality.
- [ ] The new test sits at the right pyramid level (SMALL/unit by default); the suite is not
      end-to-end-heavy.
- [ ] Test doubles follow real > fake > stub > mock, and the unit under test is not itself
      doubled.
- [ ] Each test reads as a self-contained DAMP arrange→act→assert story.
- [ ] The work is committed atomically and tied to the acceptance criterion it satisfies.
