---
name: blood-ecosystem
description: Work on independent Blood ecosystem repositories, documentation, indexing, and verification. Use when planning or publishing changes to blood-programming-language.
metadata:
  triggers: "Blood packages, ecosystem governance, repository metadata, agent discovery, verification"
---
# Blood ecosystem engineering

Read the local README, AGENTS.md and the upstream Blood skill. Always use the pinned compiler; the upstream language is pre-alpha.

Before adding a library inspect `blood pkg search`, `blood map --sig`, and `blood pkg add NAME --dry-run`. Use `package.blood` and narrow capability grants explicitly. Never invent syntax. For public functions document parameter ownership, `needs` and `fails`; for native exports, validate ABI sizes and trap reporting.

Run `blood check`, `blood lint`, `blood map` and `blood test` after native code changes. Capture toolchain version, platform, exact commands and test output. For documentation-only projects, run metadata checks, not invented native tests. Use deterministic handlers for tests without claiming OS-level isolation, and report unverified claims as roadmap goals.
