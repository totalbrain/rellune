# Stacked pull request workflow

Rellune uses ordinary feature branches and pull requests by default. For
parallel work that must land in dependency order, contributors may use GitHub's
official `gh stack` extension.

```bash
gh extension install github/gh-stack
gh stack create feature/api-contract --base develop
gh stack create feature/api-tests --base feature/api-contract
gh stack submit
```

Keep each stack small and independently reviewable. The bottom pull request
should target `develop`; later pull requests target the immediately previous
branch. Do not stack directly on `main`, `alpha`, or `beta`. Rebase or update
the stack after a lower pull request merges, then retarget the remaining pull
requests if required.

Stacked pull requests are an optional contributor workflow; the branch policy
and CI checks in [DEVELOPMENT-LIFECYCLE](DEVELOPMENT-LIFECYCLE.md) remain the
source of truth.
