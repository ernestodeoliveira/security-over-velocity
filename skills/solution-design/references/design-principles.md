# Design principles — grounding for `solution-design`

> The named principles this skill leans on, each cited to an authoritative, vendor-neutral
> source so nothing load-bearing rests on memory. Retrieved 2026-06-24. The skill uses each as a
> *named concept*; the citations here are provenance, not third-party authority for the
> methodology itself.

## YAGNI (You Aren't Gonna Need It)

A principle that arose from Extreme Programming: build for the requirement in front of you,
defer the speculative — "Always implement things when you actually need them, never when you
just foresee that you need them." It governs *delaying speculative implementation*, not skipping
good design: it "does not apply to effort to make the software easier to modify," so it is never
a license for a hack or for neglecting code health.

## ATAM (Architecture Tradeoff Analysis Method)

A method developed at Carnegie Mellon's Software Engineering Institute for evaluating a software
architecture relative to quality-attribute goals — modifiability, security, performance,
availability, and so on — and for revealing how those goals "trade off against each other"
(improving one often worsens another). It is the formal backing for this skill's "score the
approaches on explicit, competing axes" step.

## Reversibility — two-way vs one-way doors (Type 1 / Type 2 decisions)

Decisions split into reversible ("two-way door") and effectively-irreversible ("one-way door")
choices. Irreversible decisions "must be made methodically, carefully, slowly"; reversible ones
"can and should be made quickly" with a lighter-weight process. That is why this skill scales
deliberation effort to reversibility rather than to diff size.

## The technical-debt quadrant

Technical debt classifies along two orthogonal axes — *deliberate vs inadvertent* and *prudent
vs reckless*. Deliberate-and-prudent debt (named, owned, with a payoff plan) is a legitimate
strategy; reckless or silent debt is the failure mode. This backs the skill's "if a shortcut is
the right call, make it conscious debt with an owner and a removal trigger" step.

## Sources

- YAGNI — definition and Extreme Programming origin; "delaying implementation, not skipping design" — https://martinfowler.com/bliki/Yagni.html , http://wiki.c2.com/?YouArentGonnaNeedIt , https://en.wikipedia.org/wiki/Yagni — retrieved 2026-06-24 — confidence high
- ATAM — Architecture Tradeoff Analysis Method® Collection, Software Engineering Institute, Carnegie Mellon — evaluating architectures against competing quality attributes — https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/ — retrieved 2026-06-24 — confidence high
- Reversible vs irreversible decisions ("two-way / one-way door", a.k.a. Type 1 / Type 2) — Amazon.com 2015 Letter to Shareholders, filed with the U.S. SEC (Form 8-K, EDGAR accession 0001193125-16-530910, Exhibit 99.1) — https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm — retrieved 2026-06-24 — confidence high
- Technical-debt quadrant — the deliberate/inadvertent × prudent/reckless framing — https://martinfowler.com/bliki/TechnicalDebtQuadrant.html — retrieved 2026-06-24 — confidence high

### Notes
- These are cited as the documented origins of each *named concept*, vendor-neutral and used as
  adaptable engineering principles — not as endorsements of any product or person. The skill's
  body names only the concepts; it does not attribute its own methodology to any third party.
