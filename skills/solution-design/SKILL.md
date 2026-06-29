---
name: solution-design
description: "Use when facing any non-trivial change before coding, while still in the plan — even when one obvious solution that 'works' already exists, or the change feels too small to deserve options. It weighs two or three viable approaches against explicit trade-offs and records the chosen design and its reasoning, so the change ships as the best fit rather than the first that compiles or the most gold-plated; for pinning the resulting behavior into acceptance criteria, use spec-driven-development instead, and for the problem-framing that precedes it, use discovery-and-definition-of-ready."
allowed-tools: Read Grep Glob Write
license: Apache-2.0
metadata:
  role: planner
  version: 0.1.0
---

## When to Use

I reach for this the moment a change is non-trivial and I'm still in the plan, before a line of
implementation exists. The trap I'm guarding against is real: there is almost always one obvious
approach that "works," and the path of least resistance is to type it out. This skill forces me to
slow down for exactly as long as it takes to lay two or three viable approaches side by side, weigh
them on explicit axes, and write down which I chose and *why* — so the design that ships is the one
that fits the real requirement, not the first that compiled and not the most elaborate I could
dream up.

This is the **HOW** stage. It is not `[[discovery-and-definition-of-ready]]`, which frames the
*problem* and decides whether the work is even ready to start; by the time I'm here the problem is
understood. It is not `[[spec-driven-development]]`, which pins the *WHAT* — the observable behavior
and acceptance criteria — once the approach is settled. And it is not the recording step itself: the
decision I produce here later lives as an ADR (`[[documentation-and-adrs]]` covers that side). My job
is the middle: alternatives, trade-offs, and the choice.

The two anchors I lean on. First, **YAGNI** (You Aren't Gonna Need It, from Extreme Programming):
build for the requirement in front of me, defer the speculative. YAGNI is about *delaying
implementation, not skipping good design* — it is never an excuse for a hack. Second, the
**reversibility** lens (two-way-door vs one-way-door decisions): a cheaply-reversible choice deserves
minutes of analysis, an effectively-irreversible one deserves real deliberation. When I do take a
shortcut, I make it a conscious, documented decision with an owner and a removal trigger — *prudent*
deliberate debt on the technical-debt quadrant, never a silent reckless default.

The named principles I lean on here — YAGNI, the two-way/one-way-door reversibility lens, the
technical-debt quadrant, and ATAM behind the trade-off axes — are cited with sources in
`references/design-principles.md`.

## Procedure

1. **Generate two or three genuinely viable approaches.** Not one approach plus two strawmen —
   each must be something I could actually ship. Sketch the obvious one, then deliberately push for
   a simpler one and/or a more robust one. *Why:* a single option is a decision already made under
   the disguise of analysis; the act of naming real alternatives is what surfaces the trade-offs that
   were invisible while there was only one path.
2. **Weigh them across explicit axes.** Score each approach on simplicity, maintainability, blast
   radius (how much existing code/behavior it touches), reversibility (two-way door vs one-way door),
   and cost (build + run + operate). Write the comparison down — a short table beats a paragraph.
   *Why:* naming the axes turns "I have a gut feeling" into something a reviewer can check and a
   future reader can reconstruct; competing qualities trade against each other, so the winner is only
   meaningful relative to stated criteria (this is the discipline behind formal methods like ATAM).
3. **Pick the best fit for the REAL requirement.** Choose against the actual need defined upstream —
   not the first that compiles (a hack), and not the most gold-plated (over-engineering for a future
   that may never arrive). Let reversibility set the bar: spend minutes on a two-way-door choice,
   deliberate hard on a one-way-door one. *Why:* the first-that-works option optimizes for my time
   today and pays in maintenance forever; gold-plating spends today's budget on speculative needs —
   YAGNI says defer those until they're real.
4. **Record the choice and the WHY.** Capture the alternatives considered, the axes, and the
   reasoning for the winner — in the plan now, promoted to an ADR when the decision is consequential
   (`[[documentation-and-adrs]]` is where that lives). *Why:* an unrecorded design decision is
   indistinguishable six months later from an accident; the *rejected* options are the most valuable
   part of the record, because they stop the team from relitigating settled ground or quietly
   reintroducing a discarded approach.
5. **If a shortcut is the right call, make it conscious debt — never a silent default.** Name the
   shortcut explicitly, attach an owner and a concrete removal trigger (a date, a load threshold, a
   downstream feature that forces the cleanup), and record it alongside the design. *Why:* deliberate,
   prudent debt that's written down with a payoff plan is a legitimate strategy; the same shortcut
   taken silently becomes permanent because nobody remembers it was a shortcut — that's how reckless
   debt accrues invisibly.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "One solution already works — just build it." | The first approach that compiles optimizes for today's typing time and locks in costs nobody compared; the cheaper or sturdier option was never seen. | Generate two or three viable approaches and compare them on the axes before committing (steps 1–2). |
| "This change is too small to need options." | "Small" is about diff size, not blast radius or reversibility; a tiny change can be a one-way door (a schema or public-interface choice). | Size the change by blast radius and reversibility, not line count; a one-way door earns the full pass (step 2). |
| "Build it the robust, future-proof way while I'm in here." | Gold-plating spends today's budget on requirements that may never arrive and adds maintenance weight forever. | Pick the best fit for the *real* requirement and defer the speculative — YAGNI (step 3). |
| "I'll just take the quick path and clean it up later." | An undocumented shortcut has no owner and no trigger, so "later" never comes and it silently becomes permanent. | Make it conscious debt: name it, assign an owner, set a concrete removal trigger, record it (step 5). |
| "I picked the design; the reasoning is in my head." | An unrecorded decision can't be reviewed, and the rejected options get quietly reintroduced or relitigated. | Record the alternatives, axes, and the why in the plan / an ADR (step 4). |

## Pitfalls

- **The disguised single option** — presenting one real approach next to two strawmen looks like
  analysis but is a decision already made; the alternatives have to be genuinely shippable.
- **Analysis paralysis on a two-way door** — agonizing over a cheaply-reversible choice wastes the
  deliberation budget that a one-way-door decision actually needs; let reversibility scale the effort.
- **YAGNI as an excuse for a hack** — deferring *speculative* work is YAGNI; skipping the design the
  current requirement genuinely needs is just a shortcut wearing YAGNI's name.
- **Debt without a trigger** — "we'll revisit this" with no owner and no concrete condition is
  reckless debt; prudent debt names exactly what will force the cleanup.

## Verification (exit gate — do not advance until these pass)

- [ ] The plan shows two or three genuinely viable approaches considered (not one plus strawmen).
- [ ] Each approach is compared across explicit axes (simplicity, maintainability, blast radius, reversibility, cost).
- [ ] The chosen design has a written justification tied to the real requirement — neither the first-that-compiles nor a gold-plated build.
- [ ] Every shortcut taken is a documented decision with a named owner and a concrete removal trigger; there is no silent default.
- [ ] The decision and its reasoning are recorded where the team will find them (the plan now, an ADR when consequential).
