# Rellune — System Architecture

**Status:** Draft for review  
**Decision status:** Proposed; not yet approved

## Scope

This document describes the logical MVP architecture. It does not select a final programming language, database, deployment model, or hosting provider.

## Logical flow

```text
Provider export
      |
      v
Importer / provider adapter
      |
      v
Validation and normalization
      |
      v
Canonical domain model
      |-------------+-------------+
      v             v             v
  Persistence     Search       Archive export
      |
      v
Browse / filter / tag / project services
      |
      v
User interface or minimal application API
```

## Component responsibilities

| Component | Responsibility |
|---|---|
| Provider adapter | Parse one provider's export format and emit normalized input plus provenance. |
| Import pipeline | Validate, normalize, detect duplicates, report warnings, and process incrementally. |
| Canonical model | Represent provider-independent conversations, messages, branches, artifacts, projects, tags, and provenance. |
| Persistence | Store canonical records and privacy-controlled source data. |
| Search index | Provide full-text search and filters across authorized records. |
| Application services | Own use cases such as import, search, browse, organize, and export. |
| UI/API boundary | Translate user or client requests without owning domain rules. |

External protocols and future provider integrations must use application services rather than internal storage structures.

## MVP boundaries

The MVP requires local persistence, full-text search, deterministic import, and archive export. It does not require public APIs, remote multi-tenant deployment, live synchronization, MCP, A2A, or AI context injection. Those are follow-on decisions.

## Cross-cutting requirements

User data is private by default. Imports must be repeatable, operations should be observable, failures should be actionable, and deletion/export behavior must be documented. Secrets and personal exports must never be committed to the repository.
