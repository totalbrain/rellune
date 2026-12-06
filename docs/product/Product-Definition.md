# Rellune — Product Definition

**Status:** MVP target definition; implementation is currently an alpha technical preview
**Version:** 1.0
**Date:** December 5, 2026
**Phase:** MVP planning and real-export validation

## Product summary

Rellune is a provider-independent archive for preserving, organizing, searching, understanding, and eventually transferring AI conversation histories. The product treats conversations as durable, user-owned knowledge rather than provider-locked chat logs.

## 1. MVP scope

The MVP will provide:

1. Import supported ChatGPT and Grok conversation exports.
2. Normalize them into a provider-independent model.
3. Preserve source metadata, timestamps, roles, attachments, and provider identifiers where available.
4. Search across imported conversations.
5. Support browsing, filtering, tagging, and project organization.
6. Export the user's normalized archive without vendor lock-in.

### In scope

- ChatGPT and Grok export import.
- Provider adapters with deterministic parsing and normalization.
- A provider-independent conversation model.
- Source metadata, timestamps, roles, provider identifiers, and supported attachment/artifact references.
- Repeatable imports with duplicate detection and import summaries.
- Local persistence and full-text search.
- Conversation browsing, filtering, tagging, and project organization.
- Versioned normalized archive export.
- Basic privacy, deletion, and data-portability behavior.

### Out of scope

Automatic knowledge graphs, cross-provider context injection, AI memory synchronization, public developer APIs, MCP, A2A, live provider synchronization, remote agent workflows, and provider-native round-trip export are outside the MVP.

## 2. Product principles

- User data is private by default and portable by design.
- Import must be repeatable without silent duplicates.
- Provider-specific parsing stays isolated from the canonical model.
- Information should be preserved when it cannot be normalized cleanly.
- Large archives should be processed incrementally.

## 3. MVP acceptance criteria

The MVP is ready for validation when:

1. Sanitized ChatGPT and Grok fixtures import successfully through separate adapters.
2. The same archive can be imported repeatedly without silent duplicate creation.
3. Validation reports malformed or unsupported records without silently discarding them.
4. Required timestamps, roles, source identifiers, provenance, and supported artifacts are preserved.
5. Users can search, browse, filter, tag, and organize conversations into projects.
6. A versioned normalized archive can be exported and re-imported deterministically.
7. Intentional information loss is reported by the export/import process.
8. Privacy and deletion behavior is documented and tested for stored records and indexes.

## 4. Baseline constraints

- User data is private by default.
- Provider-specific parsing remains outside the canonical domain model.
- Personal exports, secrets, and real user archives must not be committed to the repository.
- Large archives should be processed incrementally.
- Every provider adapter must have sanitized fixtures and failure cases.

## 5. Change control

This document is the current MVP scope baseline. Any addition to the out-of-scope list, removal of an acceptance criterion, or change of initial providers requires an explicit product decision and a corresponding ADR or documented revision. Architecture documents may refine implementation details but must not silently expand this scope.

See [Product & Engineering Handoff](../product-handoff.md) for the initial project context. See [Release Boundaries](Release-Boundaries.md) for MVP/V1/Future scope. See [MVP Roadmap](../development/MVP-Roadmap.md) for the implementation sequence.
