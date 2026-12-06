# Rellune

Rellune is the codename for a provider-independent archive for preserving, organizing, searching, understanding, and eventually transferring AI conversation histories.

## MVP direction

The first release focuses on importing conversation exports from ChatGPT and Grok, normalizing them into a common model, and making the archive searchable and easy to browse.

The MVP should establish a durable foundation for:

- conversation portability and user-owned exports;
- cross-provider search and filtering;
- project, tag, and source organization;
- preservation of message metadata and linked artifacts;
- future knowledge extraction and context synchronization.

## Repository layout

```text
docs/
  product/
    Product-Definition.md
  architecture/
    System-Architecture.md
    Canonical-Data-Model.md
    Interoperability-Architecture.md
    Import-Export-Architecture.md
  decisions/
    ADR-*.md
  development/
    MVP-Roadmap.md
    Stage-5-Technology-and-Runtime-Architecture.md
    Stage-6-Development-Plan.md
```

## Status

Current phase: stage 7 implementation and validation complete; durable import,
FTS5 search/browse/rebuild, organization, versioned export, deletion,
backup/restore, migration, and opt-in managed retention are implemented.

Initial providers: ChatGPT and Grok.

See [Product Definition](docs/product/Product-Definition.md) for the current scope and [Product & Engineering Handoff](docs/product-handoff.md) for the initial handoff.
See [Stage 5 — Technology and runtime architecture](docs/development/Stage-5-Technology-and-Runtime-Architecture.md)
for the selected local SQLite/FTS5 runtime and implementation boundaries.
See [Stage 6 — Development plan](docs/development/Stage-6-Development-Plan.md)
for the ordered epics, dependencies, acceptance criteria, and test plan.

Architecture documents:

- [Interoperability Architecture](docs/architecture/Interoperability-Architecture.md)
- [System Architecture](docs/architecture/System-Architecture.md)
- [Canonical Data Model](docs/architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](docs/architecture/Import-Export-Architecture.md)
- [MVP Roadmap](docs/development/MVP-Roadmap.md)
- [Architecture Decision Records](docs/decisions/)

## Stage 4 implementation

The `rellune_importer` package implements the import/normalization boundary described in
`docs/architecture/Import-Export-Architecture.md`:

- `ChatGPTAdapter` and `GrokAdapter` keep provider parsing separate from the canonical model.
- `ImportPipeline` computes an input fingerprint, assigns an import run identity, processes records incrementally, and returns actionable summaries.
- Source identifiers, source records, unknown roles/content, and mapping warnings are preserved as provenance/extensions rather than silently discarded.
- Conversation-level duplicate detection makes re-importing the same provider archive safe.
- `ImportPipeline.validate()` checks normalized relationships and message ordering.

Run the stage 4 tests from this directory with:

```text
python -m unittest discover -s tests -v
```

Run the local stage 7 harness after installing the package:

```text
python -m rellune_importer.cli --database archive.sqlite3 search "keyword"
python -m rellune_importer.cli --database archive.sqlite3 rebuild
python -m rellune_importer.cli --database archive.sqlite3 project "Launch"
python -m rellune_importer.cli --database archive.sqlite3 export export.json
python -m rellune_importer.cli --database archive.sqlite3 backup archive.backup.sqlite3
python -m rellune_importer.cli --database archive.sqlite3 restore archive.backup.sqlite3 restored.sqlite3
python -m rellune_importer.cli --database archive.sqlite3 retain sanitized-export.json
```

Fixtures in tests are sanitized and synthetic. Real exports must remain outside the repository.

Stage 7 notes: the SQLite store is authoritative; FTS5 and export files are
derived and rebuildable. Organization is account-scoped and many-to-many.
Export format `1.0` is provider-independent and includes a loss report. Delete
removes canonical rows and their search projection. Raw-source retention is
opt-in, hash-addressed, size-limited, and stored below the managed directory.
See [Stage 7 release checklist](docs/development/Stage-7-Release-Checklist.md).
