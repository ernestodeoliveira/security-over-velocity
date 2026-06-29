# ADR-NNNN: <short title of the decision>

- **Status:** Proposed | Accepted | Superseded by [ADR-MMMM](MMMM-title.md) | Deprecated
- **Date:** YYYY-MM-DD
- **Deciders:** <roles, not names if you prefer; who owned the call>

## Context

The forces at play: the problem being solved, the constraints, the requirements, and anything
that bounds the choice (deadlines, existing systems, team skills, compliance). Explain *why a
decision is needed here* — not the solution yet. This is where the "why" lives.

## Decision

The option chosen, stated plainly: "We will …". Include the *what* (which option) **and** the
*why* (the justification that makes this the right call given the Context above).

## Considered options

The alternatives that were genuinely on the table, each with the reason it lost. This is the most
valuable section — it stops a future reader rediscovering and re-debating a tempting wrong path.

- **Option A — <name>:** <how it would work>. Rejected because <reason>.
- **Option B — <name>:** <how it would work>. Rejected because <reason>.
- **Option C — <chosen>:** <how it works>. Chosen because <reason it beat A and B>.

## Consequences

What becomes true once this is in force — the good, the bad, and the newly-accepted tradeoffs.
Include follow-on work, risks taken on, and what this makes harder later. Honest consequences are
what let the next decision build on this one instead of being surprised by it.

---

*Conventions:* one decision per record; keep it to one or two pages (split if it's really several
decisions). Once **Accepted**, treat the record as immutable — to change course, write a new ADR
and set this one's status to *Superseded by ADR-MMMM* with a forward link, rather than editing the
conclusion or deleting the file. Store ADRs in the repo (e.g. `docs/adr/`) so they're versioned and
reviewed with the code.
