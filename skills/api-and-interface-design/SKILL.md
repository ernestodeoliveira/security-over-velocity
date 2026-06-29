---
name: api-and-interface-design
description: "Use when creating or changing any API, public schema, event payload, module boundary, or library signature that something else will call — a new /v2 endpoint, a partner webhook shape, an SDK method, an exported function — even when it 'seems internal and no one else uses it'. It designs the contract for its future callers so the surface stays small, evolves through additive and versioned change, and ships with tests that hold the promise; under Hyrum's Law every observable behavior eventually becomes someone's dependency, so the moment to get the boundary right is before it has users. For weighing competing designs at the system level, that's solution-design; for recording the chosen one as an ADR, that's documentation-and-adrs."
allowed-tools: Read Grep Glob Write Edit Bash
license: Apache-2.0
metadata:
  role: planner+executor
  version: 0.1.0
---

## When to Use

I reach for this whenever I'm about to define or alter a boundary that something else calls
across — an HTTP endpoint, a message schema, an exported function, a plugin interface, a config
format. The trap I'm guarding against is treating the interface as a side effect of the
implementation: shipping whatever the first version happened to expose, then discovering later
that callers depend on every accident of it. So I design the contract deliberately, for the
people who will build on it, before it hardens.

The discipline that makes this matter is **Hyrum's Law**: with enough callers, *every* observable
behavior of an interface — including the ones I never documented — becomes something, somewhere,
relies on. That's why a small, explicit surface and additive, versioned evolution aren't
niceties; they're what keeps me able to change the thing at all. I treat "it's internal" with
suspicion, because internal interfaces grow cross-team callers and become just as expensive to
break. The version-specific grounding — Hyrum's Law, Semantic Versioning, data minimization,
consumer-driven contract testing — is in `references/contract-evolution.md`.

This sits between two neighbors: `[[solution-design]]` weighs competing approaches *before* I
settle on one, and `[[documentation-and-adrs]]` records the decision once made. My job is the
boundary itself — its shape, its commitments, and how it's allowed to change.

## Procedure

1. **Define the contract before the implementation — inputs, outputs, errors, and invariants.**
   Write down what a caller may rely on and what counts as a failure, as the design rather than an
   afterthought. *Why:* the contract is exactly what callers couple to; pinning it first makes the
   boundary a deliberate choice instead of whatever the first implementation leaked.
2. **Minimize the observable surface — expose only what callers need.** Keep internal models,
   database field names, and incidental behaviors off the boundary; map an explicit response shape
   instead of serializing internals straight out. *Why:* under Hyrum's Law a smaller surface is
   simply less that can become a dependency and less I can break later — data minimization is a
   design lever, not just a privacy one.
3. **Prefer additive, backward-compatible change; introduce a new version when you can't.** Add new
   fields and endpoints beside the existing ones; when a change genuinely must break, stand up a
   new version rather than mutate the live one. *Why:* additive change keeps current callers
   working for free, while a breaking change with no version forces every consumer to migrate in
   lockstep — and they find out in *their* production, not mine.
4. **Document the contract's commitments and its deprecations, each with a removal trigger.** State
   what's supported, what's deprecated, and the concrete date or condition for sunset. *Why:*
   "deprecated" with no sunset leaves callers unable to plan and the old surface lives forever; a
   stated trigger turns removal into a scheduled, communicated event instead of a surprise outage.
5. **Cover the contract with tests that exercise it the way a caller would.** Pin the documented
   inputs, outputs, and errors in tests — consumer-driven where practical — so a change that
   violates the promise fails CI. *Why:* the documented shape proves nothing on its own; a test
   against the contract is the evidence that an "obviously safe" edit didn't quietly break a caller.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Just return the database row / internal object directly." | It couples the API to the schema; a later migration silently breaks every caller (Hyrum's Law). | Map an explicit response shape and keep internal models off the boundary (step 2). |
| "Rename or drop the field now — it's probably unused." | At scale, undocumented behaviors are already dependencies; the break surfaces in a caller's production. | Make the change additive, or ship a new version with a deprecation window (step 3). |
| "Mark it deprecated, we'll remove it eventually." | A deprecation with no sunset date leaves callers unable to plan and the old surface never dies. | State a concrete removal trigger — date or condition — at the moment you deprecate (step 4). |
| "The interface is documented — that's enough." | Documentation isn't enforced; an edit that violates it passes review and breaks callers anyway. | Add a contract test that fails CI when the documented behavior changes (step 5). |
| "It's an internal module, the design can be loose." | Internal interfaces accumulate callers across teams and become just as costly to change. | Design every called boundary for its consumers from the first version (step 1). |

## Pitfalls

- **Leaking the internal model** — exposing the storage shape as the API shape ties the contract
  to your migrations; the safe move is a separate response schema with an explicit mapping.
- **Unversioned breaking change** — removing or restructuring a field with no version bump or
  deprecation window; callers discover it only when their integration fails.
- **A contract with no test** — changes that look safe at implementation time violate caller
  expectations; only a test against the contract catches that before deployment.
- **Deprecation without a date** — "deprecated" as a permanent limbo; without a removal trigger the
  surface area only ever grows.
- **Assuming undocumented means unused** — Hyrum's Law says otherwise; treat every observable
  behavior as something a caller may already depend on.

## Verification (exit gate — do not advance until these pass)

- [ ] The contract — inputs, outputs, errors, invariants — is written down before or independently
      of the implementation.
- [ ] The observable surface is minimal; no internal models or incidental behaviors are exposed
      unintentionally.
- [ ] Changes are additive and backward-compatible, or carried by an explicit version with a
      deprecation window.
- [ ] Every deprecation names a concrete removal trigger (date or condition), not just a
      "deprecated" label.
- [ ] The contract is covered by tests that fail when the documented behavior is violated.
