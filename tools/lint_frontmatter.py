#!/usr/bin/env python3
"""lint_frontmatter.py — structural gate for every SKILL.md in the package.

Why this exists: a SKILL.md is loaded by an agent at runtime, and the always-loaded
frontmatter is the routing layer. If the frontmatter is malformed, over-privileged, or
the body is missing its gate sections, the skill misfires silently. Prose review will not
catch that reliably, so the convention is locked as a deterministic check here and in CI
(Shift-Left: fail on the cheap local run, not in production).

Checks (per skills/<slug>/SKILL.md):
  - parseable frontmatter delimited by `---` ... `---`
  - closed key-set: only {name, description, allowed-tools, license, metadata}
  - name == folder name; <=64 chars; [a-z0-9-] with single internal hyphens only
  - description present; <=1024 chars; opens with "Use when"; 3rd-person (no 1st-person leak);
    does NOT read like a workflow (no step arrows, numbered list, mirror of the Procedure's verb
    sequence, or prose sequential narration via first/then/finally connectors) — a description
    that summarizes the steps becomes a shortcut the agent takes instead of loading the body
  - allowed-tools present; space-separated; within the role baseline (least-privilege)
  - license == Apache-2.0; metadata has role and version
  - body sections present: When to Use / Procedure (numbered) / Anti-shortcut table (>=3 rows)
    / Pitfalls / Verification (>=1 checkbox)
  - body voice: the When-to-Use section is written in the senior 1st-person voice (the mirror
    of the 3rd-person description), so the routing layer and the elaboration stay distinct

No third-party dependency: a tiny purpose-built parser reads the simple single-line-value
frontmatter this package authors. Exit code is non-zero if any file fails.
"""
from __future__ import annotations

import os
import re
import sys

# ---- least-privilege model ---------------------------------------------------
# Baseline = the maximum tool set a role may declare (the §4 role→tools map). A skill declares
# its own tighter subset; the linter enforces the ceiling so a read-only reviewer cannot
# silently acquire Bash/Write. Composite roles ("planner+executor") union their baselines.
# These baselines are deliberately tight — a widening for a specific skill goes in
# SLUG_TOOL_EXCEPTIONS with a written reason, never by loosening a whole role.
ROLE_BASELINE = {
    "planner": {"Read", "Grep", "Glob", "Write"},   # Write = the spec/plan artifact only
    "executor": {"Read", "Write", "Edit", "Bash"},   # writes code + runs tests
    "reviewer": {"Read", "Grep", "Glob"},            # read-only
    "operator": {"Read", "Bash"},                    # gate runner: run checks, narrow matcher
    "authoring": {"Read", "Write", "Edit", "Bash", "Grep", "Glob"},  # the meta-skill toolchain
}

