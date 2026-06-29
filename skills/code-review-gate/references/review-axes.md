# Code-review axes & thresholds — reference for `code-review-gate`

> Grounding for the review lens, severity labels, and change-size numbers. Retrieved
> 2026-06-23. The operational lens in the skill body is 5 axes; this file maps them to the
> canonical Google dimensions and gives the cited size/rate thresholds.

## Contents
- [The 5-axis lens ↔ canonical review dimensions](#the-5-axis-lens--canonical-review-dimensions)
- [Reviewer differs from author](#reviewer-differs-from-author)
- [Severity & comment labels](#severity--comment-labels)
- [Change-size thresholds (evidence-based)](#change-size-thresholds-evidence-based)
- [The anti-hack lens](#the-anti-hack-lens)
- [Sources](#sources)

## The 5-axis lens ↔ canonical review dimensions

The skill reviews across **5 axes**: correctness, readability/maintainability,
architecture/design, security, performance. These map onto Google's canonical review
dimensions (Design, Functionality, Complexity, Tests, Naming, Comments, Style,
Documentation) like this:

| 5-axis lens | canonical dimensions it covers |
|---|---|
| Correctness | Functionality (does it do what the author intended, for users), Tests (present, correct, actually fail when the code breaks) |
| Readability / maintainability | Complexity (not more complex than needed), Naming, Comments (explain *why*), Style/Consistency, Documentation |
| Architecture / design | Design — "the most important thing to cover in a review"; does it integrate well, is now the right time to add it |
| Security | Not a separate named Google bullet — covered by "review every line in context" and "request a domain expert for security/privacy/concurrency"; see `owasp-top10.md` for the checklist |
| Performance | Same status as security: flag during line-by-line review; not a standalone named Google dimension |

> Honesty note: Google's "What to look for" page names Design, Functionality, Complexity,
> Tests, Naming, Comments, Style/Consistency, Documentation. **Security and Performance are
> not separate named bullets there** — they are handled via "look at every line" plus "pull
> in an expert for specialized areas". The 5-axis framing is the author's operational lens; it
> is consistent with the Google guidance, not a verbatim Google checklist.

## Reviewer differs from author

Code review is, by definition, "a process where someone other than the author(s) of a piece
of code examines that code." The independent second set of eyes is the mechanism — whoever
verifies isn't whoever wrote it, so the reviewer runs in fresh, adversarial context (sees
the diff + criteria, not the authoring history). The primary purpose is that **overall code
health improves over time**; approve once the change definitely improves code health, even if
it isn't perfect ("there is no such thing as perfect code, only better code").

## Severity & comment labels

- **Blocking (default):** an unlabeled comment is expected to be resolved (fixed, or agreement reached) before approval. Block on principles/the style guide, not personal preference; escalate unresolved disagreement rather than letting it languish.
- **Nit:** trivial/polish; the author need not take it to get approval.
- **Optional / Consider:** a take-it-or-leave-it suggestion.
- **FYI:** informational, no action needed in this change.

Labeling intent makes the must-fix set unambiguous — without labels, authors may read every
comment as mandatory (or none as). This package's gate maps blocking findings to
**Critical** and **Important** (both block the merge), and non-blocking ones to
**Minor / Nit / Optional / FYI**.

## Change-size thresholds (evidence-based)

From Google's small-CL guidance and the SmartBear analysis of the Cisco Systems study (a
2006 case study: ~10 months, ~2,500 reviews, ~3.2M LOC, ~50 developers — the largest
published study of lightweight peer review):

- **Size per review:** review **fewer than ~200–400 lines** at a time; defect-detection effectiveness drops once a review exceeds ~400 LOC. Google considers ~100 lines a reasonable change and ~1000 lines usually too large.
- **Inspection rate:** keep it **under ~500 LOC/hour**; reviewing faster sharply reduces defect detection.
- **Session time:** no more than **~60–90 minutes** in one sitting; detection plummets afterward as reviewers fatigue.
- **Yield under those limits:** a review of ~200–400 LOC over ~60–90 minutes yields roughly **70–90% defect discovery** (about 7–9 of 10 latent defects).
- **Too big to review well?** Ask the author to split into a sequence of smaller changes — stacked, by file group, horizontal (layer), or vertical (feature slice).

## The anti-hack lens

Beyond correctness, a review must catch the *defect class of shortcuts and over-build*. Flag:
hardcoded values that should be configurable, a special-case that should be general, a
suppressed/swallowed error, copy-paste, a bypassed abstraction, "temporary" with no ticket,
and unrequested features / speculative generality (YAGNI). A stated rationale ("YAGNI", "the
plan asked for it") never downgrades a severity by itself — block, or require the tradeoff to
be documented as a conscious decision with an owner and a removal trigger.

## Sources

- Google Engineering Practices — Code Review overview & "What to look for" (dimensions; reviewer ≠ author) — https://google.github.io/eng-practices/review/ , https://google.github.io/eng-practices/review/reviewer/looking-for.html — retrieved 2026-06-23 — high
- Google Engineering Practices — The Standard of Code Review (code health over time; "only better code"; Nit) — https://google.github.io/eng-practices/review/reviewer/standard.html — retrieved 2026-06-23 — high
- Google Engineering Practices — How to write review comments (Nit/Optional/FYI labels) — https://google.github.io/eng-practices/review/reviewer/comments.html — retrieved 2026-06-23 — high
- Google Engineering Practices — Small CLs (~100 reasonable, ~1000 too large; benefits) — https://google.github.io/eng-practices/review/developer/small-cls.html — retrieved 2026-06-23 — high
- SmartBear — Best Practices for Peer Code Review (200–400 LOC; under ~500 LOC/hr; 60–90 min; 70–90% yield; Cisco study scale) — https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/ — retrieved 2026-06-23 — high

**Uncertain / verify before quoting:** the original Cisco-study PDF was unparseable this
session; the figures come from SmartBear's current page and a secondary analysis. A specific
"~450 LOC/hour / ~87% of cases" detail circulating online could **not** be confirmed — use
"under ~500 LOC/hour" instead. The exact developer count (~50) is the commonly cited figure.
