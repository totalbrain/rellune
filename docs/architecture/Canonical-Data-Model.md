# Rellune — Canonical Data Model

**Status:** Current baseline
**Decision status:** Baseline contract for MVP implementation; physical schema not yet implemented

## Design goals

The canonical model must be provider-independent, loss-aware, versionable, searchable, and suitable for normalized export. It represents Rellune domain concepts rather than copying an external provider or protocol schema.

## Core entities

| Entity | Purpose | Initial identity guidance |
|---|---|---|
| User / Account | Owner and isolation boundary for imported data. | Stable local identifier; one local account is sufficient for MVP. |
| Provider | Source system such as ChatGPT or Grok. | Provider key plus display name. |
| Conversation | Conversation metadata and root of message history. | Local ID plus source ID and provider; soft-deletable. |
| Message | A user, assistant, tool, or system contribution. | Local ID, source ID where available, conversation relation, and stable order. |
| Branch | Alternate or regenerated message path. | Explicit parent/branch relations; do not flatten silently. |
| Attachment / Artifact | Files, images, generated outputs, or linked content. | Local ID plus source reference and integrity metadata. |
| Project / Tag | User organization and retrieval aids. | Account-scoped identifiers; many-to-many links are explicit. |
| Import run | Identity and outcome of one archive import. | Stable run ID, provider, input fingerprint, status, counts, warnings, failures. |
| Provenance | Source, import run, mapping, and retention metadata. | Immutable source reference where possible; linked to the import run. |
| Tool call | Structured invocation and result associated with a message. | Preserve provider payload when not fully normalized. |

## Preservation rules

- Preserve original timestamps and provider identifiers where available.
- Keep source and normalized representations distinguishable.
- Record unmapped provider fields through an explicit extension mechanism.
- Preserve relationships needed to reconstruct branches and artifacts.
- Store mapping warnings and import-run references for audit and troubleshooting.
- Export must identify information that could not be represented without loss.

## MVP shape

Every MVP record has a local identifier and, where applicable, a provider/source identifier. The following fields are required at the domain boundary:

| Record | Required semantics |
|---|---|
| Conversation | local ID, title or nullable title, provider, source reference, created/updated timestamps when available, message ordering, project/tag links, provenance link, deletion state |
| Message | local ID, conversation link, role, content parts, stable order, source reference when available, timestamps when available, provenance link |
| Content part | kind (`text`, `image`, `file`, `link`, or `unknown`), value/reference, and preservation metadata |
| Attachment / artifact | local ID, kind, source reference, media type when known, integrity metadata when retained, and retention state |
| Provenance | provider, source archive/import-run ID, source record path or identifier, mapping warnings, and retention policy/state |
| Import run | stable run identity, input fingerprint, adapter/format version, started/completed state, counts, warnings, failures, and deterministic outcome |

Branches, regenerated responses, tool calls, and multimodal content are represented explicitly when present. If a provider cannot be mapped losslessly, the relationship or payload is retained as an extension/raw-source reference according to the retention policy; it is not silently flattened or discarded.

The canonical model is the source of truth. Search documents, previews, and export bundles are derived representations and must not introduce fields that cannot be traced back to canonical records or provenance.

## Versioning

Every serialized archive and canonical schema needs a version. Schema changes require compatibility notes and, when needed, an explicit migration. JSON Schema may validate serialized contracts, but it does not replace domain semantics.

## Deferred implementation decisions

The physical database mapping, exact branch representation for each provider, multimodal storage policy, and raw-source retention duration remain implementation decisions. They must preserve the baseline semantics above and be validated against sanitized ChatGPT and Grok fixtures before being treated as stable.
