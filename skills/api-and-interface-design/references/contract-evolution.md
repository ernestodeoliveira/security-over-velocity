# Contract design & evolution — grounding & sources

Version-specific facts kept out of the body so a standards change is a reference edit. The body
uses the principle *names* (lexicon); provenance is here.

## Hyrum's Law

"With a sufficient number of users of an API, it does not matter what you promise in the contract:
all observable behaviors of your system will be depended on by somebody." This is why the body
treats every observable behavior — even undocumented — as a potential dependency and pushes for a
minimal surface.
- Source: https://www.hyrumslaw.com/ (retrieved 2026-06-24)

## Semantic Versioning (spec 2.0.0)

`MAJOR.MINOR.PATCH`:
- **MAJOR** — an incompatible (breaking) API change.
- **MINOR** — backward-compatible functionality added.
- **PATCH** — a backward-compatible bug fix.

This is what lets "additive change" ship as a MINOR and signals to consumers whether an upgrade is
safe.
- Source: https://semver.org/ (2.0.0, retrieved 2026-06-24)

## Data minimization in API design

Default to exposing the minimal data and surface; require explicit opt-in (specific
fields/parameters) for more. Reducing the exposed surface lowers both Hyrum's-Law coupling and
privacy/security exposure.
- Source: W3C TAG, "Data Minimization in Web APIs" — https://www.w3.org/2001/tag/doc/APIMinimization
  (retrieved 2026-06-24)

## Backward compatibility & deprecation

Prefer additive, backward-compatible change; when a break is unavoidable, introduce a new version
and run a deprecation window with a **concrete removal trigger** (a date or condition), not an
open-ended "deprecated" label. Common practice gives consumers months of notice with a specific
sunset.
- Background: https://zuplo.com/learning-center/api-versioning-backward-compatibility-best-practices
  (retrieved 2026-06-24)

## Consumer-driven contract testing

Define the contract from the consumers' actual expectations and verify it in CI, so a provider
change that breaks a documented expectation fails before deployment rather than in a caller's
production. The specific tooling (e.g. a contract broker) is an adaptable example — the rule is
"test the contract against its callers".
- Background: Microsoft Engineering Playbook, consumer-driven contract testing —
  https://microsoft.github.io/code-with-engineering-playbook/automated-testing/cdc-testing/
  (retrieved 2026-06-24)

## Separate the internal model from the API model

Exposing the storage/domain model directly as the API response couples the contract to schema
migrations; map an explicit response shape with a deliberate boundary instead.
- Background: https://stellarcode.io/blog/advanced-api-development-best-practices-2026/ (retrieved 2026-06-24)
