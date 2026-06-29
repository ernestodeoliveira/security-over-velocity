# Definition of Ready — copy-in checklist

A reusable entry gate to confirm a feature or step is ready to start, before any spec or code.
Copy this into the ticket, the design doc, or the pull-request description and check each box.
The Definition of Ready (DoR) is the mirror of a Definition of Done: DoD proves work is
*finished*; DoR proves work is *safe to begin*. A box that genuinely does not apply should be
marked N/A with a one-line reason, not silently skipped.

## The five gates

- [ ] **Clear spec** — the intent and desired behavior are written down in plain terms the
  requester would recognize, not a reinterpretation. A reader who was not in the conversation
  can tell what is being built and why.
- [ ] **Acceptance criteria defined** — each criterion is concrete and *testable*: a test or
  check can be written directly from it. Replace vague bars ("should be fast," "should work
  well") with exact conditions (a specific response budget, a named user flow, an error
  threshold). Criteria are agreed *before* work starts, not back-filled to match what got built.
- [ ] **Dependencies known** — upstream services, data, access/credentials, approvals, and other
  teams' work that this step relies on are identified, and any blocker is flagged. Nothing
  required to start is unaccounted for.
- [ ] **Edge cases mapped** — the exceptions, empty/large inputs, error paths, permission and
  concurrency cases, and "what happens when this fails" questions are enumerated. Each has a
  decided behavior or is explicitly deferred.
- [ ] **Out-of-scope explicit** — the non-goals for this round are written down by name. Naming
  what is *not* being done now is the cheapest defense against silent scope creep.

## Confidence calibration (the gate before the gate)

- [ ] A **confidence number (0–100%)** that this is the work actually wanted has been stated out
  loud. Advance toward the gates only near **~95%**.
- [ ] The **next-3-questions heuristic** was applied honestly: if you cannot predict the next
  three questions the requester would ask and roughly how they'd answer, the number is too high
  — keep interviewing.

## Closing restate

- [ ] A short read-back was given and confirmed: what is being built, the acceptance criteria,
  and — on its own line — what is **Out of scope** this round.
- [ ] The confirmed intent is ready to hand off to the spec stage.

## Why each gate earns its place

| Gate | What it prevents |
|---|---|
| Clear spec | Building the wrong thing from a half-understood request. |
| Acceptance criteria defined | "Done" becoming a matter of opinion; criteria that describe what got built rather than what was needed. |
| Dependencies known | Starting work that stalls mid-flight on an unmet prerequisite. |
| Edge cases mapped | Shipping a happy-path-only feature that breaks on the first real exception. |
| Out-of-scope explicit | Silent scope creep turning a small step into a large one. |
| Confidence ~95% | Acting on an uncalibrated gut feeling instead of evidence of readiness. |

## Sources

- Definition of Ready (DoR) — backs the entry-gate concept and the contrast with Definition of Done — https://www.atlassian.com/agile/project-management/definition-of-ready — retrieved 2026-06-23 — confidence high
- Walking Through a Definition of Ready (Scrum.org) — backs DoR as a team agreement / readiness checklist and its caution against bureaucracy — https://www.scrum.org/resources/blog/walking-through-definition-ready — retrieved 2026-06-23 — confidence med
- INVEST criteria (Agile Alliance glossary) — backs the readiness qualities (independent, valuable, estimable, small, testable) often used as a DoR — https://agilealliance.org/glossary/invest/ — retrieved 2026-06-23 — confidence high
- Definition of Ready vs Acceptance Criteria — backs "testable, agreed before the sprint, not back-filled" for acceptance criteria — https://www.simpliaxis.com/resources/definition-of-ready-vs-acceptance-criteria — retrieved 2026-06-23 — confidence med
- Common challenges in requirement elicitation — backs "poor requirements is a leading cause of project failure" and the assumption/ambiguity pitfalls — https://caw.tech/5-common-challenges-in-requirement-elicitation/ — retrieved 2026-06-23 — confidence med

### Uncertain / verify before quoting
- The "~39% of project failures from poor requirements" figure (attributed to a PMI Pulse of the Profession report) appears in secondary sources and is paraphrased here only as "a leading cause," not a quoted statistic. Verify against the primary PMI report before citing a specific percentage.
- The "~95% confidence" and "next-3-questions" thresholds are the author's working heuristics for calibration, not figures from a published standard; treat them as practice guidance, not measured values.
