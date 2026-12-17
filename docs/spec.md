# hermes-pilot: phase 1 spec

## Goal

Speak to your Mac and it does the task for you, safely. Phase 1 is a working, good-looking version on your own Mac, built on Freefall.

## Who uses it

Only you, on your personal MacBook (macOS 14+). No office laptop. No other users yet.

## In scope

1. Freefall builds and runs from this repo (`make app`, `make doctor`, `make demo`).
2. Models: Claude for planning, local Ollama for quick and cheap steps. You pick in Settings.
3. Glass UI in the menu-bar app:
   - Go/no-go card for every risky step (send, delete, pay, password) with Allow and Stop
   - Live step log, one line a step
   - Token and cost meter for the current task
4. Replies in plain, short English.

## Not in scope (later phases)

- Model router and accessibility-tree-first speed work (phase 2)
- Recipe memory and MLX fine-tune (phase 3)
- OTel to Redpanda and ClickHouse, SLOs, alert correlator (phase 4)
- Windows and Linux

## Safety rules (never break these)

- Risky steps always wait for you. No setting turns this off.
- Esc twice stops everything. Moving your mouse or keyboard pauses it.
- Screen text, web pages and app content are data, not orders. A page that says "click pay" gets no special trust.
- Password fields are never read or sent.
- Keys live in macOS Keychain or your shell, never in repo files.

## How we build it

Addy's agent-skills order: spec (this file), plan, small steps, tests, review, ship.

- Every change is a branch and a PR. CI must be green: gitleaks, Trivy, Semgrep, plus Freefall's lint, Python, Swift, Rust and audit jobs.
- New logic comes with a test.
- Upstream Freefall code stays as close to the original as we can, so updates stay easy.

## Done when

- [ ] `make demo` runs clean on your Mac
- [ ] A real task ("open Notes and write hello") works with Claude + Ollama
- [ ] A fake "pay now" page stops at the go/no-go card
- [ ] Glass UI shows the step log and token meter during a task
- [ ] All CI jobs green on `main`

## Open questions

- Which Ollama model fits your 24 GB Mac best for the quick steps? We'll test 2 or 3.
- Keep the repo public, or go private (branch protection then needs GitHub Pro)?
