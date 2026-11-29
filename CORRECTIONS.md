# Durable corrections

Read at session start. No secrets, personal data or sensitive raw logs.

| ID | Failure to prevent | Rule | Evidence | Status |
| --- | --- | --- | --- | --- |
| C-001 | Reporting mocked results as live | Separate verification environments | Compare report to actual environment | ACTIVE |
| C-002 | Declaring completion without evidence | Map each criterion to actual evidence or mark NOT VERIFIED/BLOCKED | Review exact results | ACTIVE |

Append dated, scoped, verified corrections; add regression tests when practical. Distinguish proposals from active rules; retain superseded history. Do not silently reinterpret owner requirements.

## Documentation validation

Run the project's applicable formatter and lint checks on Markdown before committing. Record real CI results and keep skipped or unavailable checks distinct from passes.
