---
name: writing-rules
description: "Use when defining the standards a project or agent should follow, or whenever the same correction keeps getting repeated by hand — even when no one mentions writing rules or conventions. It distills repeated, vague guidance into concrete, enforceable conventions written once and pointed at a tool-level lock rather than restated as per-prompt prose; for building the hook and CI lock that actually blocks on a violation, use deterministic-gates."
allowed-tools: Read Write Edit
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this when I'm setting the standards a codebase or an agent should follow, and
especially when I catch myself making the *same correction* for the third time — re-typing "use
a specific type here, not `any`" into yet another prompt. That repetition is the signal: a rule
I have to restate by hand is a rule that isn't really in force. It lives as advisory prose that
the model, or a tired human, can deprioritize and forget.

The anchors are four, and they compound: **specific > vague**, **positive > negative**, **codify
once**, and **lock it in the linter, not the reminder**. A vague rule ("follow best practices,"
"write clean code") can't be checked by a machine or even reliably followed by a person; a
concrete one ("use specific types; `any` is forbidden") can. A negative-only rule says what to
avoid but leaves the right move ambiguous; a positive rule names what to do *and* the
alternative. And a rule distilled once into a conventions file — then enforced by the
linter/type-checker — stops needing to be repeated at all.

This skill authors the *rule itself* — its wording, its place, its enforceability. It writes the
conventions file and amends the linter configuration the rule locks into, which is why it needs
`Write` and `Edit` beyond the read-only operator baseline. Building the hook and CI machinery
that actually *blocks* on a violation is the adjacent discipline `[[deterministic-gates]]`; this
skill produces the concrete, lockable rule and points it at that lock.

## Procedure

1. **Make the rule concrete and checkable (specific > vague).** Replace an abstract instruction
   with one a linter or a reviewer could verify directly: not "be consistent," but "import order
   is stdlib, third-party, local — enforced by the import sorter." *Why:* a vague rule can't be
   encoded into a tool and can't even be applied consistently by a human, so it stays advisory
   forever; concreteness is the precondition for ever locking it.
2. **Frame it positively, with the alternative named (positive > negative).** Say what to do and
   what to do instead of the wrong thing — "prefer an early return over deep nesting" beats "don't
   nest deeply." Keep a bare negative only as a pointed hard boundary ("never commit a secret").
   *Why:* a negative-only rule tells the agent what to avoid but leaves the correct move
   ambiguous, so it fills the gap with a guess; naming the alternative removes the ambiguity.
3. **Distill the rule once into a central artifact.** Write it into the conventions file (or a
   skill), in one place, rather than restating it across prompts and docs. *Why:* a rule scattered
   across many prompts drifts — copies diverge and none is authoritative; one canonical statement
   is the single source the enforcement can point at, and it's what makes "codify once" real.
4. **Lock the rule in the linter/CI, not in a reminder.** For any rule that must actually hold,
   wire it to a deterministic check — a linter rule, a type-checker setting, a formatter — so a
   violation is caught by a tool, not by hoping someone remembers. *Why:* prose is probabilistic
   and skippable; a check that runs outside the model's reasoning and fails the build is the only
   form a rule can take that can't be argued past or forgotten (the blocking mechanism is
   `[[deterministic-gates]]`).
5. **Stop repeating the rule in prompts — and treat any recurrence as the signal.** Once the rule
   is codified and locked, remove it from the per-prompt boilerplate; if you find yourself
   re-typing it anyway, read that as evidence the lock is missing or too weak, and fix the
   enforcement. *Why:* needing to repeat a rule by hand is the symptom that it has decayed back to
   advisory; chasing the repetition to its missing lock is what keeps the rule deterministic.

The concrete linter, formatter, and type-checker are adaptable examples — the rule is the
*shape*: concrete, positive, codified once, and locked by a tool.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "The rule says 'follow best practices' — everyone knows what that means." | A vague rule can't be encoded into a tool and isn't applied consistently even by people; it stays advisory forever. | Make it concrete and checkable — e.g. "use specific types; `any` is forbidden" (step 1). |
| "List what not to do — 'don't use `any`', 'don't nest deeply'." | A negative-only rule leaves the correct move ambiguous, so the agent guesses at the alternative. | Frame it positively and name the alternative; keep a bare negative only as a hard boundary (step 2). |
| "Add the rule to every prompt so the agent definitely sees it." | Repeating a rule across prompts is how it drifts and stays advisory — and the repetition itself is the symptom of a missing lock. | Distill it once into the conventions file and lock it in the linter; stop repeating it (steps 3–5). |
| "Writing it in CONVENTIONS.md is enough — the agent will follow the doc." | A documented rule with no enforcement is just another README the agent can ignore under deadline. | Wire the rule to a deterministic check so a violation fails the build (step 4); the rule is authored here, the blocking hook/CI is built in deterministic-gates. |
| "A warning in the linter is fine — people will see it." | A warning that still lets the merge proceed is advisory; nothing is actually prevented. | Make the rule a hard check that blocks until it passes (step 4). |

## Pitfalls

- **The abstract rule** — "be clean," "be consistent," "follow best practices"; unmeasurable, so
  unenforceable, so permanently advisory.
- **The negative-only rule** — telling the agent what to avoid without the alternative, leaving
  the right move to a guess.
- **The repeated rule** — restating the same instruction across prompts; the copies drift and the
  repetition is itself the evidence that the lock is missing.
- **The documented-but-unlocked rule** — a rule that exists only in a conventions file with no
  linter/CI behind it; it gets forgotten exactly when it matters.
- **The soft gate** — a warning that flags but doesn't block, mistaken for enforcement.

## Verification (exit gate — do not advance until these pass)

- [ ] Each rule is concrete and checkable — a tool or a reviewer could verify it directly (no "follow best practices").
- [ ] Each rule is framed positively with the alternative named; a bare negative appears only as a hard boundary.
- [ ] The rule is distilled once into a central conventions file or skill — not restated across prompts.
- [ ] Every rule that must actually hold is backed by a deterministic linter/CI check (built via deterministic-gates), not a reminder.
- [ ] The rule has been removed from per-prompt boilerplate; any recurrence is treated as a signal to strengthen the lock.
