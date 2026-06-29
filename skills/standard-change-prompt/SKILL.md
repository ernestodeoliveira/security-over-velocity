---
name: standard-change-prompt
description: "Use when writing any request for an executor or subagent, even when the task seems simple enough to send in one sentence — a one-line ask leaves gaps the executor fills with a confident guess. It produces a self-contained, verifiable delegation brief that leaves no decision to invention; for the planning/verifying role split that issues and checks these briefs, use orchestrator-executor, and for the durable spec a brief points back to, use spec-driven-development."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this every time I'm about to hand work to an executor or subagent — and the
temptation I refuse is "this one's small, I'll just describe it in a sentence." A one-line
prompt forces the executor to fill the unstated gaps, and it fills them with a confident
guess, not a question. So before I dispatch anything I package the change into a brief that is
*self-contained*: names the files and interfaces, says what is out of scope, and ends with how
the work gets verified. The brief leaves no decision to invention.

This is the brief *format* — the document I write per task. It is not the role split that
issues and checks these briefs (that's `[[orchestrator-executor]]`), and it is not the
durable spec the brief points back to (that's `[[spec-driven-development]]`); a good brief
references that spec rather than restating it. The anchor is three principles I lean on every
time: **self-contained > under-specified**, **specific > vague**, and **positive > negative**
— I say what to do and the alternative, not just a list of "don't"s. The full copy-and-fill
template lives in `assets/standard-prompt.md`.

## Procedure

1. **Open with OBJECTIVE and CONTEXT.** One sentence on what to deliver and why, then the
   context the executor needs: which module, the architecture and step-spec it serves, and a
   named example file to follow the pattern of. *Why:* an executor that knows the *why* and
   has a pattern to mirror makes choices that fit the system; one that only has a verb invents
   its own shape, and the mismatch surfaces late, in review.
2. **List REQUIREMENTS as numbered, testable statements.** Number each one so a reviewer (and
   the executor) can point at "requirement 3 isn't met." *Why:* prose hides requirements
   inside clauses; a vague ask produces a vague result, and a numbered list is what later
   becomes the acceptance criteria — you can't verify what you didn't pin down.
3. **State the FILES that must change and what is OUT OF SCOPE.** Name the files (or the
   interface) to touch, and explicitly fence off everything else. *Why:* naming scope is half
   of self-containment — without an out-of-scope line the executor "helpfully" refactors
   adjacent code, widening the blast radius and the review.
4. **Set CONSTRAINTS and EDGE CASES in positive form.** Say what to do *and* the alternative —
   "use the existing HTTP client" beats "don't add packages"; pair each "don't touch X" with
   "X stays as-is." Then list the unhappy paths the change must handle. *Why:* a bare negative
   makes the model process the very thing you want avoided (the pink-elephant effect) and
   leaves it without a target; the positive form names the target, and naming edge cases up
   front stops the executor from quietly skipping them.
5. **Handle UNCERTAINTY explicitly: instruct "if unclear, ask or research — don't guess."**
   Give the executor permission, in writing, to stop and say "I don't know" rather than fill a
   gap. *Why:* the worst failure mode is a confident wrong answer to an ambiguity you could
   have resolved in one message; an instruction to surface uncertainty converts a silent guess
   into a cheap question.
6. **Write ACCEPTANCE CRITERIA and a VERIFICATION step.** The AC *is* the task's Definition of
   Done — verifiable criteria, tests green, lint and types clean. The verification step is the
   how: write the failing test first, run the named test command, attack the root cause (not
   the symptom), and show the evidence. *Why:* a brief without a checkable end has no
   stopping condition; the executor declares victory by feel. The acceptance criteria are the
   contract that makes "done" objective.
7. **Close with OUTPUT and a stop condition.** State the deliverable (the diff plus the test
   output) and when to stop: when the AC and the checks pass. *Why:* a defined output and stop
   condition prevent both under-delivery and gold-plating — the executor knows exactly what to
   return and exactly when the job is finished.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "It's a one-liner — just send the sentence." | A free-text prompt leaves gaps the executor fills with a confident guess; the misunderstanding scales straight into code with no human step to catch it. | Fill the whole brief skeleton, however small the task (steps 1–7). |
| "I'll describe what I want; verification is obvious." | With no verifiable check the executor declares "done" by feel and you discover the gap in review. | Write numbered acceptance criteria plus a verification step that ends in shown evidence (step 6). |
| "Listing don'ts is faster than spelling out the wanted behavior." | Negative-only framing makes the model surface the very thing to avoid and gives it no target to hit. | Say what to do *and* the alternative; pair each boundary with the positive form (step 4). |
| "I'll let the executor figure out the ambiguous part." | An unflagged ambiguity becomes a confident wrong answer instead of a one-message question. | Add the uncertainty clause: if unclear, ask or research — don't fill the gap with a guess (step 5). |
| "Scope is implied by the task title." | Without an explicit out-of-scope line the executor refactors adjacent code and inflates the review. | Name the files to change and fence off everything else (step 3). |

## Pitfalls

- **Free-text prompt** — a paragraph of intent with no structure is the default failure mode;
  the missing sections are exactly where the executor guesses.
- **No verifiable check** — "make it work" has no exit gate; without acceptance criteria and a
  test command, "done" is a feeling, not a fact.
- **Negative-only framing** — a wall of "don't" leaves no target and triggers the very behavior
  you wanted suppressed; always pair the boundary with the positive alternative.
- **Filling uncertainty with a guess** — the executor that invents an answer to an unstated
  question is worse than one that asks; the brief must license "I don't know / let me ask."
- **A brief that restates the spec instead of pointing to it** — duplicate the durable spec and
  the two drift; reference `[[spec-driven-development]]` and keep the brief about *this* change.

## Verification (exit gate — do not advance until these pass)

- [ ] The brief has every section: objective, context, requirements, files + out-of-scope,
      constraints, edge cases, uncertainty clause, acceptance criteria, verification, output.
- [ ] Out-of-scope is explicit — the brief names the files to change and fences off the rest.
- [ ] The acceptance criteria are verifiable (a reviewer can check each one) and include tests
      green plus lint and types clean.
- [ ] Constraints and edge cases are framed positively — each boundary is paired with what to
      do instead.
- [ ] The brief licenses uncertainty: if unclear, ask or research rather than guess.
- [ ] The brief ends with a verification step and a stop condition, not with an open-ended ask.

See also: `[[orchestrator-executor]]` is the role split that issues and verifies these briefs;
`[[spec-driven-development]]` is the durable spec a brief references rather than restates.
