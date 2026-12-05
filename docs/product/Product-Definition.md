# Rellune — Product Definition

**Status:** Draft for review  
**Version:** 0.1  
**Phase:** MVP planning

## Product summary

Rellune is a provider-independent archive for preserving, organizing, searching, understanding, and eventually transferring AI conversation histories. The product treats conversations as durable, user-owned knowledge rather than provider-locked chat logs.

## MVP

The MVP will:

1. Import supported ChatGPT and Grok conversation exports.
2. Normalize them into a provider-independent model.
3. Preserve source metadata, timestamps, roles, attachments, and provider identifiers where available.
4. Search across imported conversations.
5. Support browsing, filtering, tagging, and project organization.
6. Export the user's normalized archive without vendor lock-in.

Automatic knowledge graphs, cross-provider context injection, AI memory synchronization, public developer APIs, MCP, and A2A are outside the MVP.

## Product principles

- User data is private by default and portable by design.
- Import must be repeatable without silent duplicates.
- Provider-specific parsing stays isolated from the canonical model.
- Information should be preserved when it cannot be normalized cleanly.
- Large archives should be processed incrementally.

## Success criteria

The MVP is ready for validation when sanitized ChatGPT and Grok fixtures can be imported deterministically, searched, browsed, organized, exported, and re-imported without silent data loss or duplicate creation.

See [Product & Engineering Handoff](../product-handoff.md) for the initial project context.
