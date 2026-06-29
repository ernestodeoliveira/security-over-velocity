# SBOM & SCA — supply-chain reference for `agent-security`

> Version-specific facts live here so a standard refresh is a reference edit. Retrieved
> 2026-06-23. This backs the "audit before you promote" step: a vulnerable dependency is a
> reversible future risk; a malicious one executes the instant of install/run.

## Contents
- [SCA: what it is, what it catches](#sca-what-it-is-what-it-catches)
- [SBOM formats](#sbom-formats)
- [Provenance & signing](#provenance--signing)
- [The vetting practices](#the-vetting-practices)
- [Sources](#sources)

## SCA: what it is, what it catches

**Software Composition Analysis (SCA)** inventories every third-party/open-source
dependency — including transitive ones — and maps them to known issues. It catches: known
vulnerabilities (CVEs, typically matched via CPE identifiers against the National
Vulnerability Database), outdated/end-of-life components, license conflicts, and
typosquatting/malware risk. SCA is the software subset of OWASP Component Analysis. It
directly mitigates the supply-chain category (A03:2025 in the web Top 10; LLM03/ASI04 for
LLM/agentic apps).

## SBOM formats

A **Software Bill of Materials (SBOM)** is a machine-readable inventory of components,
produced per build and shipped with the artifact so consumers can audit it.

| format | status (2026-06-23) | notes |
|---|---|---|
| **SPDX** | 2.2.1 is published as **ISO/IEC 5962:2021**; latest released spec is **3.0.1** (Dec 2024 patch of 3.0.0); SPDX 3.0 is progressing through ISO as **ISO/IEC DIS 5962** (Draft International Standard, not yet final); 3.1 reached RC1 (announced Jan 2026). | Linux Foundation. JSON/YAML/RDF/tag-value/spreadsheet. SPDX 3.0 added Security/Build/Dataset/AI profiles. |
| **CycloneDX** | **v1.7** (2025-10-21), standardized as **ECMA-424**. | OWASP + Ecma TC54. JSON/XML/Protobuf. Built-in vulnerability/VEX and SaaSBOM/HBOM support. |

## Provenance & signing

- **SLSA** (Supply-chain Levels for Software Artifacts), slsa.dev — latest **v1.2** (2025-11-24, backward-compatible with v1.1; added a Source Track alongside the Build Track). Build Track levels:
  - **L0** — no provenance.
  - **L1** — provenance exists and is distributed.
  - **L2** — hosted build platform; provenance signed and tied to the build infrastructure.
  - **L3** — hardened, isolated builds with non-falsifiable provenance and protected signing material.
- **Sigstore** (OpenSSF) — keyless signing/verification of artifacts and attestations. **Cosign** (signing client), **Fulcio** (CA issuing short-lived certificates bound to an OIDC identity), **Rekor** (append-only transparency log of signing events).
- **Provenance / in-toto attestation** — a signed statement of how an artifact was built (builder, recipe, inputs), verified by the consumer.

## The vetting practices

1. **Pin to immutable versions** and commit a fully resolved lockfile capturing the whole dependency tree with integrity hashes — reproducible builds, smaller blast radius.
2. **Install from the lockfile in CI** (e.g., `npm ci` over `npm install`) so only locked, hash-verified dependencies install; review lockfile changes like any other source change.
3. **Run SCA in CI** and fail the build on disallowed severities; generate an SBOM per build.
4. **Verify signatures and provenance before adoption** (Cosign → Fulcio identity → Rekor inclusion); target a SLSA Build Track level appropriate to the risk.
5. **Sandbox before promotion** — run the candidate first with no network and no secrets; a post-install script or poisoned tool consummates on first run.
6. **Re-scan on a schedule** — a CVE can be disclosed after a component was adopted, so treat vulnerability re-analysis as an ongoing operation, not a one-time gate.

> The concrete tools named here (npm, Cosign, a given SCA scanner) are **adaptable
> examples** — the rule is "pin, verify, sandbox, re-scan", whatever the ecosystem.

## Sources

- OWASP Component Analysis (SCA definition and detections) — https://owasp.org/www-community/Component_Analysis — retrieved 2026-06-23 — high
- SPDX overview & homepage (ISO/IEC 5962:2021; 3.0.1; 3.1 RC1 Jan 2026) — https://spdx.dev/ — retrieved 2026-06-23 — high
- ISO/IEC 5962:2021 (SPDX 2.2.1) — https://www.iso.org/standard/81870.html — retrieved 2026-06-23 — high
- CycloneDX specification overview (v1.7; ECMA-424) — https://cyclonedx.org/specification/overview/ — retrieved 2026-06-23 — high
- SLSA spec & v1.2 announcement (Build Track L0–L3; Source Track) — https://slsa.dev/spec/ , https://slsa.dev/blog/2025/11/announce-slsa-v1.2 — retrieved 2026-06-23 — high
- Sigstore documentation (Cosign/Fulcio/Rekor) — https://docs.sigstore.dev/ — retrieved 2026-06-23 — high

**Uncertain / verify before quoting:** the final ISO number/year for SPDX 3.0 (still DIS) and
whether SPDX 3.1 has been finalized beyond RC1; exact SLSA Source Track level definitions.
