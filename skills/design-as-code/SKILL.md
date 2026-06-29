---
name: design-as-code
description: "Use when a deliverable has visible UI or identity — an app, a site, a deck, docs, an email — so the agent ships on-brand from a written spec instead of improvising look-and-feel in prose, even without an explicit design-system request. It captures the brand as a contract (design tokens, voice and tone, layout grammar, banned defaults) used as the single source of truth, enforces it with deterministic checks at the PR the way code is gated, structures UI state at the lowest scope that can hold it, and holds accessibility to the AA conformance bar. For locking those checks into a blocking pipeline, use deterministic-gates."
allowed-tools: Read Write Edit Bash
license: Apache-2.0
metadata:
  role: executor
  version: 0.1.0
---

## When to Use

I reach for this whenever what I'm building has a visible surface — a UI, a site, a slide deck, docs, a
marketing email — and I notice the design intent living as adjectives in a prompt ("make it clean and
modern") rather than as something checkable. Vague prose is exactly what produces the generic, templated
look: centered hero, gradient blobs, identical rounded card grids, the default font and spacing, because
nothing told the agent otherwise. So I treat design the way I treat code — as a spec with a single source
of truth and a gate — and I do it even when no one asked for a "design system."

The single source of truth is a brand contract: the design tokens (color, type, spacing, radius), the
voice-and-tone rules, the layout grammar (the allowed spacing scale and grid), and the banned defaults that
keep the generic aesthetic out. Surfaces are generated *from* that contract, so the stylesheet and the
component library can't disagree about a value — they import the same token. A finalized design can feed in
as additional context (variables become tokens, auto-layout becomes flex/grid), but it stays subordinate to
the contract; otherwise a design tool's built-in DNA leaks into the output.

The contract is only real if it's gated, and a gate is only useful if it's deterministic — so what goes
into the PR check is what can pass or fail without human judgment: a banned-word/copy lint, a structural
diff of the tokens file, and automated accessibility scans. Subjective "does this feel on-brand" stays in
human review; forcing it into CI just makes the gate flaky and ignored. Accessibility holds to the **AA**
bar, and I state AA numbers honestly — the exact criteria, levels, and the common 44px-target-size
misattribution live in `references/wcag-aa.md`; a starter contract is in `assets/brand-contract.md`.

## Procedure

1. **Write the brand contract as the single source of truth.** Capture design tokens, voice/tone, layout
   grammar, and banned defaults in one versioned file (start from `assets/brand-contract.md`). *Why:* a
   contract is checkable where prose is not — "primary is `#1A56DB`" can be diffed and enforced, "make it
   pop" cannot; pinning the brand to tokens and rules is what lets a gate hold it.
2. **Generate every surface from that one contract.** Drive the stylesheet, the components, and any other
   surface from the same tokens. *Why:* one source generating both removes drift by construction — if the
   styles and the component library import the same token, they can't hold different values; two
   hand-maintained copies diverge by construction.
3. **Gate the contract at the PR with deterministic checks only.** Add a banned-word/copy lint and a
   structural token-file diff to the PR, mirroring how code is gated, and run automated accessibility scans.
   *Why:* an ungated contract is advisory and decays; and only checks that pass/fail without judgment belong
   in CI — a banned-word filter and a tokens diff qualify, "looks on-brand" does not, and putting subjective
   calls in the gate makes it flaky and trains the team to skip it. Lock these into the blocking pipeline
   via `[[deterministic-gates]]`.
4. **Hold accessibility to the AA bar, measured against the hit area.** Meet the AA criteria: text contrast
   at least **4.5:1** (3:1 for large text), non-text/UI-component contrast at least **3:1**, a visible
   keyboard-focus indicator, full keyboard operability, and a pointer target of at least **24×24 CSS px**
   (the AA minimum; 44×44 is the AAA / platform-guidance number, not AA). *Why:* AA is the conformance bar
   most organizations target, and stating the right number matters — a contrast ratio is computed, so the
   check compares without rounding (2.999:1 fails 3:1), and target size is the interactive hit region, not
   the visible glyph (a small icon padded to a larger tappable area passes). Exact criteria and citations
   are in `references/wcag-aa.md`.
5. **In the components generated from the contract, climb the state-management ladder only as far as the
   state's scope demands.** For UI state, start local; lift it when siblings need it; move to context, then
   the URL for shareable view state (filters, tab, selected id), then a server-state cache, then a global
   store — stopping at the lowest tier that can own the state. *Why:* each step up adds coupling, so the conservative default is to climb only when the
   current tier genuinely can't hold the state; the opposite smell is prop-drilling a value through several
   components that don't use it, coupling them to data they never consume.
6. **Keep automated checks honest about their limits.** Treat a green accessibility scan as necessary, not
   sufficient, and keep what scanners can't judge (focus order, meaningful alt text, whether the focus
   indicator is actually perceivable) in human review. *Why:* automated scanners catch only a fraction of
   accessibility issues; reporting a green gate as full conformance is the same dishonest-metric trap as
   any other unmeasured claim.

