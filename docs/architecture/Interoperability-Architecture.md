# Rellune — Interoperability Architecture

**Status:** Current baseline
**Version:** 0.1  
**Date:** December 5, 2026  
**Decision status:** Proposed; not yet approved

## 1. Purpose and scope

This document defines how Rellune can interoperate with conversation providers, external applications, and future AI agents. It is an architecture proposal, not evidence that any adapter, API, or protocol implementation already exists.

Rellune is a provider-independent archive for preserving, organizing, searching, understanding, and eventually transferring AI conversation histories. Interoperability therefore includes:

- importing provider exports into a common model;
- preserving source identifiers, metadata, provenance, and unmapped information;
- exporting the user's normalized archive without vendor lock-in; and
- exposing selected, authorized information to external applications in later phases.

The MVP remains limited to ChatGPT and Grok import, normalization, search, browsing, organization, and export. MCP, A2A, public APIs, live synchronization, and AI context injection are not MVP requirements.

## 2. Baseline and constraints

The current repository is an alpha technical preview. The documents establish
the MVP direction and architecture intent, while the implementation is being
validated against representative sanitized ChatGPT and Grok exports. Real
export evidence is required before the canonical schema and provider contracts
can be treated as an MVP compatibility guarantee.

The architecture must therefore:

1. keep provider-specific parsing isolated and testable;
2. keep the canonical domain model independent of protocols and providers;
3. preserve information that cannot be normalized cleanly;
4. make imports repeatable and detect duplicates;
5. treat conversation content as untrusted data; and
6. avoid adding integration complexity before a concrete use case exists.

### Decision-state convention

The documents use three distinct states:

- **Current baseline:** Existing product commitments, including the ChatGPT/Grok MVP scope and the provider-independent model direction. These are the working constraints for implementation.
- **Proposed decision:** Recommendations recorded in `docs/decisions/ADR-*.md`. They are not approved architecture decisions until explicitly reviewed.
- **Open question:** A decision intentionally deferred because requirements, deployment, or validation evidence is not yet available.

This document does not silently promote a proposed ADR to an approved decision.

## 3. Interoperability domains

### 3.1 Provider interoperability

Provider adapters parse and validate source exports, map them to the canonical model, retain source identifiers and provenance, and preserve provider-specific fields through an explicit extension or raw-source mechanism. Provider-specific logic must not leak into core domain services.

### 3.2 Tool and agent interoperability

MCP, OpenAPI, OAuth/OIDC, and A2A solve different problems. MCP can expose authorized resources and operations to AI applications; OpenAPI can describe a future HTTP API; OAuth/OIDC can support delegated authorization; and A2A can support later agent-to-agent workflows. None replaces the canonical model or import pipeline.

### 3.3 Context and knowledge portability

Later versions may retrieve relevant conversations, assemble provenance-aware context packages, expose project knowledge, or share approved artifacts. Authorization, retrieval relevance, and context assembly are separate concerns.

## 4. Logical architecture

```text
Provider exports ──> Provider adapters ──> Import/normalization services
                                             │
                                             v
                                      Canonical domain model
                                       │       │        │
                                       v       v        v
                                    Search   Archive   Application services
                                                         │
                              ┌──────────────────────────┼──────────────────────┐
                              v                          v                      v
                         User interface            Future HTTP API       Future MCP server
```

External protocols must call application services, never internal tables or provider-specific representations. This permits storage and schema changes without rewriting every integration.

## 5. Canonical model and preservation

The canonical model represents Rellune concepts such as users/accounts, providers, conversations, messages, branches, attachments/artifacts, projects, tags, tool calls, import runs, and provenance. The MVP semantic contract is defined in `Canonical-Data-Model.md`; the physical schema remains an implementation detail.

The model must remain independent of MCP, A2A, OpenAPI, and any provider. A serialized representation may use versioned JSON Schema, but JSON Schema is a validation/contract mechanism, not the domain model itself.

