# Stage 6 — Development plan

**Status:** Ready for Stage 7 implementation
**Date:** December 6, 2026
**Scope:** MVP implementation planning for the local-first runtime
**Depends on:** Product Definition, Canonical Data Model, Import/Export Architecture, Stage 5, ADR-001 through ADR-007

## 1. Stage outcome

Stage 6 turns the product and architecture decisions into an ordered, testable
implementation plan. It does not add a public API, MCP/A2A integration, hosted
runtime, live provider synchronization, or a UI framework decision.

The implementation target is a small Python application with these internal
application-service boundaries:

```text
provider adapters
        |
        v
import service ---- canonical SQLite repository ---- FTS5 projection
        |                         |
        +--> provenance/source store
        |
        +--> search / browse / organize / export / delete services
```

The canonical store is authoritative. FTS rows, duplicate indexes, previews,
and export files are derived and must be rebuildable.

## 2. Current baseline and gaps

The repository currently contains a stage 4 importer with ChatGPT and Grok
adapters, an in-memory archive, and unit tests for normalization, duplicate
detection, and archive-level validation. The following stage 5 capabilities
are not implemented yet:

| Area | Current state | Stage 7 target |
|---|---|---|
| Canonical persistence | In-memory `Archive` | SQLite repository with migrations and transactions |
| Import transaction | Appends directly to memory | Atomic bounded batches with import-run records |
| Search | None | Rebuildable SQLite FTS5 projection |
| Browse/filter | None | Account/lifecycle-safe conversation views |
| Projects/tags | Model not implemented | Account-scoped many-to-many organization |
| Artifacts/tool calls/branches | Partially preserved in extensions | Explicit canonical records and relationships where supported |
| Provenance | In-memory conversation/message metadata | Durable append-only provenance and retention state |
| Export | None | Versioned canonical archive with loss report |
| Deletion | None | Canonical, index, retained-source, and derived-data cleanup |
| Fixtures | Synthetic importer fixtures | Sanitized ChatGPT/Grok fixtures plus malformed cases |

The existing importer should be reused behind the import service boundary. It
must not gain knowledge of SQLite, FTS5, projects, tags, or UI concerns.

## 3. Epics and deliverables

### E0 — Contract freeze and test harness

**Purpose:** Make implementation assumptions explicit before schema work.

Tasks:

1. Define Python-facing repository and application-service interfaces from the
   contracts in Stage 5.
2. Freeze canonical and archive versions at `1.0` for the MVP baseline.
3. Add sanitized fixture conventions and a test-data policy. Real exports,
   secrets, and personal archives remain outside the repository.
4. Add a test matrix for happy path, malformed input, unsupported data,
   duplicates, deletion, rebuild, and round-trip export.

Exit: all later epics can import contracts without inventing provider-specific
database fields or public HTTP representations.

### E1 — SQLite schema, migrations, and repository

**Purpose:** Establish the authoritative local data store.

Tasks:

1. Add migration bootstrap and schema version tracking.
2. Enable foreign keys and WAL where supported; keep a safe fallback for
   filesystems that do not support WAL.
3. Create account, provider, conversation, message, content-part, branch,
   artifact, project, tag, conversation-project/tag link, tool-call,
   import-run, and provenance tables.
4. Add lifecycle fields and account-scoped uniqueness/deduplication keys.
5. Store timestamps as UTC ISO-8601 text without substituting import time for a
   missing source timestamp.
6. Make repository reads exclude deleted/purged records by default.

Exit: a repository round trip preserves the canonical model, relationships,
source identifiers, extensions, provenance, and lifecycle state.

### E2 — Durable import application service

**Purpose:** Move the existing importer onto the transactional boundary.

Tasks:

1. Implement `import_archive(provider, input, options) -> ImportSummary`.
2. Persist an import-run record with fingerprint, adapter version, status,
   counts, warnings, and failures.
