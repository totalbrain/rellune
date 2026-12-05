# Rellune — MVP Roadmap

**Status:** Draft for review  
**Basis:** Product Definition and current repository handoff

## Milestone 1 — Baseline design

- Review and approve the product scope.
- Finalize the canonical entities and preservation rules.
- Define adapter and import-run contracts.
- Choose the simplest suitable local persistence and search approach.

## Milestone 2 — Import foundation

- Add sanitized ChatGPT fixtures and adapter.
- Add sanitized Grok fixtures and adapter.
- Implement validation, normalization, warnings, and duplicate detection.
- Add import summaries and failure cases.

## Milestone 3 — Archive and retrieval

- Persist canonical records and provenance.
- Add full-text search and basic filters.
- Add conversation browsing, projects, and tags.
- Add attachment/artifact references according to the agreed retention policy.

## Milestone 4 — Export and validation

- Implement versioned normalized archive export.
- Add round-trip and idempotency tests.
- Document intentional information loss.
- Document privacy, deletion, and data portability behavior.

## MVP acceptance criteria

The MVP can import representative ChatGPT and Grok exports, preserve required provenance, avoid silent duplicates, support search and organization, export a usable normalized archive, and pass automated validation and round-trip tests.

MCP, A2A, public API, live synchronization, knowledge graphs, and AI memory integration remain future work unless the scope is explicitly changed through an ADR.
