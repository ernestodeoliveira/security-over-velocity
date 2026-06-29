# Simplification principles — grounding & sources

Version-neutral provenance for the named principles in `SKILL.md`. The body uses the principle
*names* (lexicon), never an inline credit to a person; the attributions below are provenance so a
reader can verify each claim.

## Chesterton's Fence — understand why before you remove

The principle that one should not remove a fence (or any inherited construct) until one understands
why it was put there. Originally a reform-theory argument, widely adopted in software as "understand
the reason for existing code before changing or deleting it."
- Origin: G. K. Chesterton, *The Thing* (1929), the chapter "The Drift from Domesticity".
- Reference: https://www.chesterton.org/taking-a-fence-down/ (retrieved 2026-06-24)

## YAGNI — "You Aren't Gonna Need It"

Avoid building capability for anticipated future requirements; implement for current needs only.
Emerged from Extreme Programming practice and was formalized in the XP literature.
- Origin: Extreme Programming (Kent Beck / Chet Hendrickson, C3 project, mid-to-late 1990s);
  formalized in *Extreme Programming Installed* (Addison-Wesley, 2001).
- Reference: https://martinfowler.com/bliki/Yagni.html (retrieved 2026-06-24)

## Accidental vs essential complexity

Essential complexity is inherent to the problem the software must solve; accidental complexity is
the complexity introduced by the implementation, tools, and representation. Simplification targets
the *accidental* kind only. Note: this distinction is from the 1987 paper below, **not** from
*The Mythical Man-Month* (a common misattribution; the essence/accident framing was added to the
20th-anniversary edition only because the paper was reprinted there).
- Source: F. P. Brooks, "No Silver Bullet: Essence and Accident in Software Engineering",
  *IEEE Computer* 20(4), April 1987, pp. 10–19 — https://dl.acm.org/doi/10.1109/MC.1987.1663532
  (retrieved 2026-06-24)

## Behavior-preserving refactoring

A change to the internal structure of software that makes it easier to understand and cheaper to
modify *without changing its observable behavior*: for the same inputs, the outputs are identical
before and after. A passing test suite on both sides is the practical evidence of preservation.
- Formalization of safe-refactoring preconditions: W. F. Opdyke, "Refactoring Object-Oriented
  Frameworks", PhD thesis, University of Illinois, 1992.
- Canonical catalog/definition: M. Fowler, *Refactoring: Improving the Design of Existing Code*
  (Addison-Wesley; 1st ed. 1999, 2nd ed. 2018) — https://martinfowler.com/books/refactoring.html
  (retrieved 2026-06-24)

## Anti-patterns the body guards against

- **Mixing a refactoring with a behavior change** in one commit — the two obscure each other, a
  resulting bug can't be attributed to one, and review accuracy drops.
  Reference: https://www.codewithjason.com/dont-mix-refactorings-behavior-changes/ (retrieved 2026-06-24)
- **Removing code whose purpose is unknown** — a direct violation of Chesterton's Fence; reflective
  dispatch, feature flags, and dynamically-constructed calls defeat naive "unused" detection, so
  the precondition is reconstructing the reason (history, docs, tests) before deletion.