3. Use bounded transactions for large inputs and prevent partial
   archive-level success.
4. Preserve source record paths, mapping warnings, unknown roles/content,
   and retention state.
5. Detect duplicates using provider/source identity first and deterministic
   fallback keys second; uncertain collisions become reviewable warnings.
6. Ensure re-importing the same archive is safe and observable.

Exit: both adapters import into SQLite, failure summaries are actionable, and
the existing stage 4 behavior remains covered by tests.

### E3 — Search projection and browse service

**Purpose:** Provide private, lifecycle-aware retrieval.

Tasks:

1. Add an FTS5 table containing only searchable projection data and canonical
   local IDs.
2. Index conversation title, message text, provider, roles, and searchable
   project/tag labels through an explicit text projection.
3. Update/delete projection rows in the same application operation as
   canonical changes where practical.
4. Implement `search(query, filters) -> SearchResults` with account and
   lifecycle filtering before result delivery.
5. Implement `browse_conversation(id) -> ConversationView` by resolving hits
   back to canonical records.
6. Implement a full rebuild command/service for restore, migration, and
   corruption recovery.

Exit: search never treats FTS payload as authoritative, deleted records do not
appear, and a dropped projection can be rebuilt from canonical data.

### E4 — Organization services

**Purpose:** Implement the MVP's project and tag behavior.

Tasks:

1. Add account-scoped project and tag creation/update operations.
2. Add explicit many-to-many conversation links.
3. Implement `organize(conversation_id, project/tag changes) -> OrganizationResult`.
4. Make organization changes transaction-safe and searchable through the
   derived projection.
5. Reject organization of records outside the active account or records that
   are no longer active.

Exit: users can browse/filter by project and tag without provider-specific
rules leaking into the organization service.

### E5 — Versioned export and deterministic re-import

**Purpose:** Deliver portability without claiming provider-native round trips.

Tasks:

1. Implement `export_archive(selection, format_version) -> ExportReport`.
2. Emit the canonical archive envelope with schema/archive versions,
   provenance, relationships, and `loss_report`.
3. Exclude deleted/purged records by default.
4. Record intentional information loss, unsupported content, and retention
   limitations explicitly.
5. Add an importer for the normalized archive or a repository-level round-trip
   path that verifies deterministic results.

Exit: export is provider-independent, versioned, reproducible for the same
selection, and its result can be validated without a provider-native adapter.

### E6 — Privacy, retention, deletion, and operational safety

**Purpose:** Ensure privacy behavior is applied across every representation.

Tasks:

1. Implement explicit source retention states: `not-retained`, `retained`,
   and `purged`.
2. Store retained files only below the managed archive directory using opaque
   references, size limits, path traversal checks, and integrity hashes.
3. Implement `delete_data(scope) -> DeletionReport` for canonical rows, FTS,
   retained sources, previews, and derived artifacts.
4. Report anything retained because of policy or technical failure.
5. Keep logs limited to IDs, counts, statuses, and warnings; never log message
   bodies, tokens, or raw provider payloads.
6. Add backup/restore and projection-rebuild documentation.

Exit: deletion is testable and complete for the declared scope, and no MVP
operation requires a network listener or external authorization flow.

### E7 — CLI/integration validation and release gate

**Purpose:** Validate the application services as a usable local MVP slice.

Tasks:

1. Add a thin CLI or local harness that only calls application services.
2. Run fixture imports for ChatGPT and Grok, search, browse, organization,
   export, delete, and rebuild in one end-to-end scenario.
3. Add large-archive tests using generated/sanitized data and bounded memory
   assertions where practical.
4. Add migration, backup/restore, and failure-recovery checks.
5. Produce a release checklist covering privacy, versioning, and data loss.

Exit: the MVP acceptance criteria in Product Definition pass against
representative sanitized fixtures and the Stage 7 work can be marked complete.

## 4. Dependency order