# Documented, auditable exceptions where a slug needs a tool beyond its role baseline, each
# with a clear reason. Keep this list short and justified — every entry is a deliberate,
# reviewed widening of least-privilege.
SLUG_TOOL_EXCEPTIONS = {
    # agent-security is a read-only reviewer of the agent's own trust boundary, but it must
    # EXECUTE the candidate component inside a no-network / no-secret sandbox (and run SCA/SBOM
    # tooling) before promoting it — that vetting is impossible without Bash.
    "agent-security": {"Bash"},
    # deterministic-gates is an operator (Read Bash), but its whole job is to AUTHOR the lock:
    # it writes the hook scripts and the CI/pre-commit config that enforce the pipeline, so it
    # needs Write + Edit on those gate files.
    "deterministic-gates": {"Write", "Edit"},
    # writing-rules is an operator (Read Bash) whose job is to AUTHOR the rules artifact: it
    # writes CONVENTIONS.md / the agent-rules file and amends the linter config that the rule
    # is locked into, so it needs Write + Edit (same author-the-artifact shape as
    # deterministic-gates). The hook/CI lock-construction itself stays in deterministic-gates.
    "writing-rules": {"Write", "Edit"},
    # workflow-evals is a reviewer (Read Grep Glob): it never edits the product code under
    # measurement, but it AUTHORS the golden-task / regression eval sets (Write) and EXECUTES
    # the harness to score traces (Bash). The widening is to eval artifacts + a runner, not to
    # the system under test.
    "workflow-evals": {"Write", "Bash"},
    # self-learning-memory is an operator (Read Bash) that records a correction as a lesson in
    # the right memory file: it creates a lessons/knowledge file (Write) and appends to an
    # existing one (Edit). Every such write is gated by approval in the skill body.
    "self-learning-memory": {"Write", "Edit"},
    # incident-response is an operator (Read Bash): it RUNS the response — reads dashboards/logs
    # and EXECUTES the mitigation (roll back / flag off / reroute) via Bash. The one widening is
    # Write, scoped to authoring the blameless postmortem record from the template (the durable
    # incident artifact). It deliberately gets NO Edit: like an ADR, the postmortem is an
    # immutable record — the lesson it yields is persisted by self-learning-memory and follow-up
    # status lives in the backlog, not by mutating the record after the fact.
    "incident-response": {"Write"},
    # e2e-as-final-gate is the independent verification reviewer (Read Grep Glob), but a gate has
    # to EXECUTE the end-to-end suite to read its result — that is running a command, not
    # read-only inspection. The one widening (Bash) is scoped to running the test command, never
    # editing the code under test (the same reviewer-that-must-run shape as agent-security).
    "e2e-as-final-gate": {"Bash"},
}

KNOWN_TOOLS = {"Read", "Write", "Edit", "Bash", "Grep", "Glob", "WebSearch", "WebFetch", "NotebookEdit"}
ALLOWED_FRONTMATTER_KEYS = {"name", "description", "allowed-tools", "license", "metadata"}
ALLOWED_METADATA_KEYS = {"role", "version"}

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# Case-insensitive: a sentence-initial "We"/"Our"/"My" is just as much a first-person leak in a
# 3rd-person description as a mid-sentence "we"/"our", and the body-voice check must accept the
# same capitalized forms when it confirms the 1st-person voice is present.
FIRST_PERSON_RE = re.compile(r"\b(I|I'm|I've|my|we|we're|our)\b", re.I)
# A description that enumerates steps reads like a workflow. Unambiguous structural signals:
WORKFLOW_ARROW_RE = re.compile(r"[→➜➞]|->|=>")
WORKFLOW_LIST_RE = re.compile(r"(?:(?:^|\s)\d+[.)]\s)")  # "1. " / "2) " list markers
# Prose step-walk: a description can narrate an ordered sequence with connective words and no
# arrows or numbers at all ("first … then …", "then …, then …", "… then … finally …"). The
# earlier verb-mirror check only fires when the description echoes the Procedure's exact verbs in
# order; it is blind to the same step-walk written in prose or synonyms. These connector words
# close that gap. The set is deliberately tight: a sequencing "then"/"finally"/"next"/etc. does
# not occur in a well-formed what+when trigger (verified absent across the shipped catalog),
# whereas "first" is excluded on purpose because it is overwhelmingly adjectival in real triggers
# ("first run", "test first", "the first skill to load") — it only counts inside a first…then chain.
# "next" is matched bare (no trailing comma required): a step-walk reads "…patch it, next ship it"
# just as readily as "…next, ship it". It stays a *weak* marker (needs a second connector to fire)
# precisely because bare "next" also has an innocent temporal sense ("read it back next session"),
# so on its own it must not flag — only a "next" paired with another sequencing word is a recipe.
WORKFLOW_SEQ_MARKERS = [
    r"\bthen\b", r"\bfinally\b", r"\blastly\b", r"\bsubsequently\b",
    r"\bafter that\b", r"\bafterwards?\b", r"\bnext\b", r"\bsecondly\b", r"\bthirdly\b",
]
WORKFLOW_FIRST_THEN_RE = re.compile(r"\bfirst\b[^.;]{0,80}?\bthen\b", re.I)
# "only then" is a conclusive step-gate on its own — it names an ordered dependency ("do X, and
# only then do Y") that a what+when trigger never needs, and unlike bare "then" it has no innocent
# reading. It is the residual single-connector escape the ≥2 weak-marker threshold otherwise lets
# through ("…reproduce the failure and only then patch it"), so it flags at count one, like a
# first…then chain. Verified absent across the shipped catalog (zero false positives).
WORKFLOW_ONLY_THEN_RE = re.compile(r"\bonly\s+then\b", re.I)


