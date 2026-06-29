---
name: definition-of-done
description: "Use when about to open a PR or declare a step complete — even when it looks 'already done', because that confidence is when an unmet item slips through. It is the Definition of Done exit gate: walk the team-wide done checklist with evidence and keep that checklist in the always-loaded agent rules before the PR is generated. For turning the checklist into an enforced lock via hooks and CI, use deterministic-gates instead; for the entry gate that decides work is ready to start, use discovery-and-definition-of-ready."
allowed-tools: Read Grep Glob
license: Apache-2.0
metadata:
  role: reviewer
  version: 0.1.0
---

## When to Use

I reach for this the moment I'm about to open a PR or say "this step is done" — that boundary,
and only that boundary. The Definition of Done is the *exit gate*: the team-wide commitment for
what "done" means, the standard the increment is measured against. I run the full checklist
first, then (and only then) generate the PR — never the other way around. I run it even when the
change "looks already done," because that confidence is exactly when an unmet item slips through.

This is the read-only side: I verify the evidence the gates produced, I don't run the gates
myself. It's the opposite end from the Definition of Ready — that's the *entry* gate that decides
work is ready to start; this is the exit gate that decides work is ready to ship. And it's
distinct from `[[deterministic-gates]]`: that skill turns this checklist into an enforced lock
(hooks + CI that refuse to merge); here I author and apply the checklist itself, and insist it
lives in the always-loaded agent rules.

The anchor is the **Definition of Done** (the Scrum commitment to the increment). Two boundaries
matter: DoD is a *PR/step* gate, not a *per-commit* gate — commits stay atomic, including a TDD
red commit — and the checklist belongs in the always-loaded rules file, not in a doc nobody
opens, or it gets quietly forgotten. The full reusable checklist is in `assets/dod-checklist.md`.

## Procedure

1. **Confirm you are at the PR/step boundary, not mid-work.** Apply the DoD when a step is being
   declared complete or a PR is about to open — never per commit. *Why:* commits must stay atomic
   and honest, including the red commit in test-first work; gating every commit on the full DoD
   either corrupts the history or pressures people to skip the gate entirely.
2. **Walk the full checklist, top to bottom, with evidence for each item.** Code review clean of
   open Critical/Important; security review clean of Critical/Important; the test suite green
   *including the test that failed first*; every acceptance criterion for the step met; lint and
   type-check clean. *Why:* "done" is a shared commitment, not a feeling — each item needs a
   pointer to the evidence (a passing run, a resolved review, a met criterion), or it isn't met.
   (Code review and security review are their own passes; here I verify their result is clean.)
3. **Apply the conditional items honestly where they apply.** Docs/decisions updated when a
   decision was made (an ADR); observability present — logs, metrics, tracing — when the code
   runs in production; reversible change — compatible/reversible migration, failure paths handled
   — when the change touches data or live behavior. *Why:* "conditional" is not "optional" — if
   the condition holds, the item is mandatory; treating conditional as skippable is how the gate
   leaks.
4. **Resolve the no-silent-shortcut item explicitly.** Every trade-off taken under the gate is
   either documented as an ADR or recorded as tracked debt with a named owner and a removal
   trigger. *Why:* a shortcut that nobody wrote down is invisible debt that becomes permanent;
   naming an owner and a trigger is what keeps "temporary" from meaning "forever."
5. **Keep the checklist in the always-loaded rules, and locked.** The DoD lives in the agent
   rules file (e.g., the CLAUDE.md / AGENTS.md the agent always loads) and is backed by the
   deterministic gates — not only in a reference doc. *Why:* a checklist that has to be
   remembered is a checklist that gets forgotten under pressure; always-loaded + locked is what
   makes it actually fire. (`[[deterministic-gates]]` turns it into the enforced lock.)
6. **Only after every applicable item is checked, generate the PR.** The PR is the output of a
   passed DoD, not the trigger for it. *Why:* opening the PR first and back-filling the checklist
   inverts the gate — reviewers inherit unfinished work and the exit criteria become decoration.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Run the DoD on every commit so nothing slips." | It corrupts atomic history and breaks test-first's red commit; people then skip the gate to keep committing. | Apply the DoD at the PR/step boundary only; keep commits atomic (step 1). |
| "We're under time pressure — skip a couple of items just this once." | The skipped item is the one that ships the defect; "just this once" is how the standard erodes. | Walk every applicable item with evidence; an unmet item blocks the PR (step 2). |
| "This item is conditional, so it's optional." | Conditional means *required when the condition holds*; live code with no observability or an irreversible migration is a real gap. | Apply each conditional item honestly when its condition is true (step 3). |
| "Note the shortcut in the PR description and move on." | A buried note has no owner and no removal trigger, so it never gets undone. | Record it as an ADR or tracked debt with an owner and a removal trigger (step 4). |
| "Keep the DoD in the team wiki so it stays out of the way." | An on-demand doc is the one nobody opens; the gate that isn't loaded doesn't fire. | Put the checklist in the always-loaded rules and lock it via the gates (step 5). |

## Pitfalls

- **Treating DoD as a per-commit gate** — it's a PR/step gate; per-commit gating fights atomic
  commits and the TDD red commit, and trains people to bypass it.
- **Skipping items under time pressure** — the gate exists precisely for the moment it feels
  expendable; an unmet item under deadline is a defect with a deadline.
- **Leaving the DoD only in an on-demand doc** — out of sight is out of mind; the checklist has
  to be in the always-loaded rules to actually gate anything.
- **Reading "conditional" as "optional"** — docs/observability/reversibility are mandatory when
  their condition holds; "this case doesn't apply" must be a deliberate, true call, not a dodge.
- **Opening the PR before the checklist passes** — that inverts the gate and hands reviewers
  unfinished work as if it were done.

## Verification (exit gate — do not advance until these pass)

- [ ] Code review shows no open Critical or Important; security review shows no open Critical or Important.
- [ ] The test suite is green, including the test that failed first.
- [ ] Every acceptance criterion for the step is met, with evidence pointed to for each.
- [ ] Lint and type-check are clean.
- [ ] Docs/decisions (ADR) updated where a decision was made; observability present where the code runs in production; the change is reversible (compatible/reversible migration, failure paths handled) where applicable.
- [ ] No silent shortcut: every trade-off is a documented ADR or tracked debt with an owner and a removal trigger.
- [ ] The checklist lives in the always-loaded rules file (and is backed by the deterministic gates), not only in a reference doc.
- [ ] The DoD was applied at the PR/step boundary, not per commit; the PR was generated only after every applicable item checked off.
