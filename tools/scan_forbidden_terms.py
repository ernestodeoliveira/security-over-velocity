#!/usr/bin/env python3
"""scan_forbidden_terms.py — domain-boundary gate for the package.

Why this exists: this package is strictly common-software-engineering. An out-of-domain
financial/crypto/ledger vocabulary must never leak into a generated file — it would betray
the source material and confuse the domain of the skills. A prose reminder is advisory; a
word-boundaried deny-list scanned in CI is deterministic.

Two layers:
  1. DENY (fails the build): the out-of-domain crypto family. Matched with word boundaries so
     legitimate engineering senses are NOT flagged — UI **design tokens**, context-window
     **tokens**, **cryptography/cryptographic**, a source-of-truth **ledger** (event sourcing),
     a **coin-flip** jitter, and distributed-systems vocabulary all pass. The list is kept to
     the *unambiguous* crypto terms (blockchain, ethereum, web3, nft, defi, on/off-chain,
     smart contract, solidity, mainnet, …); generic words whose dominant sense is ordinary
     engineering (bare "coin", "ledger", "wallet") are deliberately NOT denied — they produced
     false positives and the unambiguous terms already cover the family.
  2. ASSURANCE (advisory warning, non-fatal by default; --strict makes it fatal): assurance
     synonyms that this package prefers to write as "evidence"/"proof". Reported so an author
     can self-correct; it does not block, to avoid false-positives on legitimate technical
     uses in later phases (e.g., "the contract's guarantees").

Scan set: skills/, evals/, reference/, repo docs, and the CI workflow — markdown, JSON, YAML,
and now also bundled **.py / .sh** scripts (a helper script is just as capable of leaking an
out-of-domain term). tools/ is excluded on purpose — this file literally contains the
deny-list and would self-match.

Code fences: the DENY layer is a hard boundary and stays active **everywhere**, including
inside fenced code blocks and in .py/.sh files — an out-of-domain term has no legitimate place
even as an identifier, and a boundary with a code-shaped hole is not a boundary. The ASSURANCE
*advisory* is suppressed inside fenced code blocks (markdown) and across whole .py/.sh files,
because code identifiers and comments legitimately contain words like "guarantee" and the
advisory targets authoring *prose* voice, not code.
"""
from __future__ import annotations

import os
import re
import sys

# Out-of-domain crypto family. Each entry is a (label, compiled-regex). Boundaries are chosen
# so legitimate engineering senses never match:
#   - r"\bcryptocurrenc(y|ies)\b" matches the currency, never "cryptography".
#   - bare "token"/"coin"/"ledger"/"wallet" are intentionally absent: their dominant senses are
#     ordinary engineering (design/auth tokens, a source-of-truth ledger, a coin-flip), so word
#     boundaries alone can't disambiguate them. The family stays covered by the unambiguous
#     terms below, which have no common non-crypto reading.
DENY = [
    ("blockchain", re.compile(r"\bblock[-\s]?chain\b", re.I)),
    ("cryptocurrency", re.compile(r"\bcryptocurrenc(?:y|ies)\b", re.I)),
    ("bitcoin", re.compile(r"\bbitcoins?\b", re.I)),
    ("ethereum", re.compile(r"\bethereum\b", re.I)),
    ("solana", re.compile(r"\bsolana\b", re.I)),
    ("solidity", re.compile(r"\bsolidity\b", re.I)),
    ("mainnet/testnet", re.compile(r"\b(?:main|test)net\b", re.I)),
    ("web3", re.compile(r"\bweb3\b", re.I)),
    ("dapp", re.compile(r"\bdapps?\b", re.I)),
    ("nft", re.compile(r"\bnfts?\b", re.I)),
    ("defi", re.compile(r"\bdefi\b", re.I)),
    ("tokenomics", re.compile(r"\btokenomics\b", re.I)),
    ("stablecoin", re.compile(r"\bstablecoins?\b", re.I)),
    ("altcoin", re.compile(r"\baltcoins?\b", re.I)),
    ("on/off-chain", re.compile(r"\b(?:on|off)[-\s]?chain\b", re.I)),
    ("smart-contract", re.compile(r"\bsmart\s+contracts?\b", re.I)),
    ("proof-of-work/stake", re.compile(r"\bproof[-\s]of[-\s](?:work|stake)\b", re.I)),
    # Brand/jargon terms with no common non-crypto reading, so word boundaries alone are a clean
    # disambiguator. Each is a token that does not occur in ordinary software-engineering prose
    # except to mean the crypto thing (the same "no common non-crypto sense" test that kept bare
    # "coin"/"ledger"/"wallet" OUT keeps these IN). Multi-word terms are matched as bigrams.
    ("gwei", re.compile(r"\bgwei\b", re.I)),
    ("metamask", re.compile(r"\bmetamask\b", re.I)),
    ("erc-20", re.compile(r"\berc[-\s]?20\b", re.I)),
    ("uniswap", re.compile(r"\buniswap\b", re.I)),
    ("coinbase", re.compile(r"\bcoinbase\b", re.I)),
    ("binance", re.compile(r"\bbinance\b", re.I)),
    ("hodl", re.compile(r"\bhodl\b", re.I)),
    ("airdrop", re.compile(r"\bair[-\s]?drops?\b", re.I)),
    ("seed-phrase", re.compile(r"\bseed[-\s]phrases?\b", re.I)),
    ("liquidity-pool", re.compile(r"\bliquidity[-\s]pools?\b", re.I)),
    ("yield-farming", re.compile(r"\byield[-\s]farming\b", re.I)),
    # "minting" and "staking" were intentionally dropped: their bare gerunds have common
    # non-crypto senses ("minting coins at the US Mint", "staking out a target"), so word
    # boundaries alone can't disambiguate them. The crypto family stays covered by the
    # unambiguous terms above (blockchain, cryptocurrency, nft, defi, on/off-chain, etc.).
]

