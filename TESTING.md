# Testing and acceptance

Run `python3 scripts/check_standard.py` and `git diff --check` for this documentation rollout.

No automated suite identified in the reviewed tree. Before application changes, establish isolated tests for malformed rows, normalization and the published route prefix.

1. Confirm approved scope and measurable criteria.
2. Establish baseline and distinguish existing failures.
3. Run applicable positive/negative tests and regressions.
4. Inspect actual output, exit codes, diff and relevant UI.
5. Map criteria to evidence; missing or failed required checks are NOT VERIFIED/BLOCKED.
6. Separate static, mocked, sandbox and live verification. Live work requires authorization.
7. Record evidence and blockers in PROGRESS.md.

Negative examples: cross-tenant access denied; invalid credentials rejected; duplicate/invalid payment events cannot grant access; malformed uploads and timeouts fail safely. These are illustrative, not executed tests.
