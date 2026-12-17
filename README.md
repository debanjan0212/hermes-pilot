# hermes-pilot

A voice agent for your Mac. You speak, it clicks, types and scrolls for you.
Every risky step (send, delete, pay, password) waits for your go.

Built on a fork of [Freefall](https://github.com/walidboulanouar/freefall) (MIT).
Plan board: https://claude.ai/artifact/JfAsuCKpQE5dSTTAqASdx9

## Status

Freefall imported as-is from upstream commit `301ada2` (17 Dec 2026). Our changes go on top.
Freefall's own docs: [docs/upstream/FREEFALL-README.md](docs/upstream/FREEFALL-README.md).
License: MIT, kept as upstream wrote it in [LICENSE](LICENSE).

## Run it on your Mac

```bash
make app      # build the brain and Freefall.app
make doctor   # check permissions, keys and models
make demo     # safe dry run, no key needed
```

Keys go in your shell or macOS Keychain, never in files in this repo.

## Prerequisites

- macOS 14 or later, on a personal Mac (never an office laptop)
- Python 3.12+, Git
- `pip install pre-commit`

## Setup

```bash
git clone https://github.com/debanjan0212/hermes-pilot
cd hermes-pilot
pre-commit install
```

## Every change

1. Make a branch from `main`
2. Commit. Pre-commit runs gitleaks and basic checks
3. Open a PR. CI runs gitleaks, Trivy, Semgrep and Freefall's own gate (lint, Python, Swift, Rust, audit)
4. Merge only when CI is green

## Phases

1. Fork and look: Freefall fork, glass UI, go/no-go, Claude + local Ollama
2. Fast: accessibility tree first, model router, MCP for apps
3. Remembers: recipe skills, run logs, small MLX fine-tune
4. Watched: OTel to Redpanda and ClickHouse, SLOs, alert correlator
