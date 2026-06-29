---
name: skill-authoring
description: "Use when writing a new skill or improving an existing one, generating a skill package, or even when the request is just 'document this process' and nobody says the word skill. Creates, reviews, and packages SKILL.md files grounded in current cited sources and built to trigger on the right intent."
allowed-tools: Read Write Edit Bash Grep Glob
license: Apache-2.0
metadata:
  role: planner+executor
  version: 0.1.0
---

## When to Use

I use this whenever I'm turning a repeatable procedure into a skill, or sharpening one that
already exists — including when the ask is phrased as "write this down" or "document this
process" rather than "make a skill." It's the meta-standard every other skill in this package
is authored against, and it's the basis of the validation harness in `tools/`.

Two ideas anchor it: **progressive disclosure** (the always-loaded `description` is the
routing trigger; the body loads on a match; references load lazily) and **the description is
the trigger** (it must fire on its own, without summarizing the procedure). The version-specific
spec — frontmatter fields, limits, the three disclosure levels — lives in
`references/agentskills-spec.md` so this body stays lean.

## Procedure

1. **Capture the intent.** Pin down what the skill enables, *when* it should trigger (the user
   phrasings and contexts), and the output shape. *Why:* the trigger and the output contract are
   what the rest of the authoring serves; getting them wrong wastes every later step.
2. **Research and ground it.** For anything touching a library/tool/standard, pull the current
   official doc (context7) and research the web for current best practices, authoritative
   standards (e.g., OWASP), and the real common errors that feed the Pitfalls. Scan similar
   skills to align convention. Adversarially verify whatever is load-bearing and **cite the
   source or say "I don't know" and mark it uncertain**. Version-specific facts go in
   `references/` (updatable), with the citation. *Why:* nothing load-bearing should come from
   memory — versions drift and a stale threshold ships as fact.
3. **Write the SKILL.md.** Frontmatter: `name` = folder (≤64, `[a-z0-9-]`, no double hyphen);
   `description` in 3rd person (≤1024) that opens with the trigger and states *what + when* but
   **does not summarize the procedure**; least-privilege `allowed-tools`; `license`/`metadata`.
   Body, in order: *When to Use* · *Procedure* (numbered, each step with its *why*) ·
   *Anti-shortcut table* (temptation → why it fails → what to do, ≥3 rows) · *Pitfalls* ·
   *Verification* (objective exit checklist). Write imperatively with examples and the *why* —
   not bare MUST/ALWAYS. *Why:* a summarizing description becomes a shortcut the agent takes;
   an anti-shortcut table and an exit gate stop it rationalizing past the discipline.
4. **Bundle resources and keep the body lean.** A `scripts/` for work every invocation would
   otherwise rewrite; `references/` for large or version-specific docs (add a table of contents
   if >100 lines, keep references one level deep); `assets/` for templates. Target <500 lines.
   *Why:* progressive disclosure — a dormant skill should cost ~0 context.
5. **Validate against the harness and the triggers.** Run the three deterministic checks green
   (`tools/lint_frontmatter.py`, `tools/scan_forbidden_terms.py`, `tools/check_self_containment.py`
   — wrapped by `scripts/validate_skill.sh`). Run 2–3 real prompts for quality against a
   *no-skill control* (the variance is itself a signal). Then optimize the `description` in a
   trigger eval loop — should-fire and should-not-fire cases including **sibling near-misses** —
   and apply the `best_description` chosen on the held-out split. *Why:* a description that
   reads fine to its author still mis-fires against siblings; measured triggering beats taste.
6. **Match the form to the failure, then version it.** Skips-a-rule → an anti-shortcut/prohibition
   row; wrong-shaped output → a positive recipe; omits-an-element → a REQUIRED slot. Keep it
   tool-agnostic (roles/tiers, not products) and bump `metadata.version`. *Why:* the fix should
   target the actual failure mode, not add generic sternness.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Write the description as just 'what it does'." | A what-only description under-triggers; the description is the always-loaded routing signal. | Open with the trigger, carry *when + what*, stay slightly pushy (step 3). |
| "Put everything in one big SKILL.md." | A bloated body costs context on every trigger and buries the procedure. | Progressive disclosure: lean body, push detail into `references/` with a pointer (step 4). |
| "I know this standard — write it from memory." | Versions drift; a stale threshold or category ships as fact. | Ground via context7/web; cite or mark uncertain; version-specifics to `references/` (step 2). |
| "Summarize the procedure in the description." | A summarizing description becomes a shortcut the agent takes instead of loading the body. | Keep the description to *what + when*; the steps live in the body (step 3). |
| "Skip the trigger eval — the description reads fine." | It can read fine and still fire on a sibling's intent. | Run the trigger eval with near-misses; apply `best_description` on the held-out split (step 5). |

## Pitfalls

- **A "what it does" description** with no "when" — the classic under-triggering failure.
- **A giant SKILL.md** instead of progressive disclosure — context cost on every load.
- **Rewriting the same helper** across invocations instead of bundling a script.
- **Rigid MUST/ALWAYS with no why** — today's models follow the reasoning, not the shouting.
- **Publishing without testing the trigger**, or frontmatter with no `allowed-tools` (over-broad permission).
- **No anti-shortcut table or exit criteria** — the agent then rationalizes skipping the discipline.

## Verification (exit gate — do not advance until these pass)

- [ ] The three deterministic checks pass green over the skill (run `scripts/validate_skill.sh`).
- [ ] Load-bearing claims are grounded with cited sources (context7/web), not memory; version-specifics live in `references/`.
- [ ] The `description` opens with the trigger, is 3rd person, ≤1024 chars, and does **not** summarize the procedure.
- [ ] `allowed-tools` is least-privilege for the role; the body is lean (<500 lines) with pointers; repeated work became a script.
- [ ] A trigger eval ran with sibling near-misses, and `best_description` from the held-out split is applied.
- [ ] The convention is locked by the CI lint (see `[[deterministic-gates]]`), not just a reminder; bundled files were audited per `[[agent-security]]`.
