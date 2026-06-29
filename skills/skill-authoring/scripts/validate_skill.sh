#!/usr/bin/env bash
# validate_skill.sh — run the package's three deterministic checks over one skill (or all).
#
# Why bundle this: every authoring pass runs the same three tools in the same order. Bundling
# the wrapper means the procedure doesn't reinvent the invocation each time, and the checks
# stay identical to what CI runs (skills-lint.yml) — local and CI fail for the same reason.
#
# Usage:
#   scripts/validate_skill.sh                      # check all skills under skills/
#   scripts/validate_skill.sh skills/agent-security  # check one skill
#
# The self-containment check needs repo context (the set of known slugs + the forward-reference
# registry in skills/README.md), so this resolves the repo root and runs from there.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../../.." && pwd)"
cd "${REPO_ROOT}"

TARGET="${1:-skills}"
PY="${PYTHON:-python3}"

echo "== lint_frontmatter =="
"${PY}" tools/lint_frontmatter.py "${TARGET}"
echo
echo "== scan_forbidden_terms =="
"${PY}" tools/scan_forbidden_terms.py "${TARGET}"
echo
echo "== check_self_containment =="
"${PY}" tools/check_self_containment.py "${TARGET}"
echo
echo "All three checks passed for: ${TARGET}"
