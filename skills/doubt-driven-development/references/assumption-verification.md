# Assumption verification — grounding & sources

Provenance for the framings in `SKILL.md`. The body avoids unsourced numbers; the qualitative
claims it relies on are cited here.

## Confirmation bias is a documented hazard in software work

Engineers tend to seek evidence that confirms an initial belief and under-weight disconfirming
evidence — in testing, this shows up as designing checks that confirm expected behavior rather than
ones that could reveal failure. The body's countermeasure (actively look for the observation that
would *disprove* the assumption) follows directly.
- Source: "Cognitive Biases in Software Engineering: A Systematic Mapping Study" —
  https://arxiv.org/pdf/1707.03869 (retrieved 2026-06-24)

## Verify before you assert

The core stance: do not claim something works, is true, or will hold until you have observed
evidence, not just reasoned about it. This is the same evidence-before-assertion discipline that
`[[spec-driven-development]]` and `[[test-driven-development]]` apply to acceptance criteria and
behavior, turned toward the assumptions a change is built on.

## Why early verification is cheap (cone of uncertainty, qualitatively)

Uncertainty is widest at the start of a piece of work and narrows as decisions remove unknowns;
verifying an assumption early (a doc read, a quick query, a one-line experiment) is far cheaper
than discovering it was wrong after layers of work depend on it. The body keeps this qualitative —
no fixed multiplier is asserted — because published ranges vary by context.
- Background: the "cone of uncertainty" framing in software estimation —
  https://devtimate.com/blog/the-cone-of-uncertainty-in-software-estimation (retrieved 2026-06-24)

## Assumption mapping (a technique, optional)

A lightweight way to prioritize which assumptions to verify: sort them by how *load-bearing* they
are and how *confident* you are, and spend verification effort on the load-bearing, low-confidence
ones first. Useful when there are many assumptions and limited time.
- Background: https://maze.co/blog/assumption-mapping/ (retrieved 2026-06-24)

## Note on numbers

Widely-cited figures exist for "share of defects originating in requirements" and "defect-detection
rates of formal inspections", but their primary sources are inconsistent across the literature, so
the body does not state them as thresholds. They are calibration intuition, not measured gates.
