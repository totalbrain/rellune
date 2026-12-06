# Real export validation gate

Rellune is currently an alpha technical preview. Synthetic fixtures prove that
the application services work together, but they do not prove compatibility
with the changing export formats of ChatGPT and Grok. The MVP cannot be claimed
until representative sanitized exports pass this gate.

## Safe collaboration protocol

1. Keep the original export outside the repository and outside public issues.
2. Remove names, emails, tokens, private URLs, attachments, and sensitive text.
3. Keep the sanitized archive in a local-only path shared directly with the
   maintainer; do not upload it to GitHub.
4. Record only format observations, counts, warnings, and hashes in the issue.
5. Add a minimal synthetic regression fixture for each discovered format case.

## ChatGPT validation

- Confirm the export shape and mapping/tree message structure.
- Check titles, source IDs, timestamps, parent links, branches, content parts,
  unknown roles, attachments, and tool-related metadata.
- Import into a temporary SQLite archive.
- Run `validate`, search, browse, export, rebuild, and duplicate re-import.
- Compare counts and preserved fields with the sanitized source.

## Grok validation

- Confirm the export envelope and message/turn structure.
- Check source IDs, roles, timestamps, content, unsupported fields, and warning
  behavior.
- Repeat the same temporary import, validation, search, export, rebuild, and
  duplicate checks.

## MVP decision record

The MVP readiness issue must include:

- provider and export-format observations;
- archive and message counts;
- warnings and intentionally unsupported data;
- import/search/export/rebuild results;
- duplicate and rollback results;
- migration and privacy notes;
- explicit decision: `ready`, `ready with limitations`, or `not ready`.

Until this evidence exists, releases are alpha technical previews and the
canonical schema remains subject to compatibility corrections.
