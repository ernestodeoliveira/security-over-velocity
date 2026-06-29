# ADR format — grounding & sources

Provenance for the Architecture Decision Record convention used in `SKILL.md` and
`assets/adr-template.md`. The body and template stay vendor-neutral; the citations are here.

## The ADR convention and the lightweight template

An ADR is a short document capturing one architecturally-significant decision, its context, and
its consequences. The original lightweight template established the five core fields **Title,
Status, Context, Decision, Consequences**.
- Source: "Documenting Architecture Decisions", cognitect.com, 2011-11-15 —
  https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions (retrieved 2026-06-24)

## MADR (Markdown Any Decision Records)

The current, actively-maintained template family extends the original with **Decision Drivers**,
**Considered Options**, and **Pros and Cons of the Options** (plus optional YAML front matter for
status/date/deciders). MADR 4.0.0 was released in September 2024.
- Source: MADR — https://adr.github.io/madr/ (retrieved 2026-06-24)
- Templates: https://adr.github.io/adr-templates/ (retrieved 2026-06-24)

## Status lifecycle and immutability

Standard statuses: **Proposed → Accepted**, then **Superseded** (replaced by a newer ADR, linked
forward) or **Deprecated** (no longer applies, no replacement). Once **Accepted**, an ADR is treated
as immutable — only typo/link fixes, never a changed conclusion; a change of mind is a *new*
superseding ADR. This is why the body says "supersede, don't delete".
- Source: https://adr.github.io/ (retrieved 2026-06-24)

## Storage and size

ADRs are stored in version control alongside the code (a `docs/adr/` directory is the common
convention) and kept short — one to two pages, one decision each; a longer record usually means
several decisions that should be split.
- Source: AWS Prescriptive Guidance, "ADR process" —
  https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html (retrieved 2026-06-24)

## Standards context

The capture of architecture decisions and their rationale is also recognized at the standards
level (ISO/IEC/IEEE 42010:2022, architecture description), which treats decisions and rationale as
first-class architecture information.
- Reference: http://www.iso-architecture.org/ieee-1471/ (retrieved 2026-06-24)