def parse_frontmatter(text: str):
    """Return (top_dict, metadata_dict, body_str) or raise ValueError.

    Handles the package's single-line-value frontmatter plus a 2-space-indented
    `metadata:` block. Values may be wrapped in matching single/double quotes.
    """
    if not text.startswith("---"):
        raise ValueError("file does not start with frontmatter delimiter '---'")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.DOTALL)
    if not m:
        raise ValueError("frontmatter block not closed with a second '---'")
    fm_raw, body = m.group(1), m.group(2)

    top: dict[str, str] = {}
    meta: dict[str, str] = {}
    in_meta = False
    for ln in fm_raw.splitlines():
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        if re.match(r"^[A-Za-z0-9_-]+:\s*$", ln) and ln.strip().rstrip(":") == "metadata":
            in_meta = True
            top["metadata"] = ""
            continue
        top_m = re.match(r"^([A-Za-z0-9_-]+):\s?(.*)$", ln)
        meta_m = re.match(r"^  ([A-Za-z0-9_-]+):\s?(.*)$", ln)
        if in_meta and meta_m:
            meta[meta_m.group(1)] = _unquote(meta_m.group(2))
            continue
        if top_m:
            in_meta = False
            key = top_m.group(1)
            top[key] = _unquote(top_m.group(2))
            continue
        raise ValueError(f"unparseable frontmatter line: {ln!r}")
    return top, meta, body


def _unquote(v: str) -> str:
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def role_ceiling(role: str, slug: str) -> set[str]:
    ceiling: set[str] = set()
    for part in role.split("+"):
        ceiling |= ROLE_BASELINE.get(part.strip(), set())
    ceiling |= SLUG_TOOL_EXCEPTIONS.get(slug, set())
    return ceiling


def _stem(w: str) -> str:
    """Crude stemmer so an inflected verb in the description still matches the Procedure's
    base verb. It must unify write/writes/writing and enumerate/enumerates, so it strips one
    inflection suffix AND a trailing bare 'e' — otherwise 'writes'->'writ' but 'write'->'write'
    and the mirror silently misses. Good enough for a review-flag heuristic, not linguistics."""
    w = w.lower()
    if len(w) > 4 and w.endswith("ies"):       # applies->apply, specifies->specify
        w = w[:-3] + "y"
    else:
        for suf in ("ing", "ed", "es", "s"):
            if w.endswith(suf) and len(w) - len(suf) >= 3:
                w = w[: -len(suf)]
                break
    if len(w) > 3 and w.endswith("e"):          # write->writ (so writes/writing also ->writ)
        w = w[:-1]
    return w


def _procedure_verbs(body: str) -> list[str]:
    """Ordered, de-duplicated list of the leading (stemmed) verb of each numbered Procedure
    step — the sequence a summarizing description would echo."""
    if "## Procedure" not in body:
        return []
    proc = body.split("## Procedure", 1)[1].split("\n## ", 1)[0]
    verbs: list[str] = []
    seen: set[str] = set()
    for ln in proc.splitlines():
        m = re.match(r"^\s*\d+\.\s+\**([A-Za-z][A-Za-z'-]*)", ln)
        if not m:
            continue
        v = _stem(m.group(1))
        if v not in seen:
            seen.add(v)
            verbs.append(v)
    return verbs


