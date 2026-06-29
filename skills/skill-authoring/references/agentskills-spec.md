# Agent Skills / SKILL.md spec — reference for `skill-authoring`

> The version-specific spec facts live here so the skill body stays lean. Retrieved
> 2026-06-23 from the open Agent Skills specification (agentskills.io) and the Agent Skills
> platform docs. There is no single numbered spec version on the source pages; treat this as
> a snapshot and re-check before relying on edge specifics.

## Contents
- [Anatomy](#anatomy)
- [Frontmatter fields](#frontmatter-fields)
- [Naming rules](#naming-rules)
- [Progressive disclosure (3 levels)](#progressive-disclosure-3-levels)
- [Authoring limits & conventions](#authoring-limits--conventions)
- [Validation](#validation)
- [Sources](#sources)

## Anatomy

A skill is a directory containing at minimum a `SKILL.md` (YAML frontmatter + Markdown
body). Optional sibling directories: `scripts/` (executable code), `references/`
(documentation loaded as needed), `assets/` (templates/icons/fonts used in output).

## Frontmatter fields

| field | required | limit / notes |
|---|---|---|
| `name` | yes | ≤64 chars; lowercase letters, numbers, hyphens (`[a-z0-9-]`); must equal the parent directory name. |
| `description` | yes | 1–1024 chars; non-empty; states what the skill does **and** when to use it, with trigger keywords; written in 3rd person (it is injected into the system prompt). |
| `allowed-tools` | no (Experimental) | a single space-separated string of pre-approved tools the skill may use (e.g., `Bash(git:*) Read`). Support varies across agent implementations. |
| `license` | no | a license name or a reference to a bundled license file. |
| `compatibility` | no | ≤500 chars; environment requirements. Most skills do not need it. |
| `metadata` | no | a string key–value map for client-specific properties. |

> This package uses a **closed key-set** (`name`, `description`, `allowed-tools`, `license`,
> `metadata`) and carries `role`/`version` under `metadata`. That is a house convention on top
> of the open spec, enforced by `tools/lint_frontmatter.py`.

## Naming rules

- ≤64 chars; `[a-z0-9-]`; must **not** start or end with a hyphen; must **not** contain consecutive hyphens (`--`); must match the parent directory.
- Platform docs additionally: no XML tags in `name`/`description`; `name` cannot contain the reserved words `anthropic` or `claude`.
- Recommended naming is a gerund (`processing-pdfs`, `analyzing-spreadsheets`) or a noun phrase (`pdf-processing`); avoid vague names (`helper`, `utils`).

## Progressive disclosure (3 levels)

1. **Metadata** (`name` + `description`, ~100 tokens) — always loaded at startup, for every installed skill. This is the routing layer; the `description` is the trigger.
2. **SKILL.md body** — loaded only when the skill triggers. Recommended **under 5000 tokens / under 500 lines**.
3. **Bundled resources** (`scripts/`, `references/`, `assets/`) — loaded only as needed. Scripts execute via bash and their *code never enters context* (only output does), so bundled content is effectively unlimited until accessed.

## Authoring limits & conventions

- Keep the body under 500 lines; split detail into bundled files as you approach the limit.
- Reference other files with relative paths and keep references **one level deep** from `SKILL.md` (an agent may only partially read deeply nested files).
- For a reference file longer than ~100 lines, add a table of contents at the top so the full scope is visible on a partial read.
- Match degrees of freedom to task fragility: high freedom → prose instructions; low freedom → an exact script.
- Only add context the model does not already have — the context window is shared.

## Validation

- The reference validator is `skills-ref` — e.g., `skills-ref validate ./my-skill` checks frontmatter validity and naming conventions.
- This package adds three deterministic checks in `tools/` (frontmatter+structure, forbidden-term/domain scan, self-containment) wired into CI — see `CONTRIBUTING.md`.
- Use only skills from trusted sources; a malicious skill can misuse tools or exfiltrate data, so audit all bundled files (SKILL.md, scripts, assets) before use — see the `agent-security` skill.

## Sources

- Specification — Agent Skills (agentskills.io) — https://agentskills.io/specification — retrieved 2026-06-23 — high
- Agent Skills overview (platform docs) — https://platform.claude.com/docs/en/docs/agents-and-tools/agent-skills/overview — retrieved 2026-06-23 — high
- Agent Skills authoring best practices (platform docs) — https://platform.claude.com/docs/en/docs/agents-and-tools/agent-skills/best-practices — retrieved 2026-06-23 — high
- "Equipping agents for the real world with Agent Skills" (engineering blog) — https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills — retrieved 2026-06-23 — high

**Uncertain / verify before quoting:** the literal phrase "least-privilege" is not on the
fetched spec/best-practices pages (it is an inference from the "pre-approved tools"
semantics); `allowed-tools` is marked Experimental and its exact syntax was confirmed only
on agentskills.io; there is no numbered spec version on the source pages.
