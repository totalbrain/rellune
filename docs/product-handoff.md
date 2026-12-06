# Rellune — Product & Engineering Handoff

**Version:** 1.0  
**Date:** December 4, 2026  
**Phase:** Alpha technical preview / MVP validation pending
**Initial providers:** ChatGPT and Grok

## Product summary

Rellune helps users preserve, organize, search, understand, and eventually transfer their interaction histories with AI assistants. The project treats conversations as durable user-owned knowledge rather than provider-locked chat logs. The public product name remains undecided; `Rellune` is currently the project codename.

## Problem

AI conversation histories are fragmented across providers, difficult to retrieve as archives grow, and not convenient to reuse or migrate. Valuable technical discussions, decisions, research, preferences, project context, and generated artifacts become isolated inside provider-specific interfaces.

## MVP definition

The MVP should provide:

1. Import of supported ChatGPT and Grok conversation exports.
2. A normalized provider-independent conversation model.
3. Preservation of source metadata, timestamps, message roles, attachments, and provider identifiers where available.
4. Search across imported conversations.
5. Basic browsing, filtering, tagging, and project organization.
6. Export of the user's normalized archive without vendor lock-in.

The MVP does not require automatic knowledge graphs, cross-provider context injection, AI memory synchronization, or public developer APIs. Those remain follow-on capabilities.

## Architecture direction

Keep provider adapters separate from the canonical domain model:

```text
provider export -> importer/adapter -> canonical conversation model
                                         -> index/search
                                         -> archive/export
```

Provider-specific parsing should be isolated and testable. The canonical model should remain stable as new providers are added. Raw source files should be retained only through an explicit, privacy-aware storage policy; secrets and personal exports must never be committed to this repository.

## Initial engineering milestones

- Define the canonical conversation and artifact schema.
- Add ChatGPT and Grok import fixtures using sanitized sample data.
- Implement validation and deterministic normalization.
- Add a local persistence layer and full-text search.
- Expose a minimal browse/search interface or API.
- Add export and round-trip tests.
- Document privacy, deletion, and data portability behavior.

## Non-functional requirements

- User data is private by default.
- Imports must be repeatable without creating silent duplicates.
- Original timestamps and provider provenance should be preserved.
- Large archives should be processed incrementally.
- Every provider adapter should have representative fixtures and failure cases.

## Long-term vision

Rellune may evolve into provider-agnostic personal knowledge infrastructure for conversation portability, knowledge consolidation, cross-platform context continuity, AI memory management, and developer integrations. These are intentionally outside the MVP commitment.
