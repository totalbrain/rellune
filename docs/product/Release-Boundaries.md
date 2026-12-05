# Rellune — Release Boundaries

**Status:** Current baseline
**Version:** 1.0
**Date:** December 5, 2026

This document prevents architecture work from silently expanding the product scope. A capability moves between columns only through an explicit product decision and, when the change affects architecture or compatibility, an ADR.

| Capability | MVP | V1 | Future / uncommitted |
|---|---|---|---|
| Import | ChatGPT and Grok archive imports through separate adapters | Additional providers selected by demand | Live provider synchronization |
| Canonical model | Conversations, messages, branches where present, artifacts, provenance, import runs | Compatibility/migration tooling and broader provider coverage | Knowledge graph or AI memory model |
| Organization | Browse, filter, full-text search, tags, projects | Saved views, richer retrieval UX | Cross-provider context injection |
| Export | Versioned provider-independent archive, loss report, deterministic re-import | Compatibility-tested schema evolution and migration tooling | Provider-native round-trip export |
| Privacy | Local-first storage, basic deletion, source-retention policy, index cleanup | Stronger policy controls and optional encrypted storage | Hosted multi-tenant privacy model |
| Integration | Internal application-service boundaries only | A public API only if a validated use case exists | MCP, A2A, remote agent workflows, OAuth/OIDC for external access |
| Operations | Actionable import summaries, warnings, failures, basic logs/metrics | More complete observability and recovery tooling | Distributed tracing and hosted operations |

## Exit criteria for V1 planning

V1 planning should not begin by adding protocols. It begins when the MVP acceptance criteria pass on representative sanitized fixtures and there is a concrete demand that cannot be served by the local application-service boundaries. The demand, security model, compatibility policy, and operational cost must then be recorded before expanding scope.
