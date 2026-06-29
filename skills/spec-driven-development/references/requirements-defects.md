# Requirements defects — grounding for `spec-driven-development`

> Source-cited so the load-bearing "roughly half of defects originate in requirements" claim is
> grounded, not asserted from memory. Retrieved 2026-06-24.

## The claim and what backs it

The skill leans on one quantified claim: **roughly half of software defects originate in
requirements rather than in code.** This is a widely-cited *industry estimate*, not a
controlled-study constant — the literature places it in a fuzzy ~40–60% band, so the skill keeps
the hedge ("roughly half") and never hardens it to a precise point value.

- Peer-reviewed framing: "Industry data suggests that approximately 50 percent of product
  defects originate in the requirements." — Firesmith, *Common Requirements Problems, Their
  Negative Consequences, and the Industry Best Practices to Help Solve Them*, Journal of Object
  Technology, 6(1), 2007.
- Broader figures that fold in *design* defects (e.g., the ~60% of defects said to "exist by
  design time") describe a different, larger population and are deliberately **not** conflated
  with the requirements-only estimate here.

## Why it matters to the skill

Whatever the exact fraction, the load-bearing point is directional and well-supported: the
largest and cheapest-to-fix class of defects is born *before any code is written* — in the
ambiguity a specification exists to remove. That is the whole reason this skill pins behavior in
a written spec, with acceptance criteria, *before* implementation.

## Sources

- Firesmith, *Common Requirements Problems…*, Journal of Object Technology 6(1) (2007), pp. 17–33 — backs the "≈50% of defects originate in requirements" estimate — http://www.jot.fm/issues/issue_2007_01/column2/ — retrieved 2026-06-24 — confidence high (as an *industry estimate*, not a measured constant)

### Uncertain / verify before quoting
- The "~50%" figure is an industry estimate repeated across practitioner and survey literature,
  not a single controlled measurement. Treat it as a directional magnitude (a ~40–60% band),
  which is exactly why the skill says "roughly half" and not a precise number.