# Advisory: prefer "evidence"/"proof". Narrow on purpose.
ASSURANCE = [
    ("guarantee->evidence/proof", re.compile(r"\bguarantee[ds]?\b", re.I)),
    ("warranty->evidence/proof", re.compile(r"\bwarrant(?:y|ies)\b", re.I)),
    ("infallible->evidence/proof", re.compile(r"\binfallible\b", re.I)),
]

DEFAULT_TARGETS = ["skills", "evals", "reference", "README.md", "CONTRIBUTING.md",
                   "NOTICE", "LICENSE", ".github"]
SCAN_EXT = {".md", ".json", ".yml", ".yaml", ".txt", ".py", ".sh", ""}
CODE_EXT = {".py", ".sh"}  # whole-file code: DENY active, ASSURANCE advisory suppressed
EXCLUDE_DIRS = {".git", "tools", "node_modules"}
# The hard deny-list applies to every file. The assurance advisory does NOT apply to standard
# legal boilerplate (the Apache LICENSE text says "Disclaimer of Warranty" by definition and
# is not author-editable), so the advisory stays a useful signal of authoring drift.
ASSURANCE_EXEMPT_BASENAMES = {"LICENSE", "LICENSE.txt", "NOTICE"}

# A markdown fenced-code-block boundary: a line that starts with ``` or ~~~ (optionally
# indented, with an optional info string). Toggles in/out of a code block.
FENCE_RE = re.compile(r"^\s*(?:`{3,}|~{3,})")


def iter_files(targets: list[str]):
    for t in targets:
        if os.path.isfile(t):
            yield t
        elif os.path.isdir(t):
            for root, dirs, files in os.walk(t):
                dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
                for f in files:
                    ext = os.path.splitext(f)[1].lower()
                    if ext in SCAN_EXT:
                        yield os.path.join(root, f)


def scan(targets: list[str], strict: bool):
    deny_hits = []
    warn_hits = []
    for path in iter_files(targets):
        try:
            with open(path, encoding="utf-8") as fh:
                lines = fh.readlines()
        except (UnicodeDecodeError, OSError):
            continue
        ext = os.path.splitext(path)[1].lower()
        whole_file_is_code = ext in CODE_EXT
        assurance_exempt = os.path.basename(path) in ASSURANCE_EXEMPT_BASENAMES
        in_fence = False
        for i, line in enumerate(lines, 1):
            # Track markdown code fences (only meaningful for non-code text files).
            if not whole_file_is_code and FENCE_RE.match(line):
                in_fence = not in_fence
                # the fence delimiter line itself carries no prose to scan for advisory,
                # but DENY still applies to it (an info string could name an out-of-domain lib)
            for label, rx in DENY:
                if rx.search(line):
                    deny_hits.append((path, i, label, line.strip()[:120]))
            # ASSURANCE advisory: prose-voice signal only — suppress inside code.
            if assurance_exempt or whole_file_is_code or in_fence:
                continue
            for label, rx in ASSURANCE:
                if rx.search(line):
                    warn_hits.append((path, i, label, line.strip()[:120]))
    return deny_hits, warn_hits


def main(argv: list[str]) -> int:
    strict = "--strict" in argv
    targets = [a for a in argv[1:] if not a.startswith("-")] or DEFAULT_TARGETS
    targets = [t for t in targets if os.path.exists(t)]
    deny_hits, warn_hits = scan(targets, strict)

    if deny_hits:
        print("DENY-LIST MATCHES (out-of-domain family — must be 0):")
        for path, i, label, ctx in deny_hits:
            print(f"  {path}:{i}: [{label}] {ctx}")
    else:
        print("DENY-LIST: 0 matches (clean).")

    if warn_hits:
        print("\nASSURANCE ADVISORY (prefer 'evidence'/'proof'):")
        for path, i, label, ctx in warn_hits:
            print(f"  {path}:{i}: [{label}] {ctx}")
    else:
        print("ASSURANCE ADVISORY: 0 matches.")

    fail = bool(deny_hits) or (strict and bool(warn_hits))
    print(f"\nscan_forbidden_terms: {'FAIL' if fail else 'PASS'} "
          f"({len(deny_hits)} deny, {len(warn_hits)} advisory; strict={strict})")
    return 1 if fail else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
