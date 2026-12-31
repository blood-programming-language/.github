# Security Policy

Do not disclose vulnerabilities in public issues, particularly suspected sandbox capability escapes, C ABI memory safety defects, or cryptographic handler flaws.

Use the affected repository's private vulnerability reporting feature (Security → Report a vulnerability). If unavailable, contact [@CodesbyFebin](https://github.com/CodesbyFebin) via a private channel; do not post exploit details publicly. Include the affected commit, `blood --version`, OS/architecture, a minimal reproduction, impact, and a safe test. Remove credentials and personal data.

**Response targets:** acknowledge within 48 hours; aim to coordinate disclosure and fix critical issues within seven days, subject to verification and upstream dependencies. These are targets, not a guaranteed service contract.

Blood is early pre-alpha. See [upstream security policy](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md). Compiler ownership checking has known gaps; capability declarations are not an OS security boundary. Native FFI is trusted and may retain process privileges. Do not execute untrusted native code in-process or use unaudited cryptography/TLS with production secrets. Use external process isolation, audited TLS, strict resource quotas, and independent security review.
