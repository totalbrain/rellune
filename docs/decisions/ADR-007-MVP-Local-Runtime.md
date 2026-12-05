# ADR-007: Local SQLite runtime for the MVP

**Status:** Accepted for MVP implementation
**Date:** December 6, 2026

## Decision

Rellune's MVP will run as a local-first Python application. SQLite is the
canonical persistence store, SQLite FTS5 is the rebuildable full-text search
projection, and application services are in-process contracts consumed by a
future local UI or CLI. No public HTTP API, hosted database, MCP server, A2A
integration, or network listener is required for the MVP.

## Context

The product definition requires private-by-default local storage, repeatable
imports, search, organization, deletion, and portable export. The system
architecture explicitly keeps provider adapters, canonical storage, search, and
application services separate. The MVP does not require multi-user hosting or
external integrations.

## Consequences

Positive consequences:

- Minimal installation and operating cost.
- A portable, user-owned archive with straightforward backup and rebuild paths.
- FTS5 provides useful search without a second service.
- Provider adapters remain independent of storage and future protocols.

Trade-offs:

- A single local archive is the initial scaling and concurrency boundary.
- SQLite FTS5 is not a commitment to hosted-scale search.
- Raw source and binary artifact retention require explicit filesystem policy.
- A later hosted runtime will need a reviewed migration for tenancy, auth,
  encryption, backups, and operations.

## Rejected for MVP

- PostgreSQL plus a separate search service: operational complexity is not
  justified before representative archive-size evidence exists.
- Public REST/OpenAPI API: no validated external API use case exists yet.
- MCP/A2A: explicitly outside the MVP release boundary.
- Cloud object storage: conflicts with local-first privacy and is unnecessary
  for the initial single-user runtime.
