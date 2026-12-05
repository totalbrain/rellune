# ADR-006: Explicit authorization for external context access

**Status:** Proposed  
**Date:** December 5, 2026

## Decision

External integrations may access only explicitly authorized resources, with read-only access as the initial default.

## Rationale

Conversation archives can contain sensitive personal, professional, financial, or confidential information.

## Consequences

Authorization is enforced at the application-service boundary, access must be revocable, and sensitive operations must be auditable. Remote authorization details remain open until deployment requirements are known.
