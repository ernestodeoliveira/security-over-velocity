# Contributing

This package is authored against its own meta-skill. Before adding or changing a skill, read
**`skills/skill-authoring/SKILL.md`** — it is the authoritative authoring procedure
(intent → grounding → write → bundle → validate → trigger-optimize). This file is the short
version: the rules a contribution is checked against.

## Author a skill

1. **Follow `skill-authoring`.** Capture intent, ground load-bearing claims in current cited
   sources (context7 + web), write the five-section body, bundle resources, validate, and
   optimize the description for triggering. Cite the source or say "I don't know" — nothing
   load-bearing comes from memory. Version-specific facts go in the skill's `references/`.
2. **Frontmatter (closed key-set):** `name` (= folder, ≤64, `[a-z0-9-]`, no double hyphen),
   `description` (3rd person, ≤1024, opens with the trigger, states *what + when* without
   summarizing the procedure), `allowed-tools` (space-separated, least-privilege for the role),
   `license: Apache-2.0`, and `metadata` with `role` + `version`.
3. **Body (in order):** *When to Use* · *Procedure* (numbered, each step with its *why*) ·
   *Anti-shortcut table* (≥3 rows) · *Pitfalls* · *Verification* (objective exit checklist).
4. **Self-containment:** each Procedure stands on its own. Cross-references are *see-also*
   pointers (`[[slug]]`); a link to a skill that ships later must be registered under
   "Forward references" in `skills/README.md`.

## House constraints

- **Voice:** first person, senior — the author's own methodology. Explain the *why*; avoid
  bare MUST/ALWAYS. Don't attribute the methodology to third parties.
- **Vendor-neutral:** roles (orchestrator/executor) and tiers (most capable / cheapest model),
  not brands. Any concrete tool is an adaptable example, never a dependency.
- **Domain:** common software engineering only. The word-boundaried deny-list in
  `tools/scan_forbidden_terms.py` blocks out-of-domain vocabulary.
- **Assurance vocabulary:** use "evidence"/"proof".
- **Positive framing:** say what to do plus the alternative; a negative only as a hard boundary.

## Validate (must be green before a PR)

```bash
python3 tools/lint_frontmatter.py skills
python3 tools/scan_forbidden_terms.py
python3 tools/check_self_containment.py skills
```

These run in CI (`.github/workflows/skills-lint.yml`) and block the merge — the convention is
a deterministic gate, not a reminder. Add the skill's `evals/<slug>/evals.json` (quality
prompts) and `evals/<slug>/trigger-eval.json` (should/should-not-fire cases, including sibling
near-misses), and apply the `best_description` from the trigger-eval optimizer.

## Commits

Use **Conventional Commits** (`type(scope): description` — e.g., `feat(agent-security): …`,
`fix(tools): …`, `docs(readme): …`). Atomic commits; the message explains the *why*.
