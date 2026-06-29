# Brand contract — starter template for `design-as-code`

The single source of truth for a product's visible identity. Copy this into the repo (e.g.
`design/brand-contract.md` plus a machine-readable `design/tokens.json`), fill it in, and generate every
surface from it. The deterministic PR gate reads the parts that can pass/fail without judgment: the
banned-word list (a copy lint), the tokens file (a structural diff), and the accessibility thresholds
(automated scans). Adapt the token names and format to whatever the project already uses — the load-bearing
part is *one source of truth, gated*.

## 1. Design tokens (the machine-readable core)

Keep the authoritative values in a tokens file the stylesheet and components both import, so they can't
disagree. Example shape:

```json
{
  "color": {
    "brand-primary":   { "$value": "#1A56DB" },
    "brand-on-primary":{ "$value": "#FFFFFF" },
    "text-default":    { "$value": "#111827" },
    "surface":         { "$value": "#FFFFFF" }
  },
  "space":  { "1": {"$value":"4px"}, "2": {"$value":"8px"}, "3": {"$value":"12px"}, "4": {"$value":"16px"} },
  "radius": { "sm": {"$value":"4px"}, "md": {"$value":"8px"} },
  "type":   { "font-sans": {"$value":"Inter, system-ui, sans-serif"},
              "size-body": {"$value":"16px"}, "size-h1": {"$value":"32px"} }
}
```

Rule: a color/spacing/type value used in any surface must resolve to a token here — no inline literals.

## 2. Voice & tone

- **Voice (constant):** <e.g. plain, direct, confident without hype>
- **Tone (varies by context):** <e.g. errors are calm and actionable; empty states are encouraging>
- **Reading level / person:** <e.g. second person, short sentences>

## 3. Layout grammar

- **Spacing scale:** only the `space` tokens above (no arbitrary margins).
- **Grid:** <e.g. 12-column, 72px max content gutter>
- **Composition rules:** <e.g. one primary action per view; cards align to the spacing scale>

## 4. Banned defaults (the copy/visual lint)

The list the banned-word filter enforces, to keep the generic templated aesthetic out. Adapt to taste:

- **Banned copy:** <e.g. "Unleash", "Supercharge", "Seamless", "Revolutionary", "Game-changer">
- **Banned visual defaults:** unrepainted gradient blobs; centered hero + three identical rounded cards as
  the default layout; default system font where a brand font exists; shadow-and-rounded-everything.

## 5. Accessibility floor (AA — gated by automated scans)

State the AA numbers honestly (full criteria and citations in `references/wcag-aa.md`):

- Text contrast **≥ 4.5:1** (normal), **≥ 3:1** (large ≥18pt/~24px or 14pt bold); compared **unrounded**.
- Non-text / UI-component contrast **≥ 3:1**.
- Visible keyboard-focus indicator; full keyboard operability.
- Pointer target **≥ 24×24 CSS px** (AA minimum, measured on the **hit area** not the glyph). 44×44 is the
  AAA / platform figure, not AA.

> Automated scans are necessary, not sufficient: focus order, meaningful alt text, and perceivable focus
> stay in human review.

## 6. Inputs from a design tool (subordinate to this contract)

A finalized design may feed in as additional context — variables → tokens, auto-layout → flex/grid — but it
is always **subordinate** to this contract. Repaint with these tokens; don't let a design tool's built-in
defaults become the product's look.
