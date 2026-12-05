# Rellune — MVP Roadmap

**Status:** Current baseline
**Basis:** Product Definition and current repository handoff

## 2. Product & Architecture Baseline

- Final MVP scope document.
- Logical system architecture.
- MVP, V1, and Future boundaries.
- Decision records and documentation consistency checks.

## 3. Canonical Data Model

**Status:** Design complete; implementation validation continues in stages 4 and 5.

- User / Account / Provider.
- Conversation / Message / Branch.
- Attachment / Artifact.
- Project / Tag.
- Source metadata / Provenance.
- Tool calls and provider-specific data.
- Versioning and schema evolution.

## 4. Import & Normalization

**Status:** Baseline implementation complete; validation against real sanitized exports remains before schema freeze.

- Inspect the real ChatGPT export format.
- Inspect the real Grok export format.
- Design provider adapters.
- Validation and error handling.
- Idempotency and duplicate detection.
- Preserve information that cannot be normalized.

## 5. Technology & Runtime Architecture

**Status:** Selected for MVP implementation; see [Stage 5 — Technology and runtime architecture](Stage-5-Technology-and-Runtime-Architecture.md) and [ADR-007](../decisions/ADR-007-MVP-Local-Runtime.md).

- Backend and frontend.
- Database and search.
- File/object storage.
- API and application services.
- Cost and deployment feasibility.
- Select the simplest architecture suitable for the MVP.

## 6. Development Plan

**Status:** Complete; implementation-ready plan recorded in [Stage 6 — Development plan](Stage-6-Development-Plan.md).

- Define epics and tasks.
- Map dependency order.
- Define acceptance criteria for each capability.
- Define essential tests.
- Prepare the implementation plan for Codex.

## 7. MVP Implementation & Validation

**Status:** In progress; local CLI and synthetic end-to-end validation are implemented.

- Implement import.
- Implement persistence.
- Implement search and browsing.
- Implement project and tag management.
- Implement export.
- Test with real and large archives.

## Working rules

- Do not expand the MVP without a documented product decision.
- Do not remove prior decisions without recording the reason.
- Keep documentation ahead of code only where it provides implementation-ready design or technical specifications.
- Evaluate technology by cost, complexity, maintainability, and product value.
- Every stage must produce a concrete, reusable output.
- Automate execution wherever practical to minimize manual interaction.

MCP and A2A remain outside the executable MVP unless the scope is explicitly changed through an ADR.
