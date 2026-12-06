# Security policy

## Scope

Rellune handles potentially sensitive AI conversation histories. Never commit
real exports, credentials, access tokens, or private attachments.

## Reporting

Please use GitHub's private security advisory flow for vulnerabilities. Include
the affected version, a minimal sanitized reproduction, impact, and a proposed
mitigation when available. Do not open a public issue for an undisclosed
security vulnerability.

## Privacy boundaries

The default importer does not retain raw input. Opt-in retention uses a managed
directory, opaque SHA-256 names, size limits, and path validation. Logs and
issues must contain IDs, counts, statuses, and warnings—not message bodies or
raw provider payloads.
