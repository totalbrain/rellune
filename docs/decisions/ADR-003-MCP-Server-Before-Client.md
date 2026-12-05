# ADR-003: MCP Server before MCP Client

**Status:** Proposed  
**Date:** December 5, 2026

## Decision

If MCP is implemented, Rellune will prioritize a read-oriented MCP Server before an MCP Client.

## Rationale

Exposing authorized user-owned archive knowledge to external AI applications is more aligned with the product direction than making Rellune consume external tools.

## Consequences

Safe retrieval services, authorization, revocation, auditability, and context minimization must precede MCP exposure. MCP remains outside the MVP.
