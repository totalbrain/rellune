# Development lifecycle

## Branching

| Branch | Purpose | Stability |
|---|---|---|
| `main` | Published alpha/validated releases; stable only after the MVP gate | Alpha until validated |
| `develop` | Integration branch for the next release | Development |
| `alpha` | Early experimental preview from `develop` | Unstable |
| `beta` | Feature-frozen candidate after real-export validation | Candidate |

Short-lived work branches use `feature/`, `fix/`, `docs/`, `test/`, or
`chore/` prefixes and merge through pull requests. Direct pushes to `main`,
`develop`, `alpha`, and `beta` should be disabled in repository settings.
For dependent work, see the optional [stacked pull request workflow](STACKED-PR-WORKFLOW.md).

## Versioning

Rellune follows Semantic Versioning:

- `MAJOR`: incompatible archive/API or canonical-schema changes.
- `MINOR`: backward-compatible MVP/V1 capabilities.
- `PATCH`: backward-compatible fixes, docs, and hardening.
- Pre-releases use `-alpha.N` and `-beta.N` suffixes.

Every release requires a changelog entry, a Git tag, passing CI, and release
notes. The canonical archive format and schema versions are independent and
must be called out separately.

## Release flow

1. Merge completed work into `develop`.
2. Cut `alpha` for exploratory validation.
3. Freeze features and merge the release candidate into `beta`.
4. Run the full release checklist and backup/restore checks.
5. Merge `beta` into `main`, update `CHANGELOG.md`, and tag `vX.Y.Z`.
6. GitHub Actions builds the package and publishes a GitHub Release artifact.

## Definition of done

A task is complete only when code, tests, documentation, privacy impact,
migration impact, and issue/roadmap status are updated together.
