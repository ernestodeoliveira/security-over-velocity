---
name: code-simplification
description: "Use when code has grown tangled or hard to follow, or before stacking new features onto a confusing base — a 600-line class of nested conditionals, copy-pasted handlers, a junk-drawer utils file, dead flags — even without an explicit 'refactor' request. It reduces accidental complexity while holding behavior exactly constant: nothing is removed until its reason is understood (Chesterton's Fence), speculative generality is dropped (YAGNI), real duplication and names are cleaned up, and the suite is green before and after as proof the meaning didn't move. For changing what the code does, that's a feature or a fix, not this; for hunting down a defect, that's systematic-debugging."
allowed-tools: Read Grep Glob Write Edit Bash
license: Apache-2.0
metadata:
  role: reviewer+executor
  version: 0.1.0
---

## When to Use

I reach for this when code has gotten hard to follow — a method I have to read three times, a
file that became a junk drawer, the same logic copy-pasted across handlers — or when I'm about to
build on a base confusing enough that adding to it would only deepen the tangle. I don't wait for
the word "refactor"; "this is a mess, clean it up" and "before I add X, untangle Y" are the same
request. What I'm removing is *accidental* complexity — the mess of the implementation — while
leaving the *essential* complexity of the problem untouched.

The discipline that keeps this safe is that simplification is **behavior-preserving**: for the
same inputs, the outputs must be identical before and after. That makes the test suite my net and
my **proof** — I run it green before I start, keep it green through every step, and treat a
removal whose reason I can't reconstruct as a warning, not a chore (Chesterton's Fence). The
provenance for these principles — Chesterton's Fence, YAGNI, accidental vs essential complexity,
behavior-preserving refactoring — is in `references/simplification-principles.md`.

Two boundaries: this is not where I change *what* the code does (that's a feature or a fix riding
its own discipline), and it's not where I chase a defect (`[[systematic-debugging]]`). The small,
isolated commit this produces follows the atomic-commit discipline in
`[[git-workflow-and-versioning]]`.

## Procedure

1. **Understand why each part exists before you touch it.** Read the code, its tests, and the
   commit and comment that put it there; if a piece looks pointless, find its reason before
   removing it. *Why:* code I haven't reconstructed may be load-bearing in a way the happy path
   never shows — a rare error branch, a reflective or flag-gated caller — and deleting it blind is
   exactly how a silent break ships (Chesterton's Fence).
2. **Apply YAGNI — drop speculative generality that earns nothing today.** Remove the abstraction
   layer, parameter, or extension hook added "for the future" that no current caller uses. *Why:*
   unused generality is accidental complexity: it taxes every reader and every change while paying
   back only a future that may never arrive.
3. **Consolidate genuine duplication and clarify names and flow — only where it's truly one
   thing.** Extract a shared path, rename to intent, flatten needless nesting; leave alone
   duplicates that are merely alike and meant to diverge. *Why:* merging two blocks that *will*
   drift — platform variants, experiment arms — couples unrelated concerns and yields a worse
   tangle than the duplication did.
4. **Preserve behavior exactly — keep the suite green before and after.** Run the tests before
   starting; if coverage is thin, add characterization tests that pin the current behavior first,
   then keep everything green through each step. *Why:* behavior-preserving is the entire
   definition of this work, and a green suite on both sides is the evidence I changed shape, not
   meaning.
5. **Keep it a small, isolated commit — simplification only, nothing else riding along.** One
   focused change set; don't fold in a feature, a bug fix, or a performance tweak. *Why:* a
   behavior change hidden inside a refactor can't be bisected to a cause later, and it blinds the
   reviewer to what actually changed — separating them keeps both reversible.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "This code looks pointless — just delete it." | Its reason may be a rare branch, a reflective caller, or a flag path the happy case never exercises. | Reconstruct why it exists before removing it (Chesterton's Fence) (step 1). |
| "I'll simplify and fix the little bug while I'm in here." | A behavior change hidden in a refactor can't be bisected later and blinds the reviewer to what moved. | Keep simplification and behavior change in separate commits (step 5). |
| "These two blocks are identical — extract a shared function." | If they're meant to diverge (platform or experiment variants), merging couples unrelated concerns. | Consolidate only duplication that is genuinely one thing (step 3). |
| "There's no test, but the change is obviously safe." | Without a net, "obvious" simplifications silently alter behavior and ship the regression. | Add characterization tests that pin current behavior first (step 4). |
| "Rewrite the whole module the clean way in one pass." | A big-bang rewrite is unreviewable, unbisectable, and most likely to change behavior by accident. | Make small, isolated, behavior-preserving steps with the suite green between each (steps 4–5). |

## Pitfalls

- **Deleting code whose reason you don't understand** — the central hazard; static "it's unused"
  judgments miss reflective dispatch, feature flags, and dynamically-built calls.
- **Mixing a refactor with a behavior change** — the two obscure each other, a later bug can't be
  attributed, and review accuracy collapses.
- **No safety net** — refactoring a module with thin coverage; add characterization tests that
  capture today's behavior before changing structure.
- **Removing comments without reading them** — a comment often records a non-obvious invariant or
  a past bug; delete it only after reading the reason it cites.
- **Scope creep mid-change** — discovering a "better architecture" partway and switching to it
  turns a safe simplification into an unreviewable rewrite; capture the idea, finish the small one.

## Verification (exit gate — do not advance until these pass)

- [ ] The reason for every removed piece was understood first — nothing was deleted blind.
- [ ] Behavior is identical: the suite is green before and after, with characterization tests added
      where coverage was thin.
- [ ] Only accidental complexity was removed; no feature, fix, or optimization rode along.
- [ ] Consolidation merged only genuinely-identical duplication, not coincidental look-alikes.
- [ ] The result is a small, isolated, revertible commit.
