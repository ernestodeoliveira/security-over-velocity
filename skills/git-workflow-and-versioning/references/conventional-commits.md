# Conventional Commits, Semantic Versioning, trunk-based — grounding & sources

Version-specific facts kept out of the body so a spec bump is a reference edit. Verified current as
of 2026-06-24.

## Conventional Commits (spec v1.0.0)

Message format:

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

- **Mandatory types:** only **`feat`** (a new feature) and **`fix`** (a bug fix) are required by the
  spec. The spec explicitly allows other types.
- **Conventional add-on types** (from the Angular convention, widely used): `build`, `chore`, `ci`,
  `docs`, `style`, `refactor`, `perf`, `test`, `revert`.
- **Breaking change:** signalled either by appending `!` after the type/scope (`feat(api)!: …`) or
  by a `BREAKING CHANGE: <description>` footer.
- Source: https://www.conventionalcommits.org/en/v1.0.0/ (retrieved 2026-06-24)

## Semantic Versioning (spec 2.0.0) and the mapping

`MAJOR.MINOR.PATCH`:
- **MAJOR** — incompatible API change.
- **MINOR** — backward-compatible functionality added.
- **PATCH** — backward-compatible bug fix.
- Source: https://semver.org/ (2.0.0, retrieved 2026-06-24)

Conventional Commits → Semantic Versioning, which is what enables automated version/changelog tools:

| Commit | Release bump |
|---|---|
| `fix:` | PATCH |
| `feat:` | MINOR |
| `BREAKING CHANGE:` / `type!:` | MAJOR |

## Trunk-based development

Developers collaborate on a single branch ("trunk") using short-lived feature branches, integrating
**at least once every 24 hours** (multiple times per day recommended). This keeps merges small and
avoids long-lived divergence.
- Source: https://trunkbaseddevelopment.com/ (retrieved 2026-06-24)

## git bisect (binary search over history)

`git bisect` performs a binary search across the commit range between a known-good and known-bad
point to find the commit that introduced a regression, reducing N commits to ~log₂(N) checks
(e.g. ~1024 commits → ~10 steps). The mechanism is git-specific; the *tactic* (binary search to
isolate) is general — see `[[systematic-debugging]]`.
- Source: https://git-scm.com/docs/git-bisect (retrieved 2026-06-24)

## Atomic commits

A commit should serve a single logical purpose and be revertible without side effects or collateral
conflicts; do not mix concerns (e.g. formatting with logic, refactor with feature) in one commit.
- Background: https://www.aleksandrhovhannisyan.com/blog/atomic-git-commits/ (retrieved 2026-06-24)
