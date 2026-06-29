---
name: git-workflow-and-versioning
description: "Use when working with git history — shaping commits, choosing a release version, taming a pile of WIP changes before a PR, dealing with a long-lived branch, or hunting the change that introduced a regression — even on a one-line fix. It treats history as an engineering tool: each commit is one coherent, revertible unit; the message explains the why in the Conventional Commits format so semantic versioning and changelogs fall out automatically; branches stay short-lived and merge to trunk often; and a regression is found by binary search over history rather than by eye. For versioning a public API contract specifically, that's api-and-interface-design; this is the commit, the branch, and the release."
allowed-tools: Read Bash
license: Apache-2.0
metadata:
  role: executor
  version: 0.1.0
---

## When to Use

I reach for this whenever I touch history — making a commit, opening a branch, cutting a release,
or tracking down when a regression landed. The mindset is that history is a tool I'm building for
later, not a dump of changes: a clean, atomic, well-described history is what lets me revert one
thing safely, bisect to a culprit in minutes, and let tooling version and changelog the project for
me. So I shape it deliberately, even on a small change, because the small changes are most of the
history.

The concrete mechanism in the steps below is git, because it's near-universal — but the rules are
VCS-agnostic: *one coherent, revertible change per commit*, *integrate early*, *explain the why*,
*binary-search to isolate*. Two named standards do real work here — **Conventional Commits** for
message structure and **Semantic Versioning** for releases — because together they let `feat`,
`fix`, and breaking changes drive version bumps and changelogs automatically. The exact type set,
the breaking-change rules, and the semver mapping are in `references/conventional-commits.md`.

The atomic, simplification-only commit from `[[code-simplification]]` is the same discipline applied
upstream; this skill is where that history gets shaped, searched, and tagged.

## Procedure

1. **Make each commit atomic — one coherent, revertible change.** Keep a refactor out of a feature
   commit and formatting out of a logic commit. *Why:* an atomic commit can be reverted or
   cherry-picked on its own and is the unit a bisect searches; mixing concerns makes it effectively
   unrevertible and hides which change caused a regression.
2. **Keep branches short-lived and integrate to trunk frequently.** Favor small branches merged at
   least daily over a weeks-long divergence. *Why:* trunk-based integration keeps merges small and
   conflicts rare, while a long-lived branch accumulates integration debt that all lands at once —
   exactly when it's hardest to untangle.
3. **Write the message in the Conventional Commits format, explaining the why.** `type(scope):
   description` — `feat` and `fix` are the load-bearing types (others like `docs`, `refactor`,
   `perf`, `chore` are conventional add-ons); flag a breaking change with `!` or a `BREAKING
   CHANGE:` footer; let the body say *why* and note what you intentionally did **not** touch.
   *Why:* a structured message lets tooling derive semantic versioning and changelogs automatically
   (`feat`→MINOR, `fix`→PATCH, breaking→MAJOR), and a message about intent rather than the diff is
   what helps the next reader and the future bisect.
4. **Locate a regression by bisect, not by eye.** When something broke between two points in
   history, binary-search the commits to find the exact one that introduced it. *Why:* bisection
   finds the culprit in about log₂(N) steps instead of a linear scan — over ~1000 commits that's
   roughly 10 checks, not 500.
5. **Tag releases with semantic versioning.** Cut releases as `MAJOR.MINOR.PATCH`: MAJOR for an
   incompatible change, MINOR for a backward-compatible addition, PATCH for a backward-compatible
   fix. *Why:* a semver tag tells consumers at a glance whether an upgrade is safe, and it's the
   anchor the automated changelog and the Conventional Commits history map onto.

## Anti-shortcut table

| Tempting shortcut | Why it fails | What to do instead |
|---|---|---|
| "One big commit with everything in it." | A commit that mixes refactor, feature, and formatting can't be reverted or bisected without collateral. | Make each commit one coherent, revertible change (step 1). |
| "Keep this branch going until the feature's fully done." | A weeks-long branch accumulates integration debt that conflicts hard when it finally lands. | Keep branches short and integrate to trunk at least daily (step 2). |
| "The message can just restate what changed." | A diff-restating message adds nothing the diff doesn't; the *why* is what the next reader needs. | Write the why in Conventional Commits, plus what you didn't touch (step 3). |
| "Skip the commit convention — it's fussy." | Without `type:` prefixes, automated semver and changelog generation can't run. | Use Conventional Commits so versioning and changelogs derive automatically (step 3). |
| "I'll read through the commits to find what broke it." | Eyeballing hundreds of commits is slow and error-prone. | Binary-search history with bisect — about log₂(N) steps (step 4). |
| "It's a breaking change but I'll just bump MINOR." | A missed MAJOR bump tells consumers an upgrade is safe when it isn't. | Mark it breaking (`!` / `BREAKING CHANGE:`) so it maps to a MAJOR release (steps 3, 5). |

## Pitfalls

- **The giant mixed commit** — bundling unrelated changes makes the commit effectively
  unrevertible and breaks bisect's ability to attribute a fault.
- **The long-lived divergent branch** — drifts far from trunk and incurs a painful, all-at-once
  merge; integrate early instead.
- **The diff-restating message** — says what the diff already shows and omits the reasoning that
  can't be recovered later.
- **Skipping Conventional Commits** — a message with no `type:` prevents automatic semver and
  changelog generation, so versioning becomes manual and error-prone.
- **Omitting the breaking-change marker** — without `!` or a `BREAKING CHANGE:` footer, tooling
  misses the MAJOR bump and consumers upgrade into a break.

## Verification (exit gate — do not advance until these pass)

- [ ] Each commit is atomic and revertible (no mixed refactor+feature, no logic+formatting).
- [ ] Branches are short-lived and integrated to trunk frequently — no long-lived divergence.
- [ ] Commit messages follow Conventional Commits and explain the why; breaking changes carry `!`
      or a `BREAKING CHANGE:` footer.
- [ ] Regressions are located by bisect (binary search), not a manual scan.
- [ ] Releases are tagged with semantic versioning (MAJOR/MINOR/PATCH matching the change).
