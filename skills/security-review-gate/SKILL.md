---
name: security-review-gate
description: "Use when merging a code change that touches authentication, access control, user input, sensitive data, error handling, configuration, or dependencies, to catch security vulnerabilities in the diff — even if no one asked for a security review. It is the dedicated review of a code change against the OWASP Top 10; for general readability and design use a code review, and for protecting the agent's own tools, memory, and data egress use agent security."
allowed-tools: Read Grep Glob
license: Apache-2.0
metadata:
  role: reviewer
  version: 0.1.0
---

## When to Use

I run this as the dedicated **security** pass over a change, before merge. It's distinct from
`[[code-review-gate]]` (which covers correctness, readability, design, security, and
performance as five axes) — here security is the whole job, against a named standard. It's
also distinct from `[[agent-security]]`, which protects the *agent* (untrusted components,
memory, egress); this gate reviews the *application diff*. I run it on every step, and I treat
auth, access control, user input, sensitive data, error handling, configuration, and
dependency changes as hard triggers even when nobody asked.

The anchor is the current OWASP Top 10 and Shift-Left: find it early, at the PR, where it's
cheapest. The edition-specific category list lives in `references/owasp-top10.md` so a
standard refresh is a reference edit, not a rewrite.

## Procedure

1. **Review in fresh, adversarial context.** Look at the diff plus the acceptance criteria —
   not the authoring history. *Why:* whoever verifies isn't whoever wrote it; seeing the
   reasoning that produced the code biases the reviewer toward accepting it.
2. **Walk the OWASP Top 10 categories the change touches**, asking the concrete question per
   category (access control and SSRF, injection incl. XSS, cryptographic handling,
   authentication, software/data integrity, logging & alerting, exceptional conditions,
   misconfiguration, insecure design, supply chain). *Why:* a named checklist catches the
   classes where real vulnerabilities cluster; ad-hoc reading misses whole categories. See
   `references/owasp-top10.md` for the per-category questions.
3. **Run the supply-chain audit on any dependency change.** SCA + SBOM for new, bumped, or
   transitive dependencies; flag known CVEs and disallowed licenses. *Why:* a dependency can
   introduce a vulnerability with zero application-code change (A03:2025 Software Supply Chain
   Failures). For the adoption-time sandbox of a *new* component, see `[[agent-security]]`.
4. **Classify and block.** Mark each finding Critical / Important / Minor; resolve **Critical
   and Important before merge**. *Why:* an Important finding is an exploitable defect — deferring
   it to "later" is how "later" becomes "never."
5. **Lock it as a PR gate (Shift-Left), and re-scan on a schedule.** Make the review a
   required, blocking status check, and run a recurring dependency scan. *Why:* advisory prose
   is forgotten and a CVE can be disclosed after adoption; a deterministic gate blocks, a
   reminder only asks.
6. **Apply each finding with rigor.** Implement every Critical and Important finding, or
   rebut it with evidence — never performatively accept it or silently drop it. *Why:* a
   review only protects the merge if its findings are acted on, not nodded at. (See
   `[[receiving-code-review]]` for that discipline in depth.)

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Run the security review only at the very end." | Late findings are the most expensive and tend to ship anyway under deadline pressure. | Shift-Left: run it at the PR as a blocking check, and re-scan dependencies on a schedule (step 5). |
| "Fix Critical now, backlog the Important ones." | An Important finding is exploitable; the backlog is where security debt goes to be forgotten. | Block the merge on Critical **and** Important (step 4). |
| "No app code touches auth, so skip the dependency audit." | A bumped or transitive dependency can introduce a CVE with no app-code change. | Run SCA/SBOM on any dependency change, independent of the app diff (step 3). |
| "It's a tiny diff — eyeball it." | Injection and access-control bugs hide in a single line. | Walk the OWASP categories the change touches, every time (step 2). |

## Pitfalls

- **Running it only at the end** instead of as a PR gate — the finding arrives too late to act on cheaply.
- **Ignoring Important findings** — they block; they are not backlog.
- **Treating SCA/SBOM as optional** — supply chain is now a top category, not an afterthought.
- **Collapsing it into the general code review** — the security axis inside `[[code-review-gate]]` is a smell test; this gate is the dedicated, standard-anchored pass. Run both.
- **Confusing it with `[[agent-security]]`** — that one vets the components and channels the agent uses; this one reviews the application change.

## Verification (exit gate — do not advance until these pass)

- [ ] The diff was reviewed in fresh context against the current OWASP Top 10 categories it touches.
- [ ] SCA/SBOM ran on every new/changed dependency; no pending high-severity alert.
- [ ] No open Critical or Important finding — both classes were resolved (or rebutted with evidence) before merge.
- [ ] The review ran at the PR as a blocking check (Shift-Left), not as an after-the-fact note.
