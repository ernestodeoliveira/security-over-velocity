---
name: code-review-gate
description: "Use when before any merge or when closing a step — even when the change looks too simple to review, or you wrote it yourself. It is the general code review in fresh, adversarial context, with an anti-hack lens for shortcuts and over-build; for a dedicated security-vulnerability pass against the OWASP Top 10 use a security review instead."
allowed-tools: Read Grep Glob
license: Apache-2.0
metadata:
  role: reviewer
  version: 0.1.0
---

## When to Use

I run this as the general code review that gates a merge: a fresh, adversarial pass across the
five axes (correctness, readability, architecture, security, performance), looking for both
defects and the *over-build / silent-hack* defect class. It's broader than
`[[security-review-gate]]` (which is the dedicated, standard-anchored security pass — run that
too); here security is one smell test among five. I run this before any merge or step close,
including on changes that "look too simple" and on code I wrote myself — the author is the
most biased reviewer there is.

The anchor is "whoever verifies isn't whoever wrote it," and the evidence that small changes
review better (defect detection drops once a review exceeds ~400 lines). The dimension map and
size/rate thresholds are in `references/review-axes.md`.

## Procedure

1. **Review in fresh, adversarial context.** The reviewer sees only the diff and the
   acceptance criteria, not the authoring history. *Why:* the reasoning that produced the code
   biases a reviewer toward accepting it; isolation is what makes the second set of eyes worth
   anything.
2. **Size the change first.** ~100 lines is ideal, ~300 acceptable; approaching ~1000, request
   a split (stacked, by file group, horizontal/by-layer, or vertical/by-feature). *Why:*
   defect detection falls off past ~400 lines and after ~60–90 minutes of reviewing — an
   oversized review is a shallow review. See `references/review-axes.md`.
3. **Review across the five axes** — correctness (incl. tests that actually fail when the code
   breaks), readability/maintainability, architecture/design, security, performance. *Why:*
   design is the highest-leverage thing to get right; the axes keep the pass from collapsing
   into line-level nitpicking.
4. **Apply the anti-hack lens.** Flag hardcoded values that should be configurable, a
   special-case that should be general, a suppressed/swallowed error, copy-paste, a bypassed
   abstraction, "temporary" with no ticket — and unrequested features / speculative generality
   (YAGNI). *Why:* over-build and silent shortcuts are a defect class, not a style preference;
   a stated rationale ("the plan asked", "YAGNI") never downgrades a severity by itself.
5. **Classify and label.** Critical / Important / Minor for blocking severity; label
   non-blocking notes Nit / Optional / FYI. *Why:* explicit labels make the must-fix set
   unambiguous — without them, authors read every comment as mandatory, or none as.
6. **Block on Critical and Important.** A shortcut is only acceptable as a *documented*
   tradeoff — a conscious decision with an owner and a removal trigger (see
   `[[solution-design]]`); otherwise block. *Why:* Important is a real defect, and an undocumented
   shortcut becomes permanent debt.
7. **Apply each finding with rigor.** Implement every Critical and Important finding, or
   rebut it with evidence — never performatively accept it. *Why:* the review only pays off
   if its findings are acted on. (See `[[receiving-code-review]]` for that discipline.)

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "It's too simple to need a review." | One-line changes carry access-control and correctness bugs; "simple" is exactly where review lapses. | Review every change — size it and walk the five axes (steps 2–3). |
| "Fix Critical, leave Important for later." | Important is a real defect; "later" reliably becomes "never." | Block the merge on Critical **and** Important (step 6). |
| "The plan asked for it / it's YAGNI — so it's fine." | A stated rationale is not proof; over-build and silent hacks are a defect class. | A rationale never downgrades severity; require a documented tradeoff or block (steps 4, 6). |
| "Just bug-hunt the diff." | Unrequested features and over-build are defects too, and bug-only hunting misses them. | Run the anti-hack lens for shortcuts **and** over-build (step 4). |
| "I wrote it, so I'll review it myself." | The author is the most biased possible reviewer. | Review in fresh, adversarial context — diff + criteria only (step 1). |

## Pitfalls

- **Skipping because "it's simple"** — the simple-looking diff is where the review muscle relaxes.
- **Stopping at Critical/High** and leaving Important as debt — Important blocks.
- **Hunting only bugs** and missing over-build / unrequested features — a whole defect class.
- **Letting a rationale downgrade severity** — "YAGNI" or "the plan asked" is not evidence.
- **An orchestrator pre-judging its own reviewer** — biasing the verifier defeats the point of a fresh-context pass.

## Verification (exit gate — do not advance until these pass)

- [ ] The change was reviewed in fresh context (diff + criteria only), not via the author's own reasoning.
- [ ] The change was sized; anything approaching ~1000 lines was split before review.
- [ ] All five axes were covered and the anti-hack lens was applied (shortcuts and over-build).
- [ ] No open Critical or Important; any accepted shortcut is a documented tradeoff with an owner and removal trigger.
- [ ] Non-blocking findings are labeled Nit / Optional / FYI so the must-fix set is unambiguous.
