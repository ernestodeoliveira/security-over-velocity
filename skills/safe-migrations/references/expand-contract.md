# Expand-contract migrations, deprecation & dead-code — grounding & sources

The pattern, its provenance, the HTTP deprecation conventions, and the heuristic numbers kept out of
the body. Retrieved 2026-06-24 and confirmed current as of 2026-06. The body uses neutral pattern
names; people/vendors are cited here only.

## Parallel Change / expand-and-contract (named pattern)

Make a backward-incompatible change to a persisted contract safely by splitting it into three phases:

1. **Expand** — add the new while keeping the old; code supports both (dual-write, read-either).
2. **Migrate** — move all readers and writers to the new.
3. **Contract** — remove the old only once nothing uses it.

- Source: "Parallel Change", martinfowler.com (Danilo Sato), aka "expand and contract":
  https://martinfowler.com/bliki/ParallelChange.html (published 2014; three-phase structure and the
  "expand and contract" alias confirmed verbatim, retrieved 2026-06-24)
- For persisted data, the steps are delivered as separately-deployed, individually-verified changes:
  add new + dual-write, backfill, switch reads, stop writing old, drop old.
  - Source: Tim Wellhausen, "Expand and Contract" pattern paper:
    https://www.tim-wellhausen.de/papers/ExpandAndContract/ExpandAndContract.html (retrieved 2026-06-24)
- Provenance (references only): documented as a refactoring strategy by Joshua Kerievsky (2006); the
  zero-downtime persisted-data variant is associated with Michael T. Nygard, *Release It!*

**N/N-1 compatibility** is the load-bearing invariant: new code must work with the old schema and old
code must work with the new, because both run simultaneously during rollout (and on rollback).

## Backfill discipline (named pattern; specific sizes are heuristics)

Migrate historical data with a job that is **idempotent** (safe to re-run; a retried batch never
double-applies), **resumable** (tracks progress, restarts where it stopped), and **paced/batched**
(bounded batches with pauses / replica-lag checks). Specific values — "1,000 rows per transaction",
"one batch per second" — are **illustrative example sizes to tune, not standards.**
- Source: Jonathan Hall, "Database migration tips & tricks":
  https://jhall.io/archive/2022/05/12/database-migration-tips-tricks/ (retrieved 2026-06-24)

## Online schema change (named pattern, vendor-neutral)

A large table can be altered without a long write-blocking lock by copying rows into a shadow/ghost
table kept in sync with live writes, then atomically swapping it in. The sync is either **triggerless**
(capture the DB's change/replication log) or **trigger-based** (install triggers mirroring writes).
- Source: github/gh-ost (triggerless, reads the binary log) and Percona pt-online-schema-change
  (trigger-based): https://github.com/github/gh-ost (retrieved 2026-06-24). Describe the technique
  generically; tool/vendor names stay here.

## Deprecation vs. removal (HTTP conventions)

- **Deprecation** (advisory warning, the thing keeps working): the **`Deprecation` HTTP response
  header** is now **RFC 9745, Standards Track (March 2025)**, registered permanently in the IANA HTTP
  Field Name Registry — *not* "just an Internet-Draft".
  - https://www.rfc-editor.org/info/rfc9745/ (retrieved 2026-06-24)
- **Sunset** (the removal date): the **`Sunset` HTTP header field** is **RFC 8594 (May 2019), but
  Informational, NOT Standards Track** — describe it as a documented header field, not a binding
  Internet Standard. The spec says clients SHOULD treat it as a hint, not a binding commitment.
  - https://www.rfc-editor.org/rfc/rfc8594.html (retrieved 2026-06-24)
- A removed HTTP endpoint conventionally answers **410 Gone** (defined in RFC 9110, HTTP Semantics).
- Do **not** conflate `Deprecation` (the warning, RFC 9745) with `Sunset` (the removal date, RFC 8594).
- **Compulsory vs. advisory**: deprecation is advisory (works, but discouraged); removal/sunset is
  compulsory end-of-life. Mark deprecation with a concrete **removal trigger** so the contract phase
  actually happens.

## Dead / zombie code (named practice; numbers are heuristics)

Surface candidate dead code with static analysis, dynamic coverage, and reference search, then
**corroborate** a tool's "unused" verdict with call-path, ownership, and history before deleting —
tools miss dynamic/reflective/serialized usage and public-API surface.
- **Calibration heuristics, not standards:** a "no commits in 6+ months / no owner" window is only a
  prioritization signal, never proof — no authoritative source defines a staleness threshold. Do
  **not** cite unsourced prevalence figures ("16% of methods dead", "up to 70% unused") from vendor
  blogs as fact.
- "Owner of the change migrates their own consumers" is **ordinary ownership practice** — state it
  plainly; do not dress it up as a proprietary capitalized "rule".

## Flag / dual-path cleanup after full rollout (heuristic)

Once the new path serves everyone, remove the redundant old branch promptly and track it with an owner
and expiry. Specific numbers ("30 days after 100% rollout", "<50 active flags") are vendor example
targets — heuristics, not standards.
- https://docs.devcycle.com/best-practices/tech-debt/ (retrieved 2026-06-24)
