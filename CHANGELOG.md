# Changelog

All notable changes to Rellune are documented here. Releases follow
[Semantic Versioning](https://semver.org/).

## [0.1.5] — 2026-12-06 — Public project governance

### Changed

- Made the authenticated bootstrap configure `RellunePrj` as a public project
  with contributor-facing description and operating guidance.
- Ensured the MVP validation issue is trackable in the public Kanban workflow.

## [0.1.4] — 2026-12-06 — Status correction and MVP validation gate

### Changed

- Corrected release, roadmap, and package metadata to identify Rellune as an
  alpha technical preview rather than a validated MVP.
- Added the real sanitized ChatGPT/Grok export validation protocol and made it
  the explicit MVP readiness gate.
- Updated GitHub bootstrap milestone wording so project tracking does not claim
  MVP readiness before provider evidence exists.

## [0.1.3] — 2026-12-06 — Alpha technical preview

### Added

- SEO and AI-search-friendly documentation guidance.
- Accessible visual placeholders with descriptive SVG titles, descriptions,
  Markdown alt text, and replacement instructions.
- Wiki placeholder assets for architecture, canonical model, Project workflow,
  and import/search flow.
- Final branch synchronization and documentation audit.

This is not the validated MVP. Real sanitized ChatGPT and Grok export
validation is still required before claiming MVP readiness.

## [0.1.2] — 2026-12-06

### Fixed

- Corrected the GitHub Project field creation flag in the authenticated
  bootstrap script so rerunning it creates the intended custom fields.

## [0.1.1] — 2026-12-06

### Added

- Authenticated GitHub bootstrap script for repository metadata, SEO topics,
  labels, milestones, Projects fields/views, issue mapping, wiki pages, and
  stacked pull request support.
- Contributor governance, branching, release, and project-management guides.
- GitHub issue/PR templates, Dependabot, CI, and tag-driven package release.

## [0.1.0] — 2026-12-06

### Added

- ChatGPT and Grok provider adapters.
- SQLite canonical persistence with migrations and import-run tracking.
- FTS5 search, browse, lifecycle filtering, and rebuild.
- Account-scoped projects and tags.
- Deterministic canonical export format 1.0 with a loss report.
- Deletion, backup/restore, and opt-in managed source retention.
- Local CLI and synthetic integration tests.
- GitHub contribution, CI, release, and project-management scaffolding.

### Validation

- 13 automated tests pass.
- Large synthetic fixture covers 200 conversations and 1,000 messages.
- Archive-level rollback, migration, backup/restore, retention, and integrity
  checks are covered.
