# Standard change prompt — delegation-brief template

Copy this skeleton, fill every field, and delete the parenthetical hints before sending. The
goal is a *self-contained* brief: it names the files and interfaces, says what is out of scope,
and ends with how the work is verified, so the executor has no gap to fill with a guess. Three
principles govern every field: **self-contained > under-specified**, **specific > vague**, and
**positive > negative** (say what to do *and* the alternative — never a list of bare "don't"s).

Keep it about *this one change*. Where a durable specification or architecture already exists,
*reference* it (with an `@` pointer) rather than restating it — duplicated requirements drift.

---

## TASK: <step id> — <title>

**OBJECTIVE**
(One sentence: what to deliver and why. The "why" lets the executor make choices that fit the
system instead of inventing a shape.)

**CONTEXT**
- Module / area: <which module or package>
- Specification: @<architecture-doc>, @<step-spec> (what this task serves)
- Pattern to follow: @<example-file> (mirror this file's structure and conventions)
- Background the executor cannot infer: <any non-obvious assumption or recent decision>

**REQUIREMENTS** (numbered, each independently testable)
1. <requirement>
2. <requirement>
3. <requirement>
(Numbering lets a reviewer say "requirement 2 isn't met." Each requirement becomes an
acceptance criterion below — if you can't phrase it as testable, it isn't pinned down yet.)

**FILES**

| Must change | Out of scope (do not touch) |
|---|---|
| <path/to/file> | <path or area that stays as-is> |
| <path/to/file> | <…> |

(The out-of-scope column is half of self-containment: without it the executor "helpfully"
refactors adjacent code and widens the review.)

**CONSTRAINTS** (positive form — what to do, plus the alternative)
- Use <the existing X> rather than adding a new package.
- Follow the project's <conventions / lint config / formatting>; <area Y> stays exactly as-is.
- <other boundary>, paired with the wanted behavior.

**EDGE CASES** (unhappy paths the change must handle)
- <empty / null / error input> → <expected behavior>
- <boundary / concurrency / failure mode> → <expected behavior>

**UNCERTAINTY**
If any part of this brief is unclear or underspecified, stop and ask, or research and report
what you find — do not fill the gap with a guess. A surfaced "I don't know" is cheaper than a
confident wrong answer.

**ACCEPTANCE CRITERIA** (= this task's Definition of Done — verifiable)
- [ ] <criterion mapped to requirement 1>
- [ ] <criterion mapped to requirement 2>
- [ ] <criterion mapped to requirement 3>
- [ ] Tests for the new behavior are green.
- [ ] Lint and type checks pass clean.

**VERIFICATION** (how to prove it, not just assert it)
1. Write the failing test first (it should fail for the right reason before the change).
2. Run `<test command>` and `<lint/type command>`.
3. Attack the root cause, not the symptom — if a test is red, fix the cause.
4. Show the evidence: the test output, not a claim that it passes.

**OUTPUT**
Return the diff plus the test/lint output. Stop when the acceptance criteria and the checks
all pass — do not add unrequested features or refactors.

---

## How to use this template (quick checklist)

- [ ] Every field is filled; no parenthetical hint remains.
- [ ] The FILES table has both columns — changes named, out-of-scope fenced.
- [ ] Constraints and edge cases are positive (what to do + the alternative), not bare "don't"s.
- [ ] The acceptance criteria are checkable by a reviewer and include tests + lint/types.
- [ ] The brief ends with a verification step and a stop condition.

## Sources

- Prompt-as-specification / structured prompting maps to spec elements (role→context,
  task→requirement, output→acceptance criteria) — backs the brief skeleton —
  https://www.braingrid.ai/blog/structured-prompting-is-just-a-spec — retrieved 2026-06-23 —
  confidence high.
- "Ambiguous requirements become code quickly, and misunderstandings scale" — backs why an
  under-specified prompt yields confident wrong output (named: Structured-Prompt-Driven
  Development) — https://www.braingrid.ai/blog/structured-prompting-is-just-a-spec —
  retrieved 2026-06-23 — confidence high.
- Positive framing outperforms negative ("tell the model what to do, not what to avoid"; the
  pink-elephant / ironic-process effect) — backs the positive>negative principle —
  https://eval.16x.engineer/blog/the-pink-elephant-negative-instructions-llms-effectiveness-analysis
  — retrieved 2026-06-23 — confidence high.
- Five components of a production prompt (role, goal, constraints, I/O schema, examples) and
  "vague tasks produce vague outputs" — backs requirements/constraints/specificity fields —
  https://www.ilert.com/blog/engineering-reliable-ai-agents — retrieved 2026-06-23 —
  confidence med.

### Uncertain / verify before quoting

- No fixed numeric thresholds are asserted here (e.g., an exact prompt length or component
  count). The five-component framing above is one common convention, not a universal standard —
  treat it as an adaptable example, not a hard rule.
