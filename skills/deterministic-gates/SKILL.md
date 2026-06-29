---
name: deterministic-gates
description: "Use when something must be absolute rather than merely advised in prose — when setting up the quality pipeline, or when 'advisory' rules keep getting ignored, even without a request to 'automate the gates'. It turns prose rules into a real lock via hooks and CI that block work until the ordered gate pipeline passes; for the checklist those gates enforce, use definition-of-done."
allowed-tools: Read Bash Write Edit
license: Apache-2.0
metadata:
  role: operator
  version: 0.1.0
---

## When to Use

I reach for this the moment a rule has to be *absolute* and not merely *advised*. A line in a
CLAUDE.md, an AGENTS.md, a README, or a system prompt is advisory: probabilistic instructions
that a model — or a tired human at 2am — can deprioritize, forget across a long session, or
quietly skip "just this once." When the cost of skipping is real (a broken main branch, a
leaked secret, an unreviewed change shipping), advice is not enough. I convert the prose rule
into a deterministic lock: a hook and a CI job that run the checks and **block** — exit
non-zero, fail the turn, refuse the merge — until they pass. The anchor is **Shift-Left**, and
the operating slogan is "lock it in the linter/CI, not the reminder."

I run this when I'm first standing up the quality pipeline, and again whenever I notice the
same advisory rule being ignored in practice — that recurrence *is* the signal to promote it
from prose to a gate. This is the enforcement layer, so it is deliberately not its siblings:
`[[definition-of-done]]` is the *checklist* of what "done" means — the human-readable
contract; this skill is the machine that makes those criteria mechanically unskippable. And
advisory conventions ("prefer X over Y") belong in writing-rules prose; here I only encode the
ones that genuinely warrant a hard block. The ordered pipeline, the hook↔CI mirroring, the
pre-commit layer, and the session-start skill-injection idea live in
`references/gate-pipeline.md`.

## Procedure

1. **Configure a blocking hook for the must-pass checks.** Wire a hook that runs lint, type,
   unit tests, and the security review, and exits non-zero (refusing to let the turn or commit
   continue) on any failure. *Why:* a hook runs *outside* the model's reasoning, so it cannot
   be argued past or forgotten mid-session the way an advisory reminder can — the exit code is
   external enforcement, not a suggestion. A check that only prints a warning and lets work
   proceed is still advisory.
2. **Mirror the same gates in CI and in a local pre-commit.** Encode the identical checks in
   the server-side CI required-status check and in a local pre-commit hook, so the lock holds
   on the machine, at commit time, and at merge time. *Why:* a lock that exists in only one
   place has a hole — local-only checks get bypassed with `--no-verify`, and CI-only checks
   waste a full pipeline run on something a two-second local formatter could have caught. The
   cheap local layer catches most failures before they cost CI minutes; CI is the
   authoritative gate that no one can skip.
3. **Order the pipeline and skip no gate: lint → type → unit → build → integration → e2e →
   security → bundle.** Run them in that fixed sequence and fail the whole pipeline if any
   single gate fails. *Why:* a defined order makes the gate set auditable and reproducible, and
   a gate that is "temporarily skipped to save time" is just an advisory rule again — the
   discipline only holds if the set is complete every time.
4. **Shift-Left: front-load the cheap, fast gates.** Put the seconds-fast checks (lint, type,
   unit) before the slow, expensive ones (integration, e2e, full build, bundle analysis) so a
   failure surfaces in seconds rather than after an hour of pipeline. *Why:* moving quality
   upstream shrinks both the time tests take and the blast radius of a late failure; a fast,
   reliable signal is one the team actually trusts, and trust is what keeps people from
   routing around the gate.
5. **Give CI an owner — a Build Cop.** Name the person (a rotating role is fine) responsible
   for treating a red main-branch build as a stop-the-line event and unblocking it fast.
   *Why:* a gate that stays red for days trains the team to ignore it or merge around it, which
   silently demotes the lock back to advice; a clear owner keeps the signal green and credible.
