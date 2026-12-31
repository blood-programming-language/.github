# Contributing to the Blood Programming Language community

We welcome focused issues, examples, tests and documentation for these independent projects.

## Before opening a pull request

- Check the upstream package and issue tracker to avoid duplicating existing features. Follow upstream contribution rules.
- Pin Blood 0.0.28; run `blood check`, `blood test`, `blood lint` and the repository-specific build/test commands.
- Add boundary and failure tests. Do not add unsafe blocks, unreviewed capabilities, installation scripts or secrets.
- Update README, llms indexes and agent instructions when behavior changes. Report measurements with raw evidence and scope.

## Review and branch policy

Use short-lived branches and pull requests to main. Require successful CI, block force pushes and deletion, and use signed commits where supported; organization enforcement must be verified separately. Until there is a second maintainer, the owner reviews their own changes; require one independent approval when another trusted maintainer joins. No automated merging or publishing without review.

## Issue triage

Use bug, enhancement, documentation, compiler-compatibility, and good first issue labels where appropriate. Include compiler version, platform and a minimal reproduction. Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Aim to acknowledge issues in one business day; this is not a support SLA.
