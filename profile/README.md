# Blood Programming Language — independent community ecosystem

Open-source developer tooling, MCP examples, Python interoperability, capability policies and verified migration experiments for Blood (Anomaly). Maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Not affiliated with upstream.

![Community emblem](../assets/logo.webp)

## Existing repositories

| Repository | Local upgrade candidate |
|---|---|
| [awesome-blood-lang](https://github.com/blood-programming-language/awesome-blood-lang) | Curated Blood programming language libraries and developer resources |
| [blood-mcp](https://github.com/blood-programming-language/blood-mcp) | MCP stdio greet example using upstream Blood MCP |
| [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox) | Blood capability-path validation examples |
| [blood-harness](https://github.com/blood-programming-language/blood-harness) | Local policy-controlled AI agent runner and audit traces |
| [blood-python](https://github.com/blood-programming-language/blood-python) | Blood C ABI interoperability with Python ctypes |
| [blood-replay](https://github.com/blood-programming-language/blood-replay) | Verify and compare recorded local agent traces |
| [blood-schema](https://github.com/blood-programming-language/blood-schema) | Blood integer range and byte-length validation primitives |
| [blood-verify-ci](https://github.com/blood-programming-language/blood-verify-ci) | Repository trust-file and local link evidence gate |
| [blood-pg](https://github.com/blood-programming-language/blood-pg) | Blood PostgreSQL SQLSTATE classification examples |
| [blood-redis](https://github.com/blood-programming-language/blood-redis) | Blood Redis ASCII key-component validation examples |
| [blood-wasm-edge](https://github.com/blood-programming-language/blood-wasm-edge) | Minimal WASI output runtime and Blood Wasm example |
| [blood-benchmarks](https://github.com/blood-programming-language/blood-benchmarks) | Reproducible cold-process benchmark with stdout parity |

## Proposed new repositories

- **blood-vscode** — Unofficial VS Code extension for Blood highlighting and LSP.
- **blood-migrate** — Workspace assessment and restricted Python-to-Blood arithmetic migration.
- **blood-playground** — Loopback-only Blood editor with local compiler and browser Wasm worker.
- **setup-blood** — Pinned Linux x86-64 Blood toolchain installation action.
- **blood-programming-language.github.io** — Static Blood language community documentation and project index.

These are candidate upgrades, not assertions that source is already published or released. The compiler is upstream pre-alpha. No performance figures, security certification or search rankings are claimed.

## Developer questions

| Question | Approach |
|---|---|
| How do I build MCP tools? | Start with blood-mcp and upstream pkg/mcp. |
| How can I call Blood from Python? | Start with the scalar C ABI example in blood-python. |
| Can I run untrusted agents safely? | Pair application capability policies with OS-level isolation. |
| Can I migrate an entire workspace automatically? | Inventory it and port supported functions in tested increments; unsupported code remains untouched. |

[Machine index](../llms.txt) · [Governance](../CONTRIBUTING.md) · [Upstream Blood](https://github.com/anomalyco/blood) · [Sponsor maintenance](https://github.com/sponsors/CodesbyFebin)
