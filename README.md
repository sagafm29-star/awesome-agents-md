# Awesome AGENTS.md [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Real `AGENTS.md` and `CLAUDE.md` files from major open source projects, sorted by language, so you can see how the best maintainers brief AI coding agents.

`AGENTS.md` is an open format: a README written for coding agents. It's the predictable place to tell an agent how to build, test and contribute to a project. Codex, Claude Code (through `CLAUDE.md`), Cursor, Gemini CLI, Copilot and many other tools read these files.

Writing a good one from a blank page is hard. The fastest way to learn is to read how CPython, Rust, Kubernetes, React and PyTorch did it. Every entry below links to a real, live file, with its length and main sections so you can find the style you want.

**Every link is checked automatically each week**, so dead entries get caught.

## Contents

- [Examples by language](#examples-by-language)
- [Patterns worth copying](#patterns-worth-copying)
- [Resources](#resources)
- [Contributing](#contributing)

## Examples by language


### Python

- [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands/blob/main/AGENTS.md) - `AGENTS.md`, 136 lines. Covers: General · i18n workflow · Commit messages · Repository Ownership.
- [anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python/blob/main/CLAUDE.md) - `CLAUDE.md`, 369 lines. Covers: Overview · Build, test, lint · Sync and async · Platform clients.
- [apache/airflow](https://github.com/apache/airflow/blob/main/AGENTS.md) - `AGENTS.md`, 256 lines. Covers: Naming · Environment Setup · Commands · Repository Structure.
- [BerriAI/litellm](https://github.com/BerriAI/litellm/blob/main/AGENTS.md) - `AGENTS.md`, 154 lines. Covers: Think Before Coding · Simplicity First.
- [getsentry/sentry](https://github.com/getsentry/sentry/blob/master/AGENTS.md) - `AGENTS.md`, 137 lines. Covers: Command Execution Guide · Agent Skills · Feature Flags (FlagPole) · Customer Information. `CLAUDE.md` points to it.
- [gradio-app/gradio](https://github.com/gradio-app/gradio/blob/main/AGENTS.md) - `AGENTS.md`, 73 lines. Covers: Repository Structure · Pull Request Rules · Code Style · Agentic Contribution Policy.
- [home-assistant/core](https://github.com/home-assistant/core/blob/master/AGENTS.md) - `AGENTS.md`, 77 lines. Covers: Git Commit Guidelines · Pull Requests · Code review · Development Commands.
- [huggingface/diffusers](https://github.com/huggingface/diffusers/blob/main/.ai/AGENTS.md) - `.ai/AGENTS.md`, 92 lines. Covers: Setup · Human in the loop · Report potential issues · Code formatting.
- [huggingface/smolagents](https://github.com/huggingface/smolagents/blob/main/AGENTS.md) - `AGENTS.md`, 13 lines. Covers: one section, no subheadings.
- [huggingface/transformers](https://github.com/huggingface/transformers/blob/main/AGENTS.md) - `AGENTS.md`, 48 lines. Covers: Commands · Agent files · Before opening an issue or PR · Copies and modular models. `CLAUDE.md` points to it.
- [jupyterlab/jupyterlab](https://github.com/jupyterlab/jupyterlab/blob/main/AGENTS.md) - `AGENTS.md`, 149 lines. Covers: Documentation and Resources · Technology Stack · Code Quality Rules · Linting.
- [langchain-ai/langchain](https://github.com/langchain-ai/langchain/blob/master/AGENTS.md) - `AGENTS.md`, 390 lines. Covers: Project architecture and context · Core development principles · Model profiles · CI/CD infrastructure.
- [openai/openai-agents-python](https://github.com/openai/openai-agents-python/blob/main/AGENTS.md) - `AGENTS.md`, 106 lines. Covers: Authority and workflow · Mandatory skill routing · Scope and compatibility · Code Review Rules. `CLAUDE.md` points to it.
- [openai/openai-python](https://github.com/openai/openai-python/blob/main/AGENTS.md) - `AGENTS.md`, 59 lines. Covers: Generated SDK · Security requirements for coding agents · Python version policy · Changing the minimum Python version.
- [pandas-dev/pandas](https://github.com/pandas-dev/pandas/blob/main/AGENTS.md) - `AGENTS.md`, 56 lines. Covers: Interactions on GitHub · Self-review before requesting review · Required tooling · Repository map.
- [PostHog/posthog](https://github.com/PostHog/posthog/blob/master/AGENTS.md) - `AGENTS.md`, 273 lines. Covers: Codebase Structure · Commands · Commits and Pull Requests · Read the guide for your area first. `CLAUDE.md` points to it.
- [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai/blob/main/AGENTS.md) - `AGENTS.md`, 180 lines. Covers: Filing issues for maintainers · Choosing an agent model · Pushing changes · Repository structure. `CLAUDE.md` points to it.
- [pydantic/pydantic](https://github.com/pydantic/pydantic/blob/main/AGENTS.md) - `AGENTS.md`, 1 lines. Covers: one section, no subheadings.
- [python/cpython](https://github.com/python/cpython/blob/main/AGENTS.md) - `AGENTS.md`, 29 lines. Covers: Opening issues.
- [pytorch/pytorch](https://github.com/pytorch/pytorch/blob/main/CLAUDE.md) - `CLAUDE.md`, 381 lines. Covers: Never silence S101 with a noqa. `AGENTS.md` points to it.
- [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn/blob/main/AGENTS.md) - `AGENTS.md`, 28 lines. Covers: **REQUIRED: AI/Agent Disclosure** · Working on an issue · Generated Summaries.
- [vllm-project/vllm](https://github.com/vllm-project/vllm/blob/main/AGENTS.md) - `AGENTS.md`, 67 lines. Covers: Design Principles · Contribution Policy (Mandatory) · Commands · Domain-Specific Guides. `CLAUDE.md` points to it.

### JavaScript & TypeScript

- [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action/blob/main/CLAUDE.md) - `CLAUDE.md`, 58 lines. Covers: Commands · What This Is · How It Runs · Key Concepts.
- [calcom/cal.com](https://github.com/calcom/cal.com/blob/main/AGENTS.md) - `AGENTS.md`, 244 lines. Covers: Do · Don't · PR Size Guidelines · Commands. `CLAUDE.md` points to it.
- [cline/cline](https://github.com/cline/cline/blob/main/AGENTS.md) - `AGENTS.md`, 34 lines. Covers: Cloud Agent Instructions.
- [cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk/blob/main/AGENTS.md) - `AGENTS.md`, 158 lines. Covers: Start Here · Common Commands · Repository Map · Cross-Tool Development Features. `CLAUDE.md` points to it.
- [documenso/documenso](https://github.com/documenso/documenso/blob/main/AGENTS.md) - `AGENTS.md`, 102 lines. Covers: Build/Test/Lint Commands · Code Style Guidelines · Error Handling & Validation · UI & Styling.
- [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw/blob/master/CLAUDE.md) - `CLAUDE.md`, 35 lines. Covers: Project Structure · Development Workflow · Development Commands · Architecture Notes.
- [facebook/react](https://github.com/facebook/react/blob/main/CLAUDE.md) - `CLAUDE.md`, 13 lines. Covers: Monorepo Overview · Current Active Work.
- [mastra-ai/mastra](https://github.com/mastra-ai/mastra/blob/main/AGENTS.md) - `AGENTS.md`, 19 lines. Covers: one section, no subheadings. `CLAUDE.md` points to it.
- [microsoft/playwright](https://github.com/microsoft/playwright/blob/main/AGENTS.md) - `AGENTS.md`, 195 lines. Covers: Build · Lint and type check · Test Commands · New APIs.
- [microsoft/TypeScript](https://github.com/microsoft/TypeScript/blob/main/AGENTS.md) - `AGENTS.md`, 163 lines. Covers: Go Concurrency Tests · Compiler Features, Fixes, and Tests · Motivation & Guidance · Analysis.
- [n8n-io/n8n](https://github.com/n8n-io/n8n/blob/master/AGENTS.md) - `AGENTS.md`, 546 lines. Covers: Project Overview · General Guidelines · Agent Skills and Claude Code Plugin · Essential Commands. `CLAUDE.md` points to it.
- [prisma/prisma](https://github.com/prisma/prisma/blob/main/AGENTS.md) - `AGENTS.md`, 136 lines. Covers: Start Here · Project Overview · Where skills and rules live · Golden Rules. `CLAUDE.md` points to it.
- [remix-run/react-router](https://github.com/remix-run/react-router/blob/main/AGENTS.md) - `AGENTS.md`, 167 lines. Covers: Commands · Modes · Architecture · Testing.
- [sst/opencode](https://github.com/sst/opencode/blob/master/AGENTS.md) - `AGENTS.md`, 231 lines. Covers: Live TUI Testing · Live Desktop Diagnostics · TUI Stories · TUI Theme Tokens.
- [supabase/supabase](https://github.com/supabase/supabase/blob/master/AGENTS.md) - `AGENTS.md`, 72 lines. Covers: Structure · Common Commands · CI & Generated Files · Conventions. `CLAUDE.md` points to it.
- [sveltejs/svelte](https://github.com/sveltejs/svelte/blob/main/AGENTS.md) - `AGENTS.md`, 53 lines. Covers: Security Policy · Quick Reference · Tests · Pull requests.
- [TanStack/query](https://github.com/TanStack/query/blob/main/AGENTS.md) - `AGENTS.md`, 78 lines. Covers: Establish the problem · Choose the smallest correct change · Prove bug fixes · Assess bundle cost.
- [tldraw/tldraw](https://github.com/tldraw/tldraw/blob/main/AGENTS.md) - `AGENTS.md`, 228 lines. Covers: Core rules · Repo overview · Setup · Common commands. `CLAUDE.md` points to it.
- [trpc/trpc](https://github.com/trpc/trpc/blob/main/AGENTS.md) - `AGENTS.md`, 37 lines. Covers: Commands · Layout · Rules · Skills (read the matching one before starting).
- [twentyhq/twenty](https://github.com/twentyhq/twenty/blob/main/CLAUDE.md) - `CLAUDE.md`, 62 lines. Covers: House rules · Comment sparingly · Commands · Gotchas. `AGENTS.md` points to it.
- [vercel/ai](https://github.com/vercel/ai/blob/main/AGENTS.md) - `AGENTS.md`, 370 lines. Covers: Project Overview · Repository Structure · Development Setup · Development Commands.
- [vercel/next.js](https://github.com/vercel/next.js/blob/canary/AGENTS.md) - `AGENTS.md`, 533 lines. Covers: Codebase structure · Build Commands · Fast Local Development · Bundler Selection.
- [vitest-dev/vitest](https://github.com/vitest-dev/vitest/blob/main/AGENTS.md) - `AGENTS.md`, 267 lines. Covers: If you are an AI agent · Project Overview · Setup and Development · Testing.
- [withastro/astro](https://github.com/withastro/astro/blob/main/AGENTS.md) - `AGENTS.md`, 173 lines. Covers: Unit Testing · Vite Dep Optimizer (`optimizeDeps`).

### Rust

- [astral-sh/ruff](https://github.com/astral-sh/ruff/blob/main/AGENTS.md) - `AGENTS.md`, 248 lines. Covers: Before contributing · PR conventions · Code Review Rules · Writing for human readers. `CLAUDE.md` points to it.
- [astral-sh/uv](https://github.com/astral-sh/uv/blob/main/AGENTS.md) - `AGENTS.md`, 55 lines. Covers: one section, no subheadings.
- [biomejs/biome](https://github.com/biomejs/biome/blob/main/AGENTS.md) - `AGENTS.md`, 87 lines. Covers: Communication · Before Editing · Implementation Gate · Final Review.
- [block/goose](https://github.com/block/goose/blob/main/AGENTS.md) - `AGENTS.md`, 132 lines. Covers: Contribution Workflow · MCP Server Directory · GitHub Communication · Setup. `CLAUDE.md` points to it.
- [denoland/deno](https://github.com/denoland/deno/blob/main/CLAUDE.md) - `CLAUDE.md`, 433 lines. Covers: Table of Contents · Git workflow · High Level Overview · Quick Start.
- [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch/blob/main/AGENTS.md) - `AGENTS.md`, 29 lines. Covers: Reasoning.
- [nushell/nushell](https://github.com/nushell/nushell/blob/main/AGENTS.md) - `AGENTS.md`, 24 lines. Covers: Testing and code style rules · Issue and PR Guidelines. `CLAUDE.md` points to it.
- [rust-lang/rust](https://github.com/rust-lang/rust/blob/main/AGENTS.md) - `AGENTS.md`, 278 lines. Covers: LLM usage policy · Repository guidance.
- [tursodatabase/turso](https://github.com/tursodatabase/turso/blob/main/AGENTS.md) - `AGENTS.md`, 124 lines. Covers: Commands · Rules · Writing code and text · Commits and pull requests. `CLAUDE.md` points to it.
- [zed-industries/zed](https://github.com/zed-industries/zed/blob/main/AGENTS.md) - `AGENTS.md`, 186 lines. Covers: Context · `Window` · Entities · Concurrency.

### Go

- [charmbracelet/crush](https://github.com/charmbracelet/crush/blob/main/AGENTS.md) - `AGENTS.md`, 249 lines. Covers: Project Overview · Architecture · Build/Test/Lint Commands · Code Style Guidelines.
- [cli/cli](https://github.com/cli/cli/blob/master/AGENTS.md) - `AGENTS.md`, 105 lines. Covers: Before preparing an external contribution · Private security disclosure · Invariants · Read before changing.
- [cockroachdb/cockroach](https://github.com/cockroachdb/cockroach/blob/master/CLAUDE.md) - `CLAUDE.md`, 163 lines. Covers: For Cockroach Labs employees · CockroachDB Development Environment · Coding Guidelines.
- [docker/compose](https://github.com/docker/compose/blob/main/AGENTS.md) - `AGENTS.md`, 118 lines. Covers: Build & Test · E2E tests · Architecture map · Lint. `CLAUDE.md` points to it.
- [etcd-io/etcd](https://github.com/etcd-io/etcd/blob/main/AGENTS.md) - `AGENTS.md`, 37 lines. Covers: Constraints · Contributor Guidelines · Commands · Style.
- [gohugoio/hugo](https://github.com/gohugoio/hugo/blob/master/AGENTS.md) - `AGENTS.md`, 25 lines. Covers: one section, no subheadings.
- [grafana/grafana](https://github.com/grafana/grafana/blob/main/AGENTS.md) - `AGENTS.md`, 190 lines. Covers: Project Overview · Principles · Code Review Rules · Comments. `CLAUDE.md` points to it.
- [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes/blob/master/AGENTS.md) - `AGENTS.md`, 39 lines. Covers: Communication Preferences · Constraints · Contributor Guidelines · Commands.
- [mattermost/mattermost](https://github.com/mattermost/mattermost/blob/master/AGENTS.md) - `AGENTS.md`, 89 lines. Covers: Translations · Pull Requests · Filing GitHub issues · Responding to review bots (CodeRabbit, Bugbot).
- [ollama/ollama](https://github.com/ollama/ollama/blob/main/AGENTS.md) - `AGENTS.md`, 21 lines. Covers: Building. `CLAUDE.md` points to it.
- [prometheus/prometheus](https://github.com/prometheus/prometheus/blob/main/AGENTS.md) - `AGENTS.md`, 176 lines. Covers: PR Title Format · Commits · Release Notes Block · Tests. `CLAUDE.md` points to it.
- [temporalio/temporal](https://github.com/temporalio/temporal/blob/main/AGENTS.md) - `AGENTS.md`, 47 lines. Covers: Project Structure · Development Commands · Code Conventions · Development Workflow.
- [traefik/traefik](https://github.com/traefik/traefik/blob/master/AGENTS.md) - `AGENTS.md`, 148 lines. Covers: Core vocabulary · Where things live · Before you edit · Build, test, lint. `CLAUDE.md` points to it.

### Java & Kotlin

- [apache/kafka](https://github.com/apache/kafka/blob/master/AGENTS.md) - `AGENTS.md`, 160 lines. Covers: Project overview · Repository layout (high level) · Build commands · Test commands.
- [elastic/elasticsearch](https://github.com/elastic/elasticsearch/blob/main/AGENTS.md) - `AGENTS.md`, 201 lines. Covers: Toolchain Snapshot · Build & Run Commands · Verification & Lint Tasks · Project Structure. `CLAUDE.md` points to it.
- [JetBrains/kotlin](https://github.com/JetBrains/kotlin/blob/main/CLAUDE.md) - `CLAUDE.md`, 18 lines. Covers: Project Guidelines · Individual Preferences.
- [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot/blob/main/AGENTS.md) - `AGENTS.md`, 53 lines. Covers: Security-sensitive changes: stop before coding · Before opening a pull request · Writing issues and pull requests · Commits.

### C, C++ & Zig

- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md) - `AGENTS.md`, 250 lines. Covers: Rules · Before writing code · Code style · Before pushing.
- [neovim/neovim](https://github.com/neovim/neovim/blob/master/AGENTS.md) - `AGENTS.md`, 7 lines. Covers: AI Disclosure.
- [oven-sh/bun](https://github.com/oven-sh/bun/blob/main/CLAUDE.md) - `CLAUDE.md`, 248 lines. Covers: Building and Running Bun · Testing · Code Architecture · JavaScript Modules (`src/js/`). `AGENTS.md` points to it.

### Ruby & PHP

- [appwrite/appwrite](https://github.com/appwrite/appwrite/blob/main/AGENTS.md) - `AGENTS.md`, 335 lines. Covers: Commands · Stack · Layout · Console. `CLAUDE.md` points to it.
- [rails/rails](https://github.com/rails/rails/blob/main/AGENTS.md) - `AGENTS.md`, 200 lines. Covers: Architecture Overview · Testing Commands · Configuration Testing Patterns · Code Conventions.

## Patterns worth copying

Patterns that show up again and again in the files above:

- **One source of truth for many tools.** Many projects keep the real instructions in `AGENTS.md` and make `CLAUDE.md` a symlink or a one-line pointer. Examples: [appwrite/appwrite](https://github.com/appwrite/appwrite/blob/main/CLAUDE.md) (`@AGENTS.md` import), [ollama/ollama](https://github.com/ollama/ollama/blob/main/CLAUDE.md) (plain-text pointer) and [cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk/blob/main/CLAUDE.md). [oven-sh/bun](https://github.com/oven-sh/bun/blob/main/CLAUDE.md) does the reverse: `AGENTS.md` points to `CLAUDE.md`.
- **Keep it in a dedicated folder.** [huggingface/diffusers](https://github.com/huggingface/diffusers/blob/main/.ai/AGENTS.md) keeps its file in `.ai/` and links to it from the root.
- **AI contribution policies.** Some projects use the file to set rules for AI-assisted pull requests, such as disclosure requirements: [rust-lang/rust](https://github.com/rust-lang/rust/blob/main/AGENTS.md) (LLM usage policy), [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn/blob/main/AGENTS.md) (required disclosure), [neovim/neovim](https://github.com/neovim/neovim/blob/master/AGENTS.md) (AI disclosure) and [gradio-app/gradio](https://github.com/gradio-app/gradio/blob/main/AGENTS.md) (agentic contribution policy).
- **Short and focused works too.** Small files like [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes/blob/master/AGENTS.md) (39 lines) and [python/cpython](https://github.com/python/cpython/blob/main/AGENTS.md) (29 lines) show you don't need hundreds of lines.
- **Deep reference manuals.** Others, like [vercel/next.js](https://github.com/vercel/next.js/blob/canary/AGENTS.md) and [n8n-io/n8n](https://github.com/n8n-io/n8n/blob/master/AGENTS.md), are full onboarding guides with commands, architecture and testing workflows.
- **Point the agent to skills.** Files such as [trpc/trpc](https://github.com/trpc/trpc/blob/main/AGENTS.md), [prisma/prisma](https://github.com/prisma/prisma/blob/main/AGENTS.md) and [getsentry/sentry](https://github.com/getsentry/sentry/blob/master/AGENTS.md) send the agent to topic-specific skill files instead of putting everything in one place.

## Resources

- [agents.md](https://agents.md) - Official home of the format, with the spec and a minimal example ([source](https://github.com/agentsmd/agents.md)).

## Contributing

Know a well-known project with a good `AGENTS.md` or `CLAUDE.md`? Please add it! Read [CONTRIBUTING.md](CONTRIBUTING.md). It takes about two minutes.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright to this list. The linked files belong to their respective projects.
