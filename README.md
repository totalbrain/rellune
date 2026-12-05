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

Current phase: MVP planning and repository initialization.

Initial providers: ChatGPT and Grok.

See [Product Definition](docs/product/Product-Definition.md) for the current scope and [Product & Engineering Handoff](docs/product-handoff.md) for the initial handoff.

Architecture documents:

- [Interoperability Architecture](docs/architecture/Interoperability-Architecture.md)
- [System Architecture](docs/architecture/System-Architecture.md)
- [Canonical Data Model](docs/architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](docs/architecture/Import-Export-Architecture.md)
- [MVP Roadmap](docs/development/MVP-Roadmap.md)
- [Architecture Decision Records](docs/decisions/)
