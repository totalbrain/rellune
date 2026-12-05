# Stage 4 — Import and normalization implementation

**Status:** Implemented baseline

This stage implements the import boundary from the roadmap while keeping persistence,
search, and UI for later stages.

## Delivered behavior

- Separate `ChatGPTAdapter` and `GrokAdapter` contracts.
- ChatGPT mapping/tree exports and list-shaped message exports are accepted.
- Grok exports can be a list or an object containing `conversations`.
- Roles are normalized to the canonical values; unknown provider roles remain in
  `source_role` and produce a warning.
- Text and structured text parts become ordered canonical content parts. Unsupported
  content remains an `unknown` part instead of being silently dropped.
- Source identifiers, source paths, timestamps, provider fields, mapping warnings,
  and an input SHA-256 fingerprint are retained in the in-memory import result.
- Conversation duplicate detection uses provider + account + source ID, with a
  deterministic source-record fallback when a source ID is absent.
- Archive-level shape errors fail safely; record-level anomalies are reported in the
  import summary where possible.
- `validate()` checks local identity uniqueness, relationship integrity, and message
  ordering.

## Deliberate boundaries

The implementation does not read real personal exports or commit fixtures containing
user data. The tests use synthetic sanitized records. Raw-source retention, durable
import-run persistence, database mapping, and search indexing remain stage 5 concerns;
the current source payload is available only in the in-memory canonical extension so
the preservation behavior can be validated first.

## Run

```text
python -m unittest discover -s tests -v
```

