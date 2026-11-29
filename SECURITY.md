# Security baseline

Apply to the real stack and data classification; not a certification.

- Authentication: established mechanisms, secure sessions, expiry and reset.
- Authorization: deny by default, server-side roles/ownership and cross-tenant tests.
- Secrets: scoped credentials, secret manager/environment, redaction and rotation after exposure.
- Input/output: schema, size and type checks; parameterized queries and safe uploads/exports.
- Payments: server-side plan mapping, verified signatures, idempotency, replay protection and explicit live authorization.
- Customer data: minimization, approved processing/storage, retention and deletion.
- Integrations: timeouts, bounded retries, untrusted payload validation.
- AI: untrusted retrieved content, constrained tools, human review of consequential actions.
- Dependencies: review licenses, provenance, vulnerabilities, maintenance and costs.
- Operations: isolated environments, backups, rollback, monitoring; no destructive live tests.

Record severity, component, reproducible non-sensitive evidence, remediation and retest. Stop affected operations and notify owner of suspected exposed credentials or unauthorized access.

## Project rules

Use synthetic transactions and redact financial fields. Verify the production gateway authentication, route prefix and schema together before release.
