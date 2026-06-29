# Accessibility at the AA bar — reference for `design-as-code`

Copy-pasteable AA conformance thresholds with the exact success-criterion (SC) numbers, names, levels, and
WCAG version, so a standard refresh is an edit here rather than a rewrite of the skill body. Every WCAG
number below is from the W3C/WAI Understanding documents; platform numbers cite the vendor guidance
directly. Levels nest: meeting AA implies meeting A; AAA is stricter than AA. AA is the conformance bar
most organizations target.

## Contents
- [The target-size correction (read first)](#the-target-size-correction-read-first)
- [Contrast](#contrast)
- [Keyboard & focus](#keyboard--focus)
- [AA vs AAA vs 2.1 vs 2.2 — at a glance](#aa-vs-aaa-vs-21-vs-22--at-a-glance)
- [Sources](#sources)

## The target-size correction (read first)

The common claim "touch targets must be **44×44 px** for **WCAG 2.1 AA**" is wrong on both the number and
the level:

- **AA minimum is 24×24 CSS px** — SC **2.5.8 Target Size (Minimum)**, Level **AA**, introduced in **WCAG
  2.2**. (WCAG 2.1 has *no* AA target-size criterion at all.) Measured against the interactive **hit area**,
  not the visible glyph — a 24px icon padded out to a larger tappable region passes. Five exceptions apply
  (Spacing, Equivalent, Inline, User-agent control, Essential).
- **44×44 CSS px is AAA** — SC **2.5.5 Target Size (Enhanced)**, Level **AAA** (introduced in WCAG 2.1).
- **44pt (Apple) / 48dp (Material)** are **platform** design guidance, not a WCAG conformance level. Good
  defaults; cite them as platform guidance, not as "WCAG AA."

So: state **24×24** for AA; if you want the larger figure, attribute it to AAA or to the platform HIG.

## Contrast

| SC | Name | Level | Threshold |
|---|---|---|---|
| 1.4.3 | Contrast (Minimum) | AA | **4.5:1** for normal text; **3:1** for large text (large = ≥18pt / ~24px, or 14pt bold / ~18.5px) |
| 1.4.11 | Non-text Contrast | AA | **3:1** for UI components, their states, and graphical objects needed to understand content, vs adjacent colors |

A contrast ratio is **computed** — compare the computed value against the threshold **without rounding**
(2.999:1 fails 3:1).

## Keyboard & focus

| SC | Name | Level | Requirement |
|---|---|---|---|
| 2.1.1 | Keyboard | **A** | All functionality operable via keyboard (no required per-keystroke timing). Level A is the most foundational — stricter to omit than AA. |
| 2.4.7 | Focus Visible | AA | A visible keyboard-focus indicator is present. |
| 2.4.11 | Focus Not Obscured (Minimum) | AA (new in 2.2) | The focused element is not entirely hidden by author content. Distinct from 2.4.7. |
| 2.4.13 | Focus Appearance | AAA (new in 2.2) | Size/contrast of the focus indicator. Distinct from 2.4.7 — don't conflate. |

Automated scans verify only a fraction of these. Focus **order**, **meaningful** alt text, and whether the
focus indicator is actually **perceivable** need manual checking — a green scan is necessary, not
sufficient.

## AA vs AAA vs 2.1 vs 2.2 — at a glance

| Number | SC | Name | Level | WCAG version |
|---|---|---|---|---|
| 24×24 CSS px | 2.5.8 | Target Size (Minimum) | AA | 2.2 |
| 44×44 CSS px | 2.5.5 | Target Size (Enhanced) | AAA | 2.1 |
| 4.5:1 / 3:1 (large) | 1.4.3 | Contrast (Minimum) | AA | 2.1 |
| 3:1 | 1.4.11 | Non-text Contrast | AA | 2.1 |
| visible focus | 2.4.7 | Focus Visible | AA | 2.1 |
| keyboard operable | 2.1.1 | Keyboard | A | 2.1 |
| 44pt | — | control size | platform (Apple HIG) | n/a |
| 48dp | — | touch target | platform (Material) | n/a |

## Sources

- WCAG 2.2 SC 2.5.8 Target Size (Minimum), Level AA, 24×24 CSS px —
  https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html — retrieved 2026-06-24 — high
- WCAG 2.1 SC 2.5.5 Target Size (Enhanced), Level AAA, 44×44 CSS px —
  https://www.w3.org/WAI/WCAG21/Understanding/target-size.html — retrieved 2026-06-24 — high
- WCAG 2.1 SC 1.4.3 Contrast (Minimum), Level AA, 4.5:1 / 3:1 large —
  https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html — retrieved 2026-06-24 — high
- WCAG 2.1 SC 1.4.11 Non-text Contrast, Level AA, 3:1 (unrounded) —
  https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html — retrieved 2026-06-24 — high
- WCAG 2.1 SC 2.4.7 Focus Visible (AA) and SC 2.1.1 Keyboard (A) —
  https://www.w3.org/WAI/WCAG21/Understanding/focus-visible.html ,
  https://www.w3.org/WAI/WCAG21/Understanding/keyboard.html — retrieved 2026-06-24 — high
- WCAG 2.2 SC 2.4.11 Focus Not Obscured (AA) and SC 2.4.13 Focus Appearance (AAA) —
  https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html — retrieved 2026-06-24 — high
- Platform target-size guidance — Apple HIG 44pt, Material 48dp (not WCAG conformance) —
  https://developer.apple.com/design/human-interface-guidelines/accessibility ,
  https://support.google.com/accessibility/android/answer/7101858 — retrieved 2026-06-24 — high

### Notes
- The "design is a contract, gated like code" framing is this methodology's own; the citations above are
  provenance for the *accessibility standard* it conforms to (WCAG) and the *platform guidance* it
  distinguishes from it. The W3C Design Tokens format is a community interchange format (first stable
  version 2025.10), widely supported but not a ratified W3C Standard — treat it as a de-facto format, not a
  standard, if you reference it.
