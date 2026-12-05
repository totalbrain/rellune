# ADR-002: Preserve provider provenance

**Status:** Proposed  
**Date:** December 5, 2026

## Decision

Imports will preserve source identifiers, provenance, timestamps, mapping warnings, and provider-specific information that cannot be represented canonically.

## Rationale

Normalization must not silently destroy information needed for traceability, future migration, or loss-aware export.

## Consequences

Storage and schema evolution must support extensions and an explicit raw-source retention policy. Exports must document unavoidable information loss.
