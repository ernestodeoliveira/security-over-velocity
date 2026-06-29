# Definition of Done — exit checklist (§4.1 DoD)

A reusable, copy-in Definition of Done. Paste it into the **always-loaded agent rules** (e.g.,
`CLAUDE.md` / `AGENTS.md`) so it is present every run, and back it with the deterministic gates so
it is enforced, not merely remembered. The Definition of Done is the team-wide commitment for what
"done" means: the quality standard the increment is measured against, applied at the **PR/step
boundary** — not per commit (commits stay atomic, including a test-first red commit).

How to read the list:
- **Always**: applies to every PR/step.
- **Conditional**: applies *whenever its condition holds* — conditional means **required when the
  condition is true**, never "optional."
- Each box needs **evidence**, not a feeling: a pointer to a passing run, a resolved review, a met
  criterion, or a recorded decision.

## Copy-in checklist

```markdown
### Definition of Done (PR / step exit gate — not per commit)

- [ ] Code review: no open Critical or Important findings.                      [Always]
- [ ] Security review: no open Critical or Important findings.                  [Always]
- [ ] Test suite green, including the test that failed first.                   [Always]
- [ ] Every acceptance criterion for the step is met (evidence per criterion).  [Always]
- [ ] Lint clean.                                                               [Always]
- [ ] Type-check clean.                                                         [Always]
- [ ] Docs / decisions (ADR) updated when a decision was made.                  [Conditional: a decision was made]
- [ ] Observability present — logs, metrics, tracing.                           [Conditional: code runs in production]
- [ ] Reversible change — compatible/reversible migration, failure paths handled. [Conditional: touches data or live behavior]
- [ ] No silent shortcut: every trade-off is a documented ADR or tracked debt
      with a named owner and a removal trigger.                                 [Always]

This checklist lives in the always-loaded rules and is locked by the deterministic gates.
PR is generated only after every applicable box is checked.
```

## Notes on each item

- **Code review / security review clean.** This gate *verifies the result* of those passes; it
  does not run them. "Clean" means no open Critical or Important — Important is a real defect, not
  a deferrable nicety.
- **Tests green, including the test that failed first.** The test that originally reproduced the
  bug or drove the feature must now pass, proving the change does what it claims.
- **Acceptance criteria met.** Acceptance criteria are per-step/story; the DoD is the cross-cutting
  standard. Both hold at the boundary — point to evidence for each criterion.
- **Lint + type-check clean.** Mechanical, automatable signals; if they're red, the step isn't done.
- **Docs / decisions (ADR).** When a decision was made, record it as an Architecture Decision
  Record so the *why* survives. No decision this step → this item does not apply (a deliberate,
  true call).
- **Observability.** Code that runs in production needs logs, metrics, and tracing sufficient to
  see it working and to debug it when it isn't.
- **Reversible change.** Migrations are compatible/reversible (e.g., expand-contract), and failure
  paths are handled, so the change can be rolled back without a data emergency.
- **No silent shortcut.** Every trade-off is visible: an ADR (a conscious decision) or tracked debt
  with an owner and a removal trigger. A trade-off nobody wrote down is permanent debt.

## Where it lives

A Definition of Done kept only in an on-demand doc is the one nobody opens; under deadline it is
quietly forgotten. Keep it in the always-loaded rules **and** locked by the deterministic gates so
it actually fires at the boundary.

## Sources

- The Definition of Done (Scrum Guide 2020 commitment to the Increment) — backs the "DoD as the increment's quality-standard commitment / exit gate" framing — https://www.scrum.org/resources/what-definition-done — retrieved 2026-06-23 — high
- Definition of Done vs Acceptance Criteria vs Definition of Ready (exit gate vs entry gate vs per-story measure) — backs the DoR/AC/DoD distinction and the "exit gate" role — https://www.techtarget.com/searchsoftwarequality/tip/How-to-compare-acceptance-criteria-vs-definition-of-done — retrieved 2026-06-23 — high
- DoD enforcement in PR gates rather than documentation alone (visibility, consistency, no premature merge) — backs "lives in always-loaded rules + locked, not only in a doc" — https://github.com/platisd/definition-of-done — retrieved 2026-06-23 — med

### Uncertain / verify before quoting

- Exact item wording (e.g., the specific lint/type-check or observability phrasing) is the
  author's own methodology (§4.1), not a quotation from any standard — adapt the list to the
  team's actual stack and standards before adopting.
