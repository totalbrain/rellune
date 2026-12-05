# Stage 5 — Technology and runtime architecture

**Status:** Selected for MVP implementation
**Date:** December 6, 2026
**Scope:** Local-first persistence, search, application services, and runtime boundaries

## Outcome

Stage 5 selects the smallest runtime architecture that satisfies the MVP without
introducing a hosted service, public API, or protocol integration. The selected
architecture is:

```text
CLI / future local UI
          |
          v
Internal application services
  import | browse | search | organize | export | delete
          |
          +--> Canonical repository (SQLite)
          +--> Search projection (SQLite FTS5)
          +--> Source/artifact store (explicit retention policy)
```

The canonical database is authoritative. Search rows, previews, duplicate keys,
and export files are derived data and must be rebuildable.

## Selected technologies

| Concern | MVP choice | Reason | Explicitly deferred |
|---|---|---|---|
| Runtime | Python 3.11+ | Already used by the importer; low operational cost | Separate service runtime |
| Canonical persistence | SQLite in a user-selected local data directory | Transactions, portability, simple backup, no server | PostgreSQL/hosted database |
| Full-text search | SQLite FTS5, with a content/search projection | Ships with the local database and supports ranking/filter joins | Elasticsearch/OpenSearch |
| Structured source data | SQLite JSON columns/text plus canonical columns | Preserves provider extensions without coupling the schema to a provider | Document database |
| Raw source/artifacts | Optional managed files directory referenced by provenance | Keeps large binaries out of hot relational rows and makes retention explicit | Object storage service |
| API boundary | In-process application-service interfaces | Matches the local-first MVP and avoids premature public contracts | HTTP/OpenAPI, MCP, A2A |
| UI | No framework selected yet; consume application services | Keeps domain logic independent of presentation | Desktop/web framework |
| Observability | Structured local logs and import summaries; basic counters | Meets MVP operations needs without hosted telemetry | OpenTelemetry/distributed tracing |

Technology selection is intentionally conservative: it minimizes deployment and
privacy risk while leaving clear seams for a later hosted or multi-user runtime.

## Runtime boundaries

The following boundaries are mandatory even though the MVP runs in one process:

1. **Adapters** parse provider formats and emit canonical entities. They do not
   access repositories, FTS, projects, tags, or UI state.
2. **Application services** own use cases and authorization checks. The initial
   local account is the isolation boundary; every read/write accepts or derives
   an account scope.
3. **Repositories** persist canonical entities and import-run/provenance data.
   They do not implement provider parsing or search ranking.
4. **Search projection** receives canonical changes and can be dropped and
   rebuilt. Search results must resolve back to active canonical records.
5. **Source/artifact storage** is governed by retention state. A missing or
   purged source must not make canonical records appear available when it is not.

The internal service contracts are:

```text
import_archive(provider, input, options) -> ImportSummary
search(query, filters) -> SearchResults
browse_conversation(conversation_id) -> ConversationView
organize(conversation_id, project/tag changes) -> OrganizationResult
export_archive(selection, format_version) -> ExportReport
delete_data(scope) -> DeletionReport
```

These are application boundaries, not promises of a public HTTP API.

## Persistence design

### Database and transaction rules

- Use one SQLite database per local archive.
- Enable foreign keys and WAL mode where supported by the target filesystem.
- Apply schema migrations before opening application services.
- Commit one import run atomically at the canonical-record level; a failed
  archive-level validation must not leave a partial successful-looking run.
- For large inputs, parse incrementally and batch writes inside bounded
  transactions. The import summary remains the source of actionable progress.
- Store UTC timestamps as ISO-8601 text with source precision metadata where
  available. Never replace a missing source timestamp with import time.
- Keep opaque local IDs separate from provider/source IDs and duplicate keys.

### Minimum physical areas

The physical schema should contain separate tables (or equivalent repository
boundaries) for accounts, providers, conversations, messages, content parts,
branches, artifacts, projects, tags, conversation-project/tag links, tool calls,
import runs, and provenance. Provider-specific values belong in namespaced JSON
extensions or retained source references.

The first implementation should add uniqueness constraints for local IDs and
provider/source identities where the canonical contract permits them. Duplicate
keys must produce a reviewable duplicate result rather than silently merging
uncertain records.

## Search design

FTS5 is a derived projection over active conversation/message content. A search
document should include the canonical local IDs, provider, title, message text,
roles, and searchable project/tag labels while keeping full payloads in the
canonical store.

- Search only active records by default.
- Apply account and lifecycle filters before returning results.
- Resolve every hit to canonical data; never render FTS payload as authoritative.
- Rebuild the projection from canonical records after schema changes, restore,
  or detected corruption.
- Deleting or purging a conversation must remove its search projection in the
  same application operation, with a rebuild path as a safety net.
- Unknown/structured content may be indexed only through an explicit searchable
  text representation; the original value remains in canonical preservation
  data.

## Source and artifact retention

Raw exports are not automatically retained. The import option and provenance
record must state whether a source is `not-retained`, `retained`, or `purged`.
Retained files live below the archive's managed data directory and are addressed
by opaque references, not user-provided paths. File size limits, path traversal
checks, and integrity hashes are required before persistence.

Deletion must cover canonical records, FTS rows, retained source files, previews,
and derived artifacts. A deletion report must list anything retained because of
policy or a technical failure.

## Cost, deployment, and scaling

The MVP has no server bill, no always-on process, and no mandatory network access.
The main operational costs are local disk, CPU for import/search, and backup
storage chosen by the user. SQLite/FTS5 is sufficient for a single-user local
archive and representative large sanitized archives; it should be load-tested
before treating archive-size limits as stable.

If later evidence requires hosted multi-user access, the application-service and
repository boundaries allow a PostgreSQL/search implementation to be evaluated
without changing adapters or the canonical serialized contract. That migration
requires a new architecture decision covering tenancy, authorization, backups,
encryption, and operational cost.

## Security and privacy controls

- No network listener is required or started by the MVP.
- Imported content is untrusted data; enforce input size/resource limits and
  never treat message content as executable instructions.
- Logs contain IDs, counts, statuses, and warnings—not message bodies, tokens, or
  raw provider payloads.
- Export and deletion go through application services so indexes and retained
  source data cannot be accidentally omitted.
- Local file permissions and backup handling are deployment responsibilities and
  must be documented for each supported OS.

## Stage 5 acceptance criteria

Stage 5 is complete when:

1. The selected stack and rationale are recorded.
2. Canonical persistence and derived search responsibilities are separated.
3. Internal service contracts exist without implying a public API.
4. Import, search, deletion, retention, backup/rebuild, and failure boundaries
   are specified.
5. The design remains within the MVP and does not introduce MCP, A2A, hosted
   multi-tenancy, or provider-native synchronization.

Stage 7 will implement these choices and validate them against sanitized ChatGPT
and Grok fixtures plus large-archive and deletion/rebuild tests.

## Deferred decisions

- Desktop versus web UI framework.
- Exact SQLite migration library and schema migration format.
- Raw-source retention duration and encryption mechanism.
- Artifact preview/thumbnail strategy.
- Hosted deployment, public API, OAuth/OIDC, OpenTelemetry, MCP, and A2A.
