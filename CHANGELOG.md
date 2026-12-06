# Changelog

All notable changes to Rellune are documented here. Releases follow
[Semantic Versioning](https://semver.org/).

## [0.1.3] — 2026-12-06

### Added

- SEO and AI-search-friendly documentation guidance.
- Accessible visual placeholders with descriptive SVG titles, descriptions,
  Markdown alt text, and replacement instructions.
- Wiki placeholder assets for architecture, canonical model, Project workflow,
  and import/search flow.
- Final branch synchronization and documentation audit.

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