def _ordered_overlap(seq: list[str], tokens: list[str]) -> int:
    """How many of `seq` (already distinct, in Procedure order) appear among `tokens` as an
    in-order subsequence — i.e. how many Procedure verbs the description echoes, in order."""
    count = 0
    pos = 0
    for v in seq:
        while pos < len(tokens):
            if tokens[pos] == v:
                count += 1
                pos += 1
                break
            pos += 1
    return count


def looks_like_workflow(desc: str, body: str) -> str | None:
    """Return a reason string if the description reads like a step list, else None."""
    if WORKFLOW_ARROW_RE.search(desc):
        return "contains step arrows (→ / -> / =>) — describe what+when, not the steps"
    if len(WORKFLOW_LIST_RE.findall(desc)) >= 2:
        return "contains a numbered step list — describe what+when, not the steps"
    # Prose sequential narration: a step-walk written as connected prose still summarizes the
    # Procedure. A first…then chain is conclusive on its own; otherwise two or more sequencing
    # connectors (counting repeated "then") signal an ordered recipe rather than a what+when trigger.
    if WORKFLOW_FIRST_THEN_RE.search(desc):
        return ("narrates an ordered sequence (a first…then chain) — describe what+when, "
                "not the order of steps")
    if WORKFLOW_ONLY_THEN_RE.search(desc):
        return ("narrates an ordered dependency (an 'only then' step gate) — describe what+when, "
                "not the order of steps")
    seq_hits = sum(len(re.findall(p, desc, re.I)) for p in WORKFLOW_SEQ_MARKERS)
    if seq_hits >= 2:
        return (f"narrates an ordered sequence ({seq_hits} step-sequencing connectors such as "
                f"'then'/'finally'/'next') — describe what+when, not the order of steps")
    verbs = _procedure_verbs(body)
    if len(verbs) >= 3:
        tokens = [_stem(t) for t in re.findall(r"[A-Za-z][A-Za-z'-]*", desc)]
        echoed = _ordered_overlap(verbs, tokens)
        if echoed >= 3:
            return (f"mirrors the Procedure's verb sequence ({echoed} of its step verbs, in "
                    f"order) — a description must not summarize the Procedure")
    return None


def _table_rows_after(body: str, heading_substr: str) -> int:
    """Count markdown table data rows under the first heading containing heading_substr."""
    lines = body.splitlines()
    n = len(lines)
    i = 0
    while i < n:
        if lines[i].startswith("## ") and heading_substr.lower() in lines[i].lower():
            break
        i += 1
    if i >= n:
        return -1  # heading not found
    rows = 0
    seen_separator = False
    i += 1
    while i < n and not lines[i].startswith("## "):
        s = lines[i].strip()
        if s.startswith("|"):
            if re.match(r"^\|[\s:|-]+\|?$", s):
                seen_separator = True
            elif seen_separator:
                rows += 1
        i += 1
    return rows


