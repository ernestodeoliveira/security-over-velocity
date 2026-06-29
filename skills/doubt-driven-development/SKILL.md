---
name: doubt-driven-development
description: "Use when a decision rests on an assumption nobody has actually checked — 'getConfig probably reads from env', 'the queue client is idempotent', 'the upstream always returns UTC', 'the types line up so it must work' — especially when the assumption feels too obvious to question. It treats confidence as a hypothesis rather than a fact: load-bearing assumptions are tested against the source, the docs, or a quick experiment before anything depends on them, and whatever can't be confirmed is flagged as uncertain and surfaced instead of quietly trusted. This is the guard against confirmation bias and unfounded certainty; for pinning required behavior in a written spec, that's spec-driven-development."
allowed-tools: Read Grep Glob Bash
license: Apache-2.0
metadata:
  role: executor+reviewer
  version: 0.1.0
---

## When to Use

I reach for this the moment I notice a decision resting on something I *believe* but haven't
checked — "this function handles nulls", "the migration already ran in prod", "this client is
idempotent", "it should work, the types line up". The more obvious the assumption feels, the more
I want to test it, because the obvious ones are the ones that slip through unchallenged and turn
out wrong. My stance is that my own confidence is a hypothesis until evidence makes it a fact.

The reason this earns its place is that an unverified assumption doesn't stay isolated — three
decisions later it's load-bearing, and when it fails, the failure surfaces far from the guess, at
the worst time to find it. Verifying costs minutes now; unwinding dependent work costs days. The
discipline is also the direct counter to **confirmation bias**: I go looking for the observation
that would *disprove* what I believe, not just the one that comforts it. The grounding —
confirmation bias in engineering, verify-before-assert, why early checks are cheap — is in
`references/assumption-verification.md`.

This pairs with `[[spec-driven-development]]`: the spec pins what the system must *do*; this pins
what I'm allowed to *assume* while building it. And it embodies the no-fabrication rule — I don't
assert what I can't show.

## Procedure

1. **List the assumptions the task is standing on.** Before building, write down what I'm taking
   for granted — "this handles nulls", "the flag is on in prod", "this library is thread-safe".
   *Why:* an unspoken assumption can't be challenged; naming it is what makes it testable, and it
   invites a reviewer to catch one I'd never think to question.
2. **Verify each load-bearing one against evidence — read the source, the docs, or run a quick
   experiment.** For every assumption a decision actually rests on, go look: open the code, check
   the config, run the one-liner that settles it. *Why:* familiarity is not verification — "I've
   used this for years" is no evidence the property holds *here, now* — and a few minutes of
   checking beats unwinding layers of dependent work later.
3. **Mark whatever can't be confirmed as uncertain, and surface it.** When I can't establish
   something, say so explicitly — flag it, ask, or research it — instead of proceeding on "it
   should work". *Why:* an unflagged guess silently becomes load-bearing; naming the uncertainty
   keeps a wrong assumption from compounding decisions deep, and refuses to assert what I can't
   show.
4. **Build only on what's confirmed.** Stack the implementation on the verified facts; for anything
   still uncertain, resolve it first or design so it isn't load-bearing. *Why:* a structure on a
   confirmed foundation holds, while one on an unchecked guess can collapse far from where the
   guess was made — exactly the failure this discipline exists to prevent.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "I've used this for years — it's fine." | Familiarity isn't verification; the property you rely on may not hold in this context or version. | Check the actual source/docs/behavior for the specific assumption (step 2). |
| "It should work — the types line up." | "Should work" is confidence without evidence; the failure shows up in production after layers depend on it. | Run the quick experiment that turns "should" into "does" before building (step 2). |
| "I'll just assume the migration already ran." | An unverified assumption quietly becomes load-bearing and unwinds many decisions when it's wrong. | Verify it, or mark it uncertain and surface it rather than proceed (steps 2–3). |
| "No need to write the assumption down." | An unspoken assumption can't be challenged by a reviewer — or by you, later. | List the load-bearing assumptions explicitly so they can be tested (step 1). |
| "Verifying this would just slow me down." | Skipping the check feels faster but trades minutes now for days of rework when the guess fails. | Spend the minutes; the discipline ships faster by avoiding mid-flight debug loops (step 2). |

## Pitfalls

- **Stacking on an unchecked assumption** — building layers on a belief that was never tested;
  by the time it fails, much depends on it.
- **Mistaking familiarity for verification** — "I know this tool" is recognition, not evidence
  that the specific property holds in this case.
- **Proceeding on "it should work"** — confidence without an observation; the cheapest moment to
  catch the wrong assumption is before anything rests on it.
- **Proof by absence** — "no one has complained yet" is not evidence the assumption holds; many
  failures only appear under scale or a condition not yet hit.
- **Treating the first interpretation as fact** — the opening read of a requirement or a system is
  a hypothesis to test against evidence, not a settled truth to act on.

## Verification (exit gate — do not advance until these pass)

- [ ] The assumptions the work rests on are written down explicitly.
- [ ] Every load-bearing assumption was verified against evidence (source, docs, or a run), not
      familiarity.
- [ ] Anything that couldn't be confirmed is marked uncertain and surfaced, not silently trusted.
- [ ] The implementation builds only on confirmed facts; no unverified guess is left load-bearing.