The concrete design tool, token format, and component framework are adaptable examples; the rule is
**design is a contract, surfaces are generated from it, deterministic checks gate it, and accessibility
holds to AA**.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Describe the vibe in the prompt — 'clean and modern'." | Vague prose can't be checked and converges on the generic templated look (gradient blobs, identical card grids, default font). | Write a brand contract of tokens, voice/tone, layout grammar, and banned defaults (step 1). |
| "Keep the colors in the design tool and in the code, both by hand." | Two hand-maintained sources drift apart by construction; design and code disagree on values. | Generate every surface from one contract so they can't diverge (step 2). |
| "Add a 'does it look on-brand?' check to CI." | Subjective judgment makes the gate flaky and ignored; only deterministic checks belong in a gate. | Gate the deterministic parts (banned-word lint, token diff, a11y scans); keep aesthetics in human review (step 3). |
| "Touch targets must be 44×44 px for WCAG 2.1 AA." | Wrong attribution: 44×44 is AAA (and platform HIG); the AA minimum is 24×24 and only exists in WCAG 2.2 — 2.1 has no AA target-size criterion at all. | State the honest AA number: 24×24 CSS px (WCAG 2.2 AA); cite 44/48 as platform guidance (step 4, reference). |
| "Reach for a global store / context to share this value." | Adds coupling for state a lifted local value or a URL parameter could own. | Climb the state ladder only as far as the scope demands; stop at the lowest tier that works (step 5). |
| "The accessibility scanner is green — we're compliant." | Automated scans catch only a fraction; focus order, alt-text meaning, and perceivable focus need manual checks. | Treat green as necessary, not sufficient; keep the judgment items in human review (step 6). |

## Pitfalls

- **Brand-as-prose** — design intent left as adjectives instead of checkable tokens/rules, which the
  generic AI aesthetic fills in by default.
- **Token drift** — colors/spacing hand-maintained in both a design tool and the code; the whole point is
  one source generating both.
- **Subjective gates** — putting "looks right" into CI, making the gate flaky and trained-around; only
  deterministic checks (copy lint, token diff, a11y scans) belong there.
- **WCAG misattribution** — quoting 44×44 px as AA (it's AAA / platform HIG); conflating platform numbers
  (Apple 44pt, Material 48dp) with the AA conformance bar; rounding contrast ratios.
- **Measuring the glyph, not the hit area** — target-size checks against the visible artwork instead of the
  interactive region give false results.
- **State over/under-reach** — prop-drilling "one more level" until components couple to data they don't
  use, or reaching for a global store for state a single lifted value or URL param would hold.
- **Scanner over-trust** — treating a green automated a11y scan as full conformance when it covers only a
  fraction.

## Verification (exit gate — do not advance until these pass)

- [ ] A brand contract exists as a versioned file (tokens, voice/tone, layout grammar, banned defaults), and the surfaces are generated from it.
- [ ] The PR gates deterministic checks — banned-word/copy lint + token-file diff + automated a11y scan — and no subjective "on-brand" judgment is in the gate.
- [ ] Accessibility meets AA with correctly-attributed numbers: contrast ≥4.5:1 (≥3:1 large), non-text ≥3:1 (unrounded), visible focus, keyboard operable, target ≥24×24 CSS px (hit area).
- [ ] UI state sits at the lowest tier that can own it; no value is prop-drilled through components that don't use it, and no global store holds what a lifted value/URL would.
- [ ] Items automated scans can't judge (focus order, alt-text meaning, perceivable focus) were checked by a human; the green gate is treated as necessary, not sufficient.

See also: `[[deterministic-gates]]` — the hook + CI lock that turns the brand contract's checks into a
blocking, unskippable gate.
