# Contributing

Read the root README, SKILL.md and AGENTS.md, the [upstream Blood skill](https://github.com/anomalyco/blood/tree/dev/skills/blood), and the code of conduct. Discuss proposals before large changes.

1. Fork the repository and create a topic branch.
2. Use the manifest's pinned Blood toolchain. Inspect `blood pkg search` and `blood map --sig` before implementing helpers.
3. For native Blood changes run `blood check`, `blood lint`, `blood map`, and `blood test`. Add deterministic property tests for changed behavior. For non-Blood changes run the repository's own documented checks.
4. Document explicit `needs` and `fails` signatures, package capability grants, and any FFI ownership constraints.
5. Open a pull request with reproduction steps, test results, version/platform and effect changes. Never fabricate benchmark results; show exact commands, environment and raw data.
6. Report vulnerabilities privately via SECURITY.md.
