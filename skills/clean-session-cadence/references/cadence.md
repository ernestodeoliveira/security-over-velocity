# Cadence grounding — reference for `clean-session-cadence`

> The named practices this skill leans on, each cited to an authoritative, vendor-neutral source
> so nothing load-bearing rests on memory. Retrieved 2026-06-24. The skill uses each as a *named
> concept*; the citations are provenance, not third-party authority for the methodology itself.

## Thin vertical slices

A vertical slice is a thin, end-to-end piece of functionality that cuts through every layer
(from interface down to data) and delivers something working on its own, rather than building one
horizontal layer at a time. Slicing this way keeps each unit small, independently shippable, and
independently discardable — which is what lets a single slice fit in one lean working session and
makes a wrong slice cheap to throw away.

## Context window as a finite, scarce resource

A model's context window is bounded, and as it fills, two things happen: every turn is billed for
the resident tokens, and the model's effective use of that context degrades — relevant detail
competes with accumulated noise. Persisting the plan to a durable artifact and re-basing onto a
fresh session keeps the working window small, which both lowers per-turn cost and preserves the
quality of reasoning. This is why the skill treats context as a budget to manage, not a free
resource.

## The research → plan → implement cadence

Working a slice as research first, then a written plan, then implementation against that plan is
this methodology's own working cadence — a separation-of-concerns discipline applied to sessions
rather than to modules. It is presented as practice guidance, not as an externally-defined,
named framework; the value is the separation (the reasoning lives in the artifact, distinct from
the implementation that consumes it), not any particular label.

## Sources

- Vertical slice / story splitting — thin end-to-end increments instead of horizontal layers —
  https://www.agilealliance.org/glossary/incremental-development/ ,
  https://scaledagileframework.com/story/ — retrieved 2026-06-24 — confidence high
- Context window as a finite resource, and degradation as it fills — the rationale for keeping the
  working window lean — https://www.ibm.com/think/topics/context-window — retrieved 2026-06-24 — confidence high

### Notes
- The "research → plan → implement" cadence and the "persist the plan as a durable artifact"
  practice are this methodology's own framing and are *not* attributed to any third party. The
  numeric reset heuristic (~40–60% context) is a calibration heuristic, not a measured threshold —
  see the skill body.