Normalization must be loss-aware. For every source record, the importer should retain source identity and timestamps where available, record mapping decisions and warnings, and preserve unmapped provider data through an explicit extension or source-preservation mechanism. Export documentation must identify unavoidable information loss.

## 6. Protocol assessment

| Technology | Intended role | MVP position |
|---|---|---|
| MCP | Read-oriented external access to authorized Rellune search and retrieval | Out of scope |
| A2A | Future collaboration between a Rellune agent and other agents | Out of scope |
| OpenAPI | Contract for a future stable HTTP API | Conditional; only if an API is needed |
| OAuth 2.0 / OIDC | Delegated authorization and, where needed, identity | Conditional on external access design |
| JSON Schema | Validation and versioned serialized contracts | Use when canonical contracts are defined |
| OpenTelemetry | Operational traces, metrics, and logs | Basic logs/metrics first |
| Agent Skills | Reusable workflows for archive analysis | Future, demand-driven |

Adopting a standard is not itself an interoperability strategy. Each integration requires compatible semantics, authorization, versioning, and security boundaries.

## 7. Future MCP direction

If a validated external-access use case appears, the first candidate is a read-oriented MCP Server. Candidate operations include searching conversations, retrieving an authorized conversation or message range, searching a project, and retrieving an approved artifact. Exact tools, resources, URI conventions, and input schemas remain open.

MCP access must enforce explicit user authorization, least privilege, read-only defaults, tenant/resource isolation, input validation, output filtering, auditability, revocation, and context minimization. Imported conversation content is untrusted data and must never be treated as integration-level instructions.

## 8. Security and privacy requirements

- User data is private by default.
- External access is denied unless explicitly authorized.
- Read and write permissions are separate; write operations require a separate design.
- Authorization is enforced at the application-service boundary.
- Tokens and secrets are never stored in conversation content, logs, or source control.
- Deletion, revocation, export, and audit behavior are documented before remote integrations ship.
- Raw provider exports follow an explicit, privacy-aware retention policy.

## 9. Delivery sequence

### Phase 1 — MVP foundation

Implement ChatGPT and Grok adapters, deterministic normalization, canonical storage, provenance and artifact preservation, validation, duplicate detection, local search, browse/filter/tag/project features, normalized export, and privacy/deletion behavior. No MCP, A2A, public API, live synchronization, or context injection is required.

### Phase 2 — Stable integration foundation

Stabilize schema contracts, define application-service interfaces, document migrations, assess actual API demand, and define access-control requirements.

### Phase 3 — Context interoperability

If justified, implement a read-oriented MCP Server, authorized search/retrieval, provenance-aware context assembly, deployment-appropriate OAuth/OIDC, and integration/security tests.

### Phase 4 — Agent ecosystem

Only after validated demand, evaluate MCP Client, A2A, Agent Skills, and advanced context synchronization.

## 10. Open questions

The following remain intentionally open: local-first versus hosted deployment; API boundary; raw-export retention; representation of branches, regenerated responses, tool calls, and multimodal artifacts; project/conversation access control; MCP resources versus tools; provenance in context packages; local versus remote authorization; compatibility policy; and the first external application to support.

## 11. Recommendation

Rellune should be protocol-aware but not protocol-dependent. Build the import, canonical-model, provenance, search, retrieval, and export foundation first. Add protocol adapters only when a concrete integration requires them. The proposed decisions are tracked separately in `docs/decisions/` and are not approved by this document alone.

## References

- [Model Context Protocol](https://modelcontextprotocol.io/specification/)
- [A2A Protocol](https://a2a-protocol.org/latest/)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [JSON Schema](https://json-schema.org/specification)
- [OAuth 2.0 Security Best Current Practice (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700)
- [OpenTelemetry](https://opentelemetry.io/docs/)
- [Agent Skills](https://agentskills.io/)
