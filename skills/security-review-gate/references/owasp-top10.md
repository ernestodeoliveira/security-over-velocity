# OWASP Top 10 — version-specific reference for `security-review-gate`

> Version-specific facts live here (not in the body) so a standard refresh is a reference
> edit, not a skill rewrite. Retrieved 2026-06-23. Re-check the sources before relying on
> edition/ranking specifics.

## Contents
- [Current edition](#current-edition)
- [The 2025 categories](#the-2025-categories)
- [How each category maps to a diff review](#how-each-category-maps-to-a-diff-review)
- [Where the review runs](#where-the-review-runs)
- [Sources](#sources)

## Current edition

As of 2026-06-23 the current published edition is **OWASP Top 10:2025** (the 8th
installment), which supersedes **OWASP Top 10:2021**. The project landing page states the
most current released version is the 2025 list and files 2021/2017 as previous versions.
The 2025 list was presented as a release candidate at OWASP Global AppSec in November 2025
and finalized in early 2026 — if you cite a publication date, verify it against the source
rather than asserting one. If a newer edition has shipped since retrieval, update this file.

## The 2025 categories

| id | category | one-line |
|---|---|---|
| A01:2025 | Broken Access Control | Failures enforcing user permissions/access restrictions; remains #1; SSRF (the former A10:2021) is folded in here for 2025. |
| A02:2025 | Security Misconfiguration | Improper setup/hardening of apps, frameworks, and systems; rose from #5 (2021). |
| A03:2025 | Software Supply Chain Failures | Compromise across dependencies, build systems, and distribution; the broadened successor to A06:2021 *Vulnerable and Outdated Components*. |
| A04:2025 | Cryptographic Failures | Weak protection of data in transit/at rest; fell from #2 (2021). |
| A05:2025 | Injection | Untrusted input altering commands/queries — includes SQL injection and XSS; fell from #3 (2021). |
| A06:2025 | Insecure Design | Missing/ineffective controls and threat modeling at the design level; fell from #4 (2021). |
| A07:2025 | Authentication Failures | Broken authentication and identity verification; renamed from A07:2021 *Identification and Authentication Failures*. |
| A08:2025 | Software or Data Integrity Failures | Code/data and CI/CD changes accepted without integrity checks (insecure deserialization, unsigned updates). |
| A09:2025 | Security Logging & Alerting Failures | Inadequate logging/monitoring/alerting that delays breach detection; renamed from *Security Logging and Monitoring Failures*. |
| A10:2025 | Mishandling of Exceptional Conditions | Improper error/exception handling and fail-secure logic; a new category for 2025. |

> Note for authors who learned the 2021 list: XSS is part of **Injection (A05)**, SSRF is
> part of **Broken Access Control (A01)**, and *Vulnerable and Outdated Components* is now the
> broader **Software Supply Chain Failures (A03)**.

## How each category maps to a diff review

Read the diff against each category and ask the concrete question:

- **A01 Access control** — does every new endpoint/handler enforce authz server-side? Any object reference reachable without an ownership check? Any new outbound fetch that takes a user-controlled URL (SSRF)?
- **A02 Misconfiguration** — debug flags, permissive CORS, default credentials, verbose error pages, open storage buckets introduced by the change?
- **A03 Supply chain** — new or bumped dependencies? Run Software Composition Analysis (see `sbom-sca.md`); no install of an unvetted package in the diff.
- **A04 Cryptographic** — secrets in code/config, weak/ureviewed algorithms, data that should be encrypted at rest/in transit and isn't?
- **A05 Injection** — any string-built query/command/markup from input? Parameterize; encode on output.
- **A06 Insecure design** — is the control missing by design rather than miscoded? Flag for a design discussion, not a line fix.
- **A07 Authentication** — session/token handling, password storage, rate limiting on auth paths.
- **A08 Integrity** — deserialization of untrusted data, unsigned update/download paths, CI/CD changes.
- **A09 Logging & alerting** — security-relevant events logged (without leaking secrets/PII), and an alert exists for the symptom.
- **A10 Exceptional conditions** — error paths fail secure (deny on error), no sensitive detail in error responses.

## Where the review runs

- **At the PR, as a lock (Shift-Left):** make the security review a required, blocking status check on the protected branch — defects are cheapest to fix early, and a blocking check is deterministic where a reminder is advisory.
- **Supply-chain audit:** at adoption (sandbox), at the PR, and on a recurring schedule — a vulnerability can be disclosed after a dependency was adopted (see `sbom-sca.md`).
- **Severity gate:** Critical **and** Important block the merge; Important is not deferred to "later".

## Sources

- OWASP Top Ten project landing page (states 2025 is the current released version) — https://owasp.org/www-project-top-ten/ — retrieved 2026-06-23 — high
- OWASP Top 10:2025 edition page (the 10 categories with A0x:2025 ids) — https://owasp.org/Top10/2025/ — retrieved 2026-06-23 — high
- OWASP Top 10:2025 Introduction (8th installment; SSRF→A01, A03 broadens A06:2021, A10 new) — https://owasp.org/Top10/2025/0x00_2025-Introduction/ — retrieved 2026-06-23 — high
- OWASP Top 10:2021 (previous edition, for the id/rank comparison notes) — https://owasp.org/Top10/2021/ — retrieved 2026-06-23 — medium

**Uncertain / verify before quoting:** the exact official publication date of the 2025
edition was not confirmed from an OWASP page; the per-category one-line notes are condensed
from the Introduction page rather than each category's full sub-page.
