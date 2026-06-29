#!/usr/bin/env python3
"""check_self_containment.py — each skill must stand on its own.

Why this exists: cross-references between skills are *see-also* pointers, not runtime
dependencies. The progressive-disclosure model only works if a triggered skill's Procedure
is complete without chasing a link — otherwise the agent loads a skill that cannot finish
the job. This check enforces three things:

  1. Every [[slug]] cross-ref resolves to an existing skills/<slug>/ OR is registered as an
     intentional forward-reference in skills/README.md (a slug that ships in a later phase).
     An unregistered dangling ref fails.
  2. The Procedure is non-trivial (>=3 numbered steps), so the skill carries its own method.
  3. No body defers a CORE step to another skill ("see [[x]] for how to do <the main thing>").
     See-also links are fine; "go read another skill to perform this skill's main step" is not.
  4. No ref is labeled "forthcoming" when its target has ALREADY shipped. A forward-reference
     is a promise that a slug arrives in a later phase; once it ships, the label is stale and
     misleads the reader (and contradicts skills/README.md). Covers both the bracket ref styles
     this package writes (`[[slug]]` … forthcoming, bare `(slug, forthcoming)`) AND the prose
     form the bracket detectors were blind to: a shipped skill named in prose (by slug or by its
     spaced human name, e.g. "incident response") sitting next to a staleness marker
     ("forthcoming", "a later phase", "shipping later", "future phase", "not yet shipped").

Exit code is non-zero on any dangling ref, core-step deferral, or stale "forthcoming" label.
"""
from __future__ import annotations

import os
import re
import sys

CROSSREF_RE = re.compile(r"\[\[([a-z0-9-]+)\]\]")
# Deferral = a link asked to carry a core step. Matches "see [[x]] for (the) how/full/
# complete/steps/procedure ..." which signals the body is outsourcing its own method.
DEFERRAL_RE = re.compile(
    r"(?:see|refer to|follow)\s+\[\[[a-z0-9-]+\]\]\s+for\s+(?:the\s+)?"
    r"(?:full|complete|exact|how|steps|procedure|method|details on how)",
    re.I,
)
# A slug tagged as "forthcoming". Two authored styles:
#   - `[[slug]]` … forthcoming  (the word may sit a few punctuation/whitespace chars later,
#     even across a line break — the gap class is restricted to non-letters so it can't run
#     past an intervening word into an unrelated "forthcoming")
#   - bare `(slug, forthcoming)`
FORTHCOMING_BRACKET_RE = re.compile(r"\[\[([a-z0-9-]+)\]\][\s,;:()*'\"._`-]{0,30}?forthcoming", re.I)
FORTHCOMING_BARE_RE = re.compile(r"\(\s*([a-z0-9-]+)\s*,\s*forthcoming\s*\)", re.I)
# Prose staleness markers: phrases that promise a skill is still to come. Tight on purpose so a
# generic "phase" word doesn't trip — only the promise-it-is-unshipped phrasings count.
STALE_MARKER_RE = re.compile(
    r"(forthcoming|later phase|shipping later|ships later|"
    r"not yet shipped|future phase|coming in a later)", re.I)
# How far on either side of a staleness marker a skill mention still counts as "next to" it.
STALE_WINDOW = 120


def existing_slugs(skills_dir: str) -> set[str]:
    if not os.path.isdir(skills_dir):
        return set()
    return {d for d in os.listdir(skills_dir)
            if os.path.isfile(os.path.join(skills_dir, d, "SKILL.md"))}


def registered_forward_refs(skills_dir: str) -> set[str]:
    """Read intentional forward-references from skills/README.md.

    Recognized format: anywhere after a line containing 'Forward reference', collect every
    `slug` that appears inside backticks or [[slug]] on subsequent lines until the next
    top-level heading. Lenient on purpose so the registry is easy to maintain.
    """
    readme = os.path.join(skills_dir, "README.md")
    refs: set[str] = set()
    if not os.path.isfile(readme):
        return refs
    with open(readme, encoding="utf-8") as fh:
        lines = fh.readlines()
    capture = False
    for ln in lines:
        if re.search(r"forward[-\s]?reference", ln, re.I):
            capture = True
            continue
        if capture and re.match(r"^#{1,2}\s", ln):  # next section ends the registry
            capture = False
        if capture:
            for tok in re.findall(r"`([a-z0-9-]+)`", ln) + CROSSREF_RE.findall(ln):
                refs.add(tok)
    return refs


def check_file(path: str, known: set[str], forwards: set[str]) -> list[str]:
    errs: list[str] = []
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    body = text.split("\n---\n", 1)[-1]

    for slug in set(CROSSREF_RE.findall(text)):
        if slug in known or slug in forwards:
            continue
        errs.append(f"dangling cross-ref [[{slug}]] — not an existing skill and not a "
                    f"registered forward-reference in skills/README.md")

    # A "forthcoming" label is only valid while the target is unshipped.
    labeled_forthcoming = (set(FORTHCOMING_BRACKET_RE.findall(text))
                           | set(FORTHCOMING_BARE_RE.findall(text)))
    # Prose staleness: a shipped skill named near a staleness marker, even without [[brackets]].
    # For each marker hit, scan its neighborhood for any shipped slug — by its slug or its spaced
    # human name ("incident-response" / "incident response") — and flag the stale promise.
    lower = text.lower()
    human = {s.replace("-", " "): s for s in known}
    for m in STALE_MARKER_RE.finditer(text):
        lo = max(0, m.start() - STALE_WINDOW)
        hi = min(len(text), m.end() + STALE_WINDOW)
        window = lower[lo:hi]
        for phrase, slug in human.items():
            if (phrase in window or slug in window) and slug not in labeled_forthcoming:
                labeled_forthcoming.add(slug)  # de-dupe across markers and the bracket detectors
    for slug in sorted(labeled_forthcoming):
        if slug in known:
            errs.append(f"ref to '{slug}' is labeled stale/forthcoming but skills/{slug}/ has "
                        f"already shipped — drop the staleness label, make it a live cross-ref, "
                        f"and reconcile with skills/README.md")

    if "## Procedure" in body:
        proc = body.split("## Procedure", 1)[1].split("\n## ", 1)[0]
        steps = re.findall(r"^\s*(\d+)\.\s", proc, re.MULTILINE)
        if len(steps) < 3:
            errs.append(f"Procedure has {len(steps)} numbered step(s); needs >=3 to be self-contained")
    else:
        errs.append("no Procedure section to evaluate self-containment")

    for m in DEFERRAL_RE.finditer(text):
        errs.append(f"core-step deferral to another skill: {m.group(0)!r} "
                    f"(cross-refs must be see-also, not 'go there to do the main step')")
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
    skills_dir = "skills"
    targets = args or [skills_dir]
    known = existing_slugs(skills_dir)
    forwards = registered_forward_refs(skills_dir)
    files = discover(targets)
    if not files:
        print("check_self_containment: no SKILL.md found under", targets)
        return 0

    print(f"known skills: {sorted(known)}")
    print(f"registered forward-references: {sorted(forwards)}\n")
    failed = 0
    for f in files:
        errs = check_file(f, known, forwards)
        if errs:
            failed += 1
            print(f"FAIL {f}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"PASS {f}")
    print(f"\ncheck_self_containment: {len(files) - failed}/{len(files)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
