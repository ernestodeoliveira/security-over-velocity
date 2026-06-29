# Test pyramid, test sizes, test doubles & DAMP — reference for `test-driven-development`

> Grounding for the four load-bearing facts the skill leans on: the test-pyramid shape and its
> approximate ratio, the test-size taxonomy (SMALL / MEDIUM / LARGE), the test-double
> preference order (real > fake > stub > mock), and DAMP-over-DRY in test code. Retrieved
> 2026-06-23. All ratios are approximate guidelines — every team's mix differs.

## Contents
- [The test pyramid (shape + approximate ratio)](#the-test-pyramid-shape--approximate-ratio)
- [Test sizes: SMALL / MEDIUM / LARGE](#test-sizes-small--medium--large)
- [Test-double preference order: real > fake > stub > mock](#test-double-preference-order-real--fake--stub--mock)
- [DAMP over DRY in test code](#damp-over-dry-in-test-code)
- [Sources](#sources)

## The test pyramid (shape + approximate ratio)

The **test pyramid** prescribes the *shape* of a healthy suite: a broad base of fast,
narrow-scoped unit tests, fewer integration tests in the middle, and a thin cap of
end-to-end tests at the top. The rationale is economic and physical, not stylistic — unit
tests run in milliseconds and pinpoint the fault; high-level tests are **slow, brittle, and
expensive to write and run**, and a UI/E2E failure also implies a *missing* lower-level test.
High-level tests are "a second line of test defense," not the first.

A widely cited approximate distribution is **~80% unit / ~15% integration / ~5% end-to-end**
(a comparable heuristic is 70/20/10). Treat the exact numbers as a *guideline* — the source
explicitly notes "every team's mix will be a little different." The load-bearing rule is the
**shape**: many fast/narrow tests at the base, few slow/broad tests at the top.

The inverted anti-pattern — many UI/E2E tests over a thin unit base — is the **"ice-cream
cone"**: slow suites, flaky signal, and tests so coupled to the UI that an enhancement breaks
swathes of them.

## Test sizes: SMALL / MEDIUM / LARGE

The pyramid is about *scope*; a complementary axis classifies tests by **size**, defined by
the **resources a test is allowed to touch** (which determines its speed and determinism):

| Size | May access | Typical runtime | Determinism |
|---|---|---|---|
| **SMALL** | Single process, often single thread; **no I/O, no sleep, no network, no disk** | Milliseconds — "as fast as the CPU can handle" | Highest |
| **MEDIUM** | Multiple processes and threads; blocking calls and network **to `localhost` only**; single machine | Seconds | Medium |
| **LARGE** | Removes the `localhost` restriction; test and system can span multiple machines / external resources | Minutes | Lowest (slowest, flakiest) |

Sizing by resource access is what makes the base fast and reliable: a SMALL test cannot be
flaky from a network blip because it is not allowed to touch the network. Favor the smallest
size that still exercises the behavior. (SMALL ≈ the unit base; MEDIUM ≈ integration; LARGE ≈
end-to-end — the two axes line up but are not identical.)

## Test-double preference order: real > fake > stub > mock

A **test double** is any stand-in for a production object in a test (the umbrella term for
dummy, fake, stub, spy, and mock). The five classic kinds:

- **Dummy** — passed to fill a parameter list, never actually used.
- **Fake** — a working but production-unsuitable implementation (e.g., an in-memory store) that
  keeps fidelity to the real API contract.
- **Stub** — returns canned answers; gives behavior to a function that otherwise has none.
- **Spy** — a stub that also records how it was called.
- **Mock** — pre-programmed with expectations about the calls it should receive; verified
  afterward (interaction testing).

The grounded **preference order is: real implementation > fake > stub > mock.**

1. **Real implementation first.** Tests have **higher fidelity** when they run the same code
   that runs in production; a real dependency proves real behavior.
2. **Fake** when the real thing is too slow/awkward (e.g., a real database) — a fake keeps API
   fidelity while staying fast.
3. **Stub** sparingly — stubbing **leaks implementation details** into the test, so the test
   must change whenever production internals change, and there is no assurance the stub behaves
   like the real thing.
4. **Mock / interaction testing** last — improper use yields tests that are **brittle, complex,
   and less effective**: they assert *how* code was called, not *what* it produced, so they can
   stay green while production is broken.

The failure mode to avoid: **over-mocking** until the test asserts only the mock's own
scripted interactions — green, but proving nothing about real behavior. Never double the unit
**under test** itself; doubles are for its *collaborators*.

## DAMP over DRY in test code

Production code favors **DRY** (Don't Repeat Yourself) — extract duplication into one place.
**Test** code favors **DAMP** (Descriptive And Meaningful Phrases): each test should read as a
self-contained story — arrange, act, assert — readable top to bottom without chasing through
shared helpers and fixtures. When the two principles conflict in a test, **prefer DAMP**:
some redundancy is acceptable because tests double as executable documentation, and you should
not sacrifice readability merely to reuse code. This is a *preference*, not an absolute —
genuinely incidental setup can still be factored out (DRY), as long as each test's *intent*
stays legible at the call site.

## Sources

- Test Pyramid (shape; high-level tests brittle/slow/expensive; "second line of test defense"; ice-cream-cone anti-pattern) — https://martinfowler.com/bliki/TestPyramid.html — retrieved 2026-06-23 — high
- The Practical Test Pyramid (write most tests at the unit level; few broad-stack tests) — https://martinfowler.com/articles/practical-test-pyramid.html — retrieved 2026-06-23 — high
- Software Engineering at Google, Ch. 11 "Testing Overview" (~80% unit / 15% integration / 5% E2E approximate; "every team's mix will be a little different"; SMALL/MEDIUM/LARGE test sizes by resource access) — https://abseil.io/resources/swe-book/html/ch11.html — retrieved 2026-06-23 — high
- Software Engineering at Google, Ch. 13 "Test Doubles" (real > fake > stub > mock preference; stubbing leaks implementation details; mocking misuse is brittle/complex/less effective) — https://abseil.io/resources/swe-book/html/ch13.html — retrieved 2026-06-23 — high
- Test Double (umbrella term; dummy/fake/stub/spy/mock definitions) — https://martinfowler.com/bliki/TestDouble.html — retrieved 2026-06-23 — high
- xUnit Test Patterns — Mocks, Fakes, Stubs and Dummies (the five classic kinds) — http://xunitpatterns.com/Mocks,%20Fakes,%20Stubs%20and%20Dummies.html — retrieved 2026-06-23 — med
- Google Testing Blog — "Testing on the Toilet: Tests Too DRY? Make Them DAMP!" (favor DAMP readability in tests; some redundancy acceptable) — https://testing.googleblog.com/2019/12/testing-on-toilet-tests-too-dry-make.html — retrieved 2026-06-23 — high

**Uncertain / verify before quoting:** the exact pyramid ratio varies by source (80/15/5 vs
70/20/10) and is explicitly a guideline, not a mandate — quote it as "roughly ~80/15/5,
approximate." The SMALL/MEDIUM/LARGE runtime figures (ms / seconds / minutes) are typical
expectations, not hard limits. The DAMP/DRY trade-off is a documented preference, not an
absolute rule.
