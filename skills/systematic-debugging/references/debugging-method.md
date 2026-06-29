# Debugging method — grounding & sources

Version-neutral provenance for the named techniques and anti-patterns in `SKILL.md`. The body
stays tool-agnostic; the citations live here so a reader can verify each load-bearing claim.

## Reproduce-then-isolate, and the minimal reproducible example (MRE)

Reducing a failure to the smallest input/code/config that still triggers it both removes false
suspects and frequently surfaces the cause directly. Producing an MRE "frequently leads to
finding the root cause of the issue and a proper fix."
- Source: "Why you should care about minimal reproducible examples", blog.3d-logic.com, 2024-05-09 — https://blog.3d-logic.com/2024/05/09/why-should-you-care-about-minimal-reproducible-examples-and-how-to-create-one/ (retrieved 2026-06-24)

## Bisection (binary search over the change history or input space)

Binary search locates the change that introduced a regression in logarithmic time — ~10 steps
over 1000 commits instead of ~500 linear checks. The version-control mechanism (`git bisect`)
is covered in `[[git-workflow-and-versioning]]`; the underlying idea is a general isolation
tactic, equally applicable to halving an input until the failing element remains.
- Source: git-bisect documentation — https://git-scm.com/docs/git-bisect (retrieved 2026-06-24)
- Source: "Bisecting", research!rsc — https://research.swtch.com/bisect (retrieved 2026-06-24)

## Hypothesis-driven debugging (scientific method applied to a defect)

State a falsifiable hypothesis about the fault, predict what you'd observe if it holds, run the
smallest experiment that checks it, and iterate on the result. This is the disciplined
alternative to changing code at random.
- Background: root-cause analysis for bug tracking — https://bugasura.io/blog/root-cause-analysis-for-bug-tracking/ (retrieved 2026-06-24)

## Anti-pattern: shotgun debugging

Making undirected, scattered code modifications in the hope something works. It lacks root-cause
investigation, has a high failure rate, and tends to introduce new bugs.
- Source: "Shotgun debugging", Wikipedia — https://en.wikipedia.org/wiki/Shotgun_debugging (retrieved 2026-06-24)

## Hazard: confirmation bias

Engineers tend to seek evidence that confirms an initial hypothesis and under-weight
disconfirming evidence; this is a documented hazard in testing and debugging, mitigated by rigor,
detailed specifications, and the presence of executable checks. The countermeasure in the body is
to actively look for the observation that would *disprove* the current theory.
- Source: "Cognitive Biases in Software Engineering: A Systematic Mapping Study" — https://arxiv.org/pdf/1707.03869 (retrieved 2026-06-24)
- Background: confirmation bias in testing (Springer) — https://link.springer.com/chapter/10.1007/978-3-662-11334-9_9 (retrieved 2026-06-24)

## Note on the procedure ordering

An earlier draft placed "write the reproducing test" late in the sequence. The reproducing test
is most useful captured during isolation — it both pins the failure as evidence and becomes the
regression guard — so the body writes the failing test *before* the fix and confirms it green
*after*. This mirrors the red→green spine of `[[test-driven-development]]`, applied to repair.