6. **Make skill discovery itself a gate, not a habit.** Inject the routing/entry skill via a
   session-start hook and re-inject it on compaction, and add a test that fails if any action
   happens before that skill has loaded. *Why:* relying on the agent to *remember* to load the
   right skill is the same advisory trap one layer up — a session-start hook pushes the context
   in deterministically every time, and the failing-if-too-early test proves the load happened
   before work began rather than assuming it. (The routing entry skill is `[[dev-workflow]]`, the
   package's master loop.)
7. **Prove the gate blocks — don't assume it.** Deliberately introduce a failing case (a lint
   error, a failing test, a planted secret) and confirm the hook and CI actually refuse to
   proceed. *Why:* an unverified gate is indistinguishable from no gate; the evidence that it
   blocks is the only thing that separates a real lock from a comforting story about one.

The concrete hook runner, CI provider, and pre-commit framework are adaptable examples — the
rule is the substance: **advisory prose versus a deterministic lock**, and the lock must
demonstrably block. Swap in whatever runner the project already uses.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "Add the rule to CLAUDE.md / the README — that's enough." | Prose is advisory: the model or a human can deprioritize, forget, or skip it; it is probabilistic, not enforced. | For anything that must be absolute, encode it as a blocking hook + CI check (steps 1–2). |
| "The check prints a warning, so we're covered." | A warning that still lets work proceed is a soft gate — effectively advisory; nothing is actually prevented. | Make it a hard gate: exit non-zero and refuse to continue until it passes (step 1). |
| "Skip integration/e2e this once to save time." | A skipped gate is the advisory rule returning by the back door; the set only holds if it is complete every run. | Keep the full ordered pipeline; never drop a gate (step 3). Speed comes from Shift-Left ordering (step 4), not from omission. |
| "Run the heavy checks first / in any order." | Failures surface late and expensively, the signal feels slow, and people start routing around a gate they don't trust. | Front-load the cheap fast gates so failures surface in seconds (step 4). |
| "It's only in pre-commit — good enough." | Local hooks are bypassable (`--no-verify`) and don't run for everyone; the lock has a hole. | Mirror the same checks server-side as a required CI status (step 2). |
| "Assume the gate blocks because we wrote it." | An untested gate may pass everything silently and protect nothing. | Plant a failing case and confirm it is actually refused (step 7). |

## Pitfalls

- **Advisory-for-absolute** — using a prose rule or a reminder to enforce something that must
  be non-negotiable; the model and humans both deprioritize prose under load.
- **The warning that doesn't block** — a soft/warning gate that flags an issue but lets the
  merge or turn proceed is enforcement theater.
- **Skip-to-save-time** — dropping a gate "just this once" reopens exactly the hole the gate
  existed to close, and "once" becomes habit.
- **Lock with a hole** — checks in only one place (local-only or CI-only) so the rule is
  enforced for some paths and skippable on others.
- **The chronically-red build** — no owner, so a broken gate stays broken, the team learns to
  ignore it, and the lock decays back into advice.
- **Trusting skill discovery to habit** — assuming the agent will load the routing skill rather
  than forcing it via a session-start hook with a fail-if-too-early test.

## Verification (exit gate — do not advance until these pass)

- [ ] The hook actually **blocks** the turn/commit on failure — proven by a deliberately planted
      failing case, not assumed.
- [ ] The same gates run locally (pre-commit) **and** server-side in CI as a required status; no
      path bypasses the lock.
- [ ] The full pipeline order is enforced — lint → type → unit → build → integration → e2e →
      security → bundle — with no gate skipped.
- [ ] Cheap/fast gates run before slow/expensive ones (Shift-Left), so failures surface early.
- [ ] CI has a named owner (Build Cop) responsible for keeping the signal green.
- [ ] The routing/entry skill loads via a session-start hook (and re-injects on compaction)
      before any action, with a test that fails if work starts first.