```text
E0 contract freeze
  |
  v
E1 SQLite repository and migrations
  |
  +--> E2 durable import
  |       |
  |       v
  |     E3 search/browse ----+
  |                          |
  +--> E4 organization -------+--> E5 export
                               |
                               v
                         E6 privacy/deletion
                               |
                               v
                         E7 integration gate
```

E2 may begin adapter fixture work in parallel with E1, but no provider adapter
may write directly to the repository. E3 and E4 can proceed in parallel once
E1 is stable. E5 and E6 must consume application services so export and
deletion cannot accidentally omit indexes or retained source data.

## 5. Acceptance criteria by capability

| Capability | Acceptance criteria |
|---|---|
| Import | ChatGPT and Grok fixtures import through separate adapters; malformed archive errors are actionable; repeated imports do not silently duplicate. |
| Canonical model | Required identities, roles, timestamps, relationships, provenance, extensions, and lifecycle state survive persistence. |
| Large input | Processing is incremental/batched; memory does not grow with the full raw archive unnecessarily; a failed archive does not look successful. |
| Search | Active records only by default; account scope is enforced; FTS hits resolve to canonical records; projection rebuild restores equivalent results. |
| Browse/filter | Conversation order, content parts, branches/parent links where available, source metadata, and organization labels are returned from canonical data. |
| Organization | Projects and tags are account-scoped, many-to-many, transaction-safe, and reflected in search filters. |
| Export | Envelope includes versions, records, provenance, relationships, and loss report; deleted data is excluded; output is deterministic for a fixed selection. |
| Deletion | Canonical, search, retained-source, preview, and derived records are removed or reported as retained by policy/failure. |
| Privacy | No network listener is required; logs contain no message bodies/secrets; raw source retention is explicit and path-safe. |

## 6. Essential test plan

### Unit tests

- adapter role/content/timestamp normalization;
- unknown role and content preservation;
- stable local IDs and duplicate-key behavior;
- repository serialization/deserialization;
- migration version checks;
- FTS text projection and query filters;
- project/tag link validation;
- export loss-report generation;
- retention path and size validation.

### Integration tests

- ChatGPT and Grok fixture import into a temporary SQLite archive;
- atomic rollback on archive-level failure;
- bounded batch import and import summary persistence;
- duplicate re-import with unchanged canonical counts;
- search, browse, project/tag filtering, and lifecycle filtering;
- FTS drop-and-rebuild equivalence;
- export then normalized re-import/determinism check;
- deletion removes canonical and derived data;
- retained-source deletion and failure reporting;
- backup/restore followed by search rebuild.

### Regression and safety tests

- provider adapter cannot access repository APIs;
- imported content is never executed or interpolated as SQL;
- path traversal and oversized artifact rejection;
- logs do not contain message bodies, tokens, or raw payloads;
- unsupported archive major versions are rejected clearly;
- real/personal export paths are not part of test fixtures or tracked files.

## 7. Definition of done for Stage 6

Stage 6 is complete when:

1. Every MVP capability has an owner-facing epic and ordered tasks.
2. Dependencies identify the safe implementation sequence.
3. Each capability has observable acceptance criteria.
4. Essential unit, integration, regression, and privacy tests are listed.
5. The plan preserves the canonical model and Stage 5 boundaries.
6. No task silently introduces public HTTP, MCP, A2A, hosted multi-tenancy,
   live synchronization, or a UI framework commitment.

## 8. Stage 7 implementation slices

The first implementation slices should be delivered in this order:

1. E0 + E1: contracts, migrations, repository, and persistence tests.
2. E2: durable import and fixture expansion.
3. E3: FTS5 projection, search, browse, and rebuild.
4. E4: projects, tags, and filters.
5. E5: export, loss report, and deterministic round trip.
6. E6: retention, deletion, backup, and privacy tests.
7. E7: thin local harness and end-to-end release gate.

Each slice must leave the previous slice runnable and must add tests before
claiming the corresponding acceptance criteria.
