# Rellune — Canonical Data Model

**Status:** Draft for review  
**Decision status:** Proposed; schema not yet implemented

## Design goals

The canonical model must be provider-independent, loss-aware, versionable, searchable, and suitable for normalized export. It represents Rellune domain concepts rather than copying an external provider or protocol schema.

## Core entities

| Entity | Purpose | Initial identity guidance |
|---|---|---|
| User / Account | Owner and isolation boundary for imported data. | Stable local identifier. |
| Provider | Source system such as ChatGPT or Grok. | Provider key plus display name. |
| Conversation | Conversation metadata and root of message history. | Local ID plus source ID and provider. |
| Message | A user, assistant, tool, or system contribution. | Local ID, source ID where available, and conversation relation. |
| Branch | Alternate or regenerated message path. | Explicit parent/branch relations; do not flatten silently. |
| Attachment / Artifact | Files, images, generated outputs, or linked content. | Local ID plus source reference and integrity metadata. |
| Project / Tag | User organization and retrieval aids. | Account-scoped identifiers. |
| Provenance | Source, import run, mapping, and retention metadata. | Immutable source reference where possible. |
| Tool call | Structured invocation and result associated with a message. | Preserve provider payload when not fully normalized. |

## Preservation rules

- Preserve original timestamps and provider identifiers where available.
- Keep source and normalized representations distinguishable.
- Record unmapped provider fields through an explicit extension mechanism.
- Preserve relationships needed to reconstruct branches and artifacts.
- Store mapping warnings and import-run references for audit and troubleshooting.
- Export must identify information that could not be represented without loss.

## Versioning

Every serialized archive and canonical schema needs a version. Schema changes require compatibility notes and, when needed, an explicit migration. JSON Schema may validate serialized contracts, but it does not replace domain semantics.

## Open decisions

The exact field-level schema, branch representation, multimodal content model, raw-source retention policy, and database mapping remain open until import fixtures and the import/export architecture are designed.