def check_file(path: str) -> list[str]:
    errs: list[str] = []
    slug = os.path.basename(os.path.dirname(path))
    with open(path, encoding="utf-8") as fh:
        text = fh.read()

    try:
        top, meta, body = parse_frontmatter(text)
    except ValueError as e:
        return [f"frontmatter: {e}"]

    # closed key-set
    extra = set(top) - ALLOWED_FRONTMATTER_KEYS
    if extra:
        errs.append(f"unexpected frontmatter key(s): {sorted(extra)} (closed key-set {sorted(ALLOWED_FRONTMATTER_KEYS)})")

    # name
    name = top.get("name", "")
    if not name:
        errs.append("name: missing")
    else:
        if name != slug:
            errs.append(f"name '{name}' != folder '{slug}'")
        if len(name) > 64:
            errs.append(f"name longer than 64 chars ({len(name)})")
        if not NAME_RE.match(name):
            errs.append(f"name '{name}' must be [a-z0-9-] with single internal hyphens (no leading/trailing/double hyphen)")

    # description
    desc = top.get("description", "")
    if not desc:
        errs.append("description: missing")
    else:
        if len(desc) > 1024:
            errs.append(f"description longer than 1024 chars ({len(desc)})")
        if not desc.startswith("Use when"):
            errs.append("description must open with 'Use when' (the always-loaded activation trigger)")
        fp = FIRST_PERSON_RE.search(desc)
        if fp:
            errs.append(f"description must be 3rd person; found first-person token {fp.group(0)!r}")
        wf = looks_like_workflow(desc, body)
        if wf:
            errs.append(f"description reads like a workflow: {wf}")

    # allowed-tools + role
    role = meta.get("role", "")
    tools_raw = top.get("allowed-tools", "")
    if not tools_raw.strip():
        errs.append("allowed-tools: missing (declare least-privilege runtime tools)")
    else:
        tools = tools_raw.split()
        unknown = [t for t in tools if t not in KNOWN_TOOLS]
        if unknown:
            errs.append(f"allowed-tools has unknown tool(s): {unknown}")
        if not role:
            errs.append("metadata.role missing — cannot check least-privilege ceiling")
        else:
            ceiling = role_ceiling(role, slug)
            over = [t for t in tools if t in KNOWN_TOOLS and t not in ceiling]
            if over:
                exc = SLUG_TOOL_EXCEPTIONS.get(slug)
                hint = "" if exc else (" (no documented exception for this slug — tighten the "
                                       "tools, or add a justified entry to SLUG_TOOL_EXCEPTIONS)")
                errs.append(f"allowed-tools {over} exceed role '{role}' least-privilege ceiling "
                            f"{sorted(ceiling)}{hint}")

    # license + metadata
    if top.get("license") != "Apache-2.0":
        errs.append(f"license must be 'Apache-2.0' (found {top.get('license')!r})")
    meta_extra = set(meta) - ALLOWED_METADATA_KEYS
    if meta_extra:
        errs.append(f"unexpected metadata key(s): {sorted(meta_extra)}")
    if "role" not in meta:
        errs.append("metadata.role: missing")
    if "version" not in meta:
        errs.append("metadata.version: missing")

    # body sections
    if "## When to Use" not in body:
        errs.append("body missing '## When to Use'")
    else:
        wtu = body.split("## When to Use", 1)[1].split("\n## ", 1)[0]
        if not FIRST_PERSON_RE.search(wtu):
            errs.append("'When to Use' must be in the senior 1st-person voice (no first-person "
                        "token found) — the description is 3rd person, the body is 1st person")
    if "## Procedure" not in body:
        errs.append("body missing '## Procedure'")
    else:
        proc = body.split("## Procedure", 1)[1].split("\n## ", 1)[0]
        if not re.search(r"^\s*1\.\s", proc, re.MULTILINE):
            errs.append("Procedure must be numbered (no '1.' step found)")
    rows = _table_rows_after(body, "Anti-shortcut")
    if rows == -1:
        errs.append("body missing the Anti-shortcut table heading ('## Anti-shortcut table')")
    elif rows < 3:
        errs.append(f"Anti-shortcut table needs >=3 rows (found {rows})")
    if "## Pitfalls" not in body:
        errs.append("body missing '## Pitfalls'")
    if "## Verification" not in body:
        errs.append("body missing '## Verification'")
    else:
        verif = body.split("## Verification", 1)[1]
        if "- [ ]" not in verif:
            errs.append("Verification must be an objective checklist (no '- [ ]' item found)")

    return errs


def discover(paths: list[str]) -> list[str]:
    out: list[str] = []
    for p in paths:
        if os.path.isfile(p) and p.endswith("SKILL.md"):
            out.append(p)
        elif os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                if "SKILL.md" in files:
                    out.append(os.path.join(root, "SKILL.md"))
    return sorted(set(out))


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("-")]
    targets = args or ["skills"]
    files = discover(targets)
    if not files:
        print("lint_frontmatter: no SKILL.md found under", targets)
        return 0
    failed = 0
    for f in files:
        errs = check_file(f)
        if errs:
            failed += 1
            print(f"FAIL {f}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"PASS {f}")
    print(f"\nlint_frontmatter: {len(files) - failed}/{len(files)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
