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
```

## Status

Current phase: stage 4 (import and normalization) implemented as a local Python package.

Initial providers: ChatGPT and Grok.

See [Product Definition](docs/product/Product-Definition.md) for the current scope and [Product & Engineering Handoff](docs/product-handoff.md) for the initial handoff.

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

Fixtures in tests are sanitized and synthetic. Real exports must remain outside the repository.
