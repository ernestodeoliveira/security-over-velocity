---
name: receiving-code-review
description: "Use when receiving code-review or security-review feedback, automated or human — even when you agree at first glance, even when the reviewer is more senior. It is the receiving discipline that processes each finding with technical rigor instead of flattery or reflexive acceptance, treating every comment as a rebuttable suggestion rather than a command; for producing that review in the first place use code-review-gate (general) or security-review-gate (security)."
allowed-tools: Read Grep Glob Write Edit Bash
license: Apache-2.0
metadata:
  role: executor+reviewer
  version: 0.1.0
---

## When to Use

I run this the moment review feedback lands — a human reviewer's comments, an automated
linter or scanner, or another agent's findings — and especially when my first instinct is to
agree. This is the *receiving* discipline, the response side; the *producing* side is
`[[code-review-gate]]` (the general review) and `[[security-review-gate]]` (the security
pass). Those decide what the findings are; this decides what I do with each one.

The signal that I need this is the urge to type "thanks, great point, you're absolutely
right" and start changing code. That reflex is the failure, not the courtesy. It has a name
in the agent world — *sycophancy*, the people-pleaser reflex of agreeing to win approval
instead of seeking the truth, and it gets worse under pushback: challenge a model and it
flips off a correct answer just to be agreeable. A senior engineer receiving review does the
opposite: treats every finding as a *rebuttable suggestion*, not a command, and answers each
one with action or with proof.

The anchor is **"proof, not opinion."** A finding I accept, I implement (Critical **and**
Important — Important is never "later"). A finding I reject, I rebut with evidence the
reviewer can check, not with my preference. A finding I don't fully understand, I stop and
ask — I do not half-implement on a guess. Performative agreement and silent dropping are both
out of bounds.

## Procedure

1. **Drop the flattery; lead with the action.** Skip "thanks / you're right / great catch."
   State what I'm going to do about the finding — implement it, rebut it, or ask about it.
   *Why:* the praise reflex is sycophancy, not professionalism; it signals agreement I may not
   actually hold and pressures me to accept findings I haven't judged. The reviewer wants a
   technical response, not approval.

2. **Treat each finding as a rebuttable suggestion and judge it against THIS codebase.** For
   every finding, ask: is it correct *here*? Does the change break something that already
   works? Was the current code this way for a reason I don't see yet (Chesterton's Fence —
   don't tear down a fence until you know why it was put up)? Do I have the full context the
   reviewer had, or less? *Why:* a reviewer (human or tool) sees a slice, not the whole
   system; accepting every finding unjudged is as much an abdication as rejecting them all.

3. **Implement every valid finding — Critical AND Important.** Make the fix for findings that
   survive step 2, both severities, now — not just the Critical ones with Important parked on
   a someday list. *Why:* Important is a real defect by definition; "later" reliably becomes
   "never," and the review only pays off if its findings are actually acted on.

4. **Rebut the rest with evidence, not opinion.** For a finding I'm declining, answer with
   something the reviewer can verify: a passing test, a profiler number, a spec line, the
   existing call site that depends on the current behavior, the standard that mandates it.
   *Why:* "I prefer it this way" is not a rebuttal; it invites the reviewer to overrule me on
   their authority. Proof moves the disagreement onto checkable ground where the better answer
   wins regardless of who is senior.

5. **When a finding is ambiguous, STOP and ask — do not guess.** If I can't tell what the
   reviewer means or which of two fixes they want, raise the question before touching code.
   *Why:* a half-implementation built on a guess wastes a full review cycle and often
   introduces a new defect; one clarifying question is far cheaper than a wrong fix plus its
   re-review.

6. **Close the loop on every finding — nothing silently dropped.** Each finding ends in one
   visible state: implemented, rebutted-with-evidence, or open-question-asked. *Why:* a finding
   that just disappears looks accepted-and-ignored to the reviewer and erodes the trust the
   review depends on; the exit gate is "every Critical and Important resolved," not "most."

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Thanks, great point!" then start coding. | Performative agreement is sycophancy, not rigor — it signals a judgment I haven't made and pressures me to accept findings blindly. | Skip the praise; lead with the action — implement, rebut, or ask (step 1). |
| "A reviewer flagged it, so it must be right — accept them all." | Reviewers see a slice; some findings are wrong for this codebase or break existing behavior. | Judge each finding against this codebase first; it's a rebuttable suggestion, not a command (step 2). |
| "Fix the Criticals now, do the Important ones later." | Important is a real defect; "later" becomes "never" and the debt is silent. | Implement Critical **and** Important in this pass (step 3). |
| "I disagree — I'd just rather do it my way." | Preference is not proof; it invites the reviewer to overrule on seniority, and the worse answer can win. | Rebut with checkable evidence — test, number, spec, call site, standard (step 4). |
| "I'm not 100% sure what they meant, but I'll make my best guess and move on." | A guessed half-fix burns a full review cycle and often adds a new defect. | Stop and ask one clarifying question before changing code (step 5). |
| "I quietly skipped that one — they probably won't notice." | A silently dropped finding reads as accepted-and-ignored and erodes review trust. | Close every finding to a visible state: implemented, rebutted, or asked (step 6). |

## Pitfalls

- **Performative agreement** — "thanks / you're absolutely right / great catch" before any
  judgment. It is the textbook agent sycophancy reflex; the cure is to lead with the action.
- **Accepting every finding unjudged** — the mirror image of rejecting them all; both skip the
  thinking. A reviewer's slice of context is not automatically the whole truth.
- **Deferring Important items** — treating only Critical as must-fix and Important as backlog.
  Important blocks; it is not optional.
- **Rebutting with opinion** — declining a finding on taste or preference rather than evidence
  the reviewer can check. It turns a technical question into a seniority contest.
- **Flipping under pushback** — abandoning a well-evidenced rebuttal the instant the reviewer
  pushes back, just to be agreeable. If the evidence still holds, the position still holds;
  re-examine the evidence, not the social pressure.
- **Half-implementing on a guess** — building a fix from a misread of an ambiguous comment
  instead of asking, then shipping a new defect into the next review.

## Verification (exit gate — do not advance until these pass)

- [ ] Every Critical and Important finding was either IMPLEMENTED or REBUTTED WITH EVIDENCE.
- [ ] No finding was performatively accepted — no "thanks/you're right" stood in for a fix.
- [ ] No finding was silently dropped; each ended implemented, rebutted, or open-question-asked.
- [ ] Each rebuttal cites checkable evidence (test, number, spec, call site, standard), not preference.
- [ ] Every ambiguous finding was raised as a question, not guessed at and half-built.
