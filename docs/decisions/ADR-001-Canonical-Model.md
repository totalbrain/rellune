# ADR-001: Protocol-independent canonical model

**Status:** Proposed  
**Date:** December 5, 2026

## Decision

Rellune will define a provider-independent canonical domain model. Provider adapters and protocol adapters translate to and from that model; neither owns core business semantics.

## Rationale

The product must support multiple providers and future integrations without coupling its data model to one export format or protocol.

## Consequences

The model needs explicit versioning, validation, migration behavior, and extension points. Adapters remain independently testable.
