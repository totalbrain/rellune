# ADR-005: Standardized contracts for future APIs

**Status:** Proposed  
**Date:** December 5, 2026

## Decision

If a stable external HTTP API is introduced, describe it with OpenAPI and validate relevant serialized payloads with versioned JSON Schemas.

## Rationale

Standard contracts improve discoverability, compatibility testing, and client generation without coupling internal services to public representations.

## Consequences

API contracts require explicit versioning and breaking-change policy. No public API is created merely to adopt a standard.
