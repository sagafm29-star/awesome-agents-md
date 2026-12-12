# Awesome AGENTS.md [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> See how big open source projects write instructions for AI coding assistants, and borrow what works.

## What is this?

AI coding assistants like Claude Code, Codex, Cursor, Gemini CLI and Copilot can now work inside your project. To do a good job, though, they need to know things a new teammate would need to know:

- How do I install and run this?
- How do I run the tests?
- What style do you like?
- What should I never touch?

Projects answer these questions in a file called **`AGENTS.md`**, which is basically a README for AI. Claude Code reads a file with the same idea called **`CLAUDE.md`**.

**The problem:** writing one from scratch is hard, and most people don't know what to put in it.

**The fix:** copy from the best. This list collects real files from 78 well-known projects, including Python, Rust, Kubernetes, React and PyTorch. Open a few, see what you like, and use them as a starting point for your own.

## How to use this list

1. **Find your language** below.
2. **Pick a size** that fits your project:
   - 🟢 **short** (under 60 lines): a quick list of rules. A good place to start.
   - 🟡 **medium** (60 to 200 lines): setup, testing and style, all covered.
   - 🔴 **long** (over 200 lines): a full guide for big, complex projects.
3. **Open the file**, read it, and steal the good parts.

Not sure where to begin? Try [python/cpython](https://github.com/python/cpython/blob/main/AGENTS.md) (short), [temporalio/temporal](https://github.com/temporalio/temporal/blob/main/AGENTS.md) (medium) or [vercel/next.js](https://github.com/vercel/next.js/blob/canary/AGENTS.md) (long).

✅ Every link is checked automatically each week, so you won't hit dead ones.

## Contents

- [Examples by language](#examples-by-language)
- [Handy tricks](#handy-tricks)
- [Learn more](#learn-more)
- [Add a project](#add-a-project)

## Examples by language

### Python

- [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands/blob/main/AGENTS.md) - 🟡 medium, 136 lines. Talks about: General · i18n workflow · Commit messages · Repository Ownership.
- [anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python/blob/main/CLAUDE.md) - 🔴 long, 369 lines. Uses `CLAUDE.md`. Talks about: Overview · Build, test, lint · Sync and async · Platform clients.
- [apache/airflow](https://github.com/apache/airflow/blob/main/AGENTS.md) - 🔴 long, 256 lines. Talks about: Naming · Environment Setup · Commands · Repository Structure.
- [BerriAI/litellm](https://github.com/BerriAI/litellm/blob/main/AGENTS.md) - 🟡 medium, 154 lines. Talks about: Think Before Coding · Simplicity First.
- [getsentry/sentry](https://github.com/getsentry/sentry/blob/master/AGENTS.md) - 🟡 medium, 137 lines. Talks about: Command Execution Guide · Agent Skills · Feature Flags (FlagPole) · Customer Information. (Their `CLAUDE.md` just points here.)
- [gradio-app/gradio](https://github.com/gradio-app/gradio/blob/main/AGENTS.md) - 🟡 medium, 73 lines. Talks about: Repository Structure · Pull Request Rules · Code Style · Agentic Contribution Policy.
- [home-assistant/core](https://github.com/home-assistant/core/blob/master/AGENTS.md) - 🟡 medium, 77 lines. Talks about: Git Commit Guidelines · Pull Requests · Code review · Development Commands.
- [huggingface/diffusers](https://github.com/huggingface/diffusers/blob/main/.ai/AGENTS.md) - 🟡 medium, 92 lines. Uses `.ai/AGENTS.md`. Talks about: Setup · Human in the loop · Report potential issues · Code formatting.
- [huggingface/smolagents](https://github.com/huggingface/smolagents/blob/main/AGENTS.md) - 🟢 short, 13 lines.
- [huggingface/transformers](https://github.com/huggingface/transformers/blob/main/AGENTS.md) - 🟢 short, 48 lines. Talks about: Commands · Agent files · Before opening an issue or PR · Copies and modular models. (Their `CLAUDE.md` just points here.)
- [jupyterlab/jupyterlab](https://github.com/jupyterlab/jupyterlab/blob/main/AGENTS.md) - 🟡 medium, 149 lines. Talks about: Documentation and Resources · Technology Stack · Code Quality Rules · Linting.
- [langchain-ai/langchain](https://github.com/langchain-ai/langchain/blob/master/AGENTS.md) - 🔴 long, 390 lines. Talks about: Project architecture and context · Core development principles · Model profiles · CI/CD infrastructure.
- [openai/openai-agents-python](https://github.com/openai/openai-agents-python/blob/main/AGENTS.md) - 🟡 medium, 106 lines. Talks about: Authority and workflow · Mandatory skill routing · Scope and compatibility · Code Review Rules. (Their `CLAUDE.md` just points here.)
- [openai/openai-python](https://github.com/openai/openai-python/blob/main/AGENTS.md) - 🟢 short, 59 lines. Talks about: Generated SDK · Security requirements for coding agents · Python version policy · Changing the minimum Python version.
- [pandas-dev/pandas](https://github.com/pandas-dev/pandas/blob/main/AGENTS.md) - 🟢 short, 56 lines. Talks about: Interactions on GitHub · Self-review before requesting review · Required tooling · Repository map.
- [PostHog/posthog](https://github.com/PostHog/posthog/blob/master/AGENTS.md) - 🔴 long, 273 lines. Talks about: Codebase Structure · Commands · Commits and Pull Requests · Read the guide for your area first. (Their `CLAUDE.md` just points here.)
- [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai/blob/main/AGENTS.md) - 🟡 medium, 180 lines. Talks about: Filing issues for maintainers · Choosing an agent model · Pushing changes · Repository structure. (Their `CLAUDE.md` just points here.)
- [pydantic/pydantic](https://github.com/pydantic/pydantic/blob/main/AGENTS.md) - 🟢 short, 1 lines.
- [python/cpython](https://github.com/python/cpython/blob/main/AGENTS.md) - 🟢 short, 29 lines. Talks about: Opening issues.
- [pytorch/pytorch](https://github.com/pytorch/pytorch/blob/main/CLAUDE.md) - 🔴 long, 381 lines. Uses `CLAUDE.md`. Talks about: Never silence S101 with a noqa. (Their `AGENTS.md` just points here.)
- [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn/blob/main/AGENTS.md) - 🟢 short, 28 lines. Talks about: **REQUIRED: AI/Agent Disclosure** · Working on an issue · Generated Summaries.
- [vllm-project/vllm](https://github.com/vllm-project/vllm/blob/main/AGENTS.md) - 🟡 medium, 67 lines. Talks about: Design Principles · Contribution Policy (Mandatory) · Commands · Domain-Specific Guides. (Their `CLAUDE.md` just points here.)

### JavaScript & TypeScript

- [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action/blob/main/CLAUDE.md) - 🟢 short, 58 lines. Uses `CLAUDE.md`. Talks about: Commands · What This Is · How It Runs · Key Concepts.
- [calcom/cal.com](https://github.com/calcom/cal.com/blob/main/AGENTS.md) - 🔴 long, 244 lines. Talks about: Do · Don't · PR Size Guidelines · Commands. (Their `CLAUDE.md` just points here.)
- [cline/cline](https://github.com/cline/cline/blob/main/AGENTS.md) - 🟢 short, 34 lines. Talks about: Cloud Agent Instructions.
- [cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk/blob/main/AGENTS.md) - 🟡 medium, 158 lines. Talks about: Start Here · Common Commands · Repository Map · Cross-Tool Development Features. (Their `CLAUDE.md` just points here.)
- [documenso/documenso](https://github.com/documenso/documenso/blob/main/AGENTS.md) - 🟡 medium, 102 lines. Talks about: Build/Test/Lint Commands · Code Style Guidelines · Error Handling & Validation · UI & Styling.
- [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw/blob/master/CLAUDE.md) - 🟢 short, 35 lines. Uses `CLAUDE.md`. Talks about: Project Structure · Development Workflow · Development Commands · Architecture Notes.
- [facebook/react](https://github.com/facebook/react/blob/main/CLAUDE.md) - 🟢 short, 13 lines. Uses `CLAUDE.md`. Talks about: Monorepo Overview · Current Active Work.
- [mastra-ai/mastra](https://github.com/mastra-ai/mastra/blob/main/AGENTS.md) - 🟢 short, 19 lines. (Their `CLAUDE.md` just points here.)
- [microsoft/playwright](https://github.com/microsoft/playwright/blob/main/AGENTS.md) - 🟡 medium, 195 lines. Talks about: Build · Lint and type check · Test Commands · New APIs.
- [microsoft/TypeScript](https://github.com/microsoft/TypeScript/blob/main/AGENTS.md) - 🟡 medium, 163 lines. Talks about: Go Concurrency Tests · Compiler Features, Fixes, and Tests · Motivation & Guidance · Analysis.
- [n8n-io/n8n](https://github.com/n8n-io/n8n/blob/master/AGENTS.md) - 🔴 long, 546 lines. Talks about: Project Overview · General Guidelines · Agent Skills and Claude Code Plugin · Essential Commands. (Their `CLAUDE.md` just points here.)
- [prisma/prisma](https://github.com/prisma/prisma/blob/main/AGENTS.md) - 🟡 medium, 136 lines. Talks about: Start Here · Project Overview · Where skills and rules live · Golden Rules. (Their `CLAUDE.md` just points here.)
- [remix-run/react-router](https://github.com/remix-run/react-router/blob/main/AGENTS.md) - 🟡 medium, 167 lines. Talks about: Commands · Modes · Architecture · Testing.
- [sst/opencode](https://github.com/sst/opencode/blob/master/AGENTS.md) - 🔴 long, 231 lines. Talks about: Live TUI Testing · Live Desktop Diagnostics · TUI Stories · TUI Theme Tokens.
- [supabase/supabase](https://github.com/supabase/supabase/blob/master/AGENTS.md) - 🟡 medium, 72 lines. Talks about: Structure · Common Commands · CI & Generated Files · Conventions. (Their `CLAUDE.md` just points here.)
- [sveltejs/svelte](https://github.com/sveltejs/svelte/blob/main/AGENTS.md) - 🟢 short, 53 lines. Talks about: Security Policy · Quick Reference · Tests · Pull requests.
- [TanStack/query](https://github.com/TanStack/query/blob/main/AGENTS.md) - 🟡 medium, 78 lines. Talks about: Establish the problem · Choose the smallest correct change · Prove bug fixes · Assess bundle cost.
- [tldraw/tldraw](https://github.com/tldraw/tldraw/blob/main/AGENTS.md) - 🔴 long, 228 lines. Talks about: Core rules · Repo overview · Setup · Common commands. (Their `CLAUDE.md` just points here.)
- [trpc/trpc](https://github.com/trpc/trpc/blob/main/AGENTS.md) - 🟢 short, 37 lines. Talks about: Commands · Layout · Rules · Skills (read the matching one before starting).
- [twentyhq/twenty](https://github.com/twentyhq/twenty/blob/main/CLAUDE.md) - 🟡 medium, 62 lines. Uses `CLAUDE.md`. Talks about: House rules · Comment sparingly · Commands · Gotchas. (Their `AGENTS.md` just points here.)
- [vercel/ai](https://github.com/vercel/ai/blob/main/AGENTS.md) - 🔴 long, 370 lines. Talks about: Project Overview · Repository Structure · Development Setup · Development Commands.
- [vercel/next.js](https://github.com/vercel/next.js/blob/canary/AGENTS.md) - 🔴 long, 533 lines. Talks about: Codebase structure · Build Commands · Fast Local Development · Bundler Selection.
- [vitest-dev/vitest](https://github.com/vitest-dev/vitest/blob/main/AGENTS.md) - 🔴 long, 267 lines. Talks about: If you are an AI agent · Project Overview · Setup and Development · Testing.
- [withastro/astro](https://github.com/withastro/astro/blob/main/AGENTS.md) - 🟡 medium, 173 lines. Talks about: Unit Testing · Vite Dep Optimizer (`optimizeDeps`).

### Rust

- [astral-sh/ruff](https://github.com/astral-sh/ruff/blob/main/AGENTS.md) - 🔴 long, 248 lines. Talks about: Before contributing · PR conventions · Code Review Rules · Writing for human readers. (Their `CLAUDE.md` just points here.)
- [astral-sh/uv](https://github.com/astral-sh/uv/blob/main/AGENTS.md) - 🟢 short, 55 lines.
- [biomejs/biome](https://github.com/biomejs/biome/blob/main/AGENTS.md) - 🟡 medium, 87 lines. Talks about: Communication · Before Editing · Implementation Gate · Final Review.
- [block/goose](https://github.com/block/goose/blob/main/AGENTS.md) - 🟡 medium, 132 lines. Talks about: Contribution Workflow · MCP Server Directory · GitHub Communication · Setup. (Their `CLAUDE.md` just points here.)
- [denoland/deno](https://github.com/denoland/deno/blob/main/CLAUDE.md) - 🔴 long, 433 lines. Uses `CLAUDE.md`. Talks about: Table of Contents · Git workflow · High Level Overview · Quick Start.
- [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch/blob/main/AGENTS.md) - 🟢 short, 29 lines. Talks about: Reasoning.
- [nushell/nushell](https://github.com/nushell/nushell/blob/main/AGENTS.md) - 🟢 short, 24 lines. Talks about: Testing and code style rules · Issue and PR Guidelines. (Their `CLAUDE.md` just points here.)
- [rust-lang/rust](https://github.com/rust-lang/rust/blob/main/AGENTS.md) - 🔴 long, 278 lines. Talks about: LLM usage policy · Repository guidance.
- [tursodatabase/turso](https://github.com/tursodatabase/turso/blob/main/AGENTS.md) - 🟡 medium, 124 lines. Talks about: Commands · Rules · Writing code and text · Commits and pull requests. (Their `CLAUDE.md` just points here.)
- [zed-industries/zed](https://github.com/zed-industries/zed/blob/main/AGENTS.md) - 🟡 medium, 186 lines. Talks about: Context · `Window` · Entities · Concurrency.

### Go

- [charmbracelet/crush](https://github.com/charmbracelet/crush/blob/main/AGENTS.md) - 🔴 long, 249 lines. Talks about: Project Overview · Architecture · Build/Test/Lint Commands · Code Style Guidelines.
- [cli/cli](https://github.com/cli/cli/blob/master/AGENTS.md) - 🟡 medium, 105 lines. Talks about: Before preparing an external contribution · Private security disclosure · Invariants · Read before changing.
- [cockroachdb/cockroach](https://github.com/cockroachdb/cockroach/blob/master/CLAUDE.md) - 🟡 medium, 163 lines. Uses `CLAUDE.md`. Talks about: For Cockroach Labs employees · CockroachDB Development Environment · Coding Guidelines.
- [docker/compose](https://github.com/docker/compose/blob/main/AGENTS.md) - 🟡 medium, 118 lines. Talks about: Build & Test · E2E tests · Architecture map · Lint. (Their `CLAUDE.md` just points here.)
- [etcd-io/etcd](https://github.com/etcd-io/etcd/blob/main/AGENTS.md) - 🟢 short, 37 lines. Talks about: Constraints · Contributor Guidelines · Commands · Style.
- [gohugoio/hugo](https://github.com/gohugoio/hugo/blob/master/AGENTS.md) - 🟢 short, 25 lines.
- [grafana/grafana](https://github.com/grafana/grafana/blob/main/AGENTS.md) - 🟡 medium, 190 lines. Talks about: Project Overview · Principles · Code Review Rules · Comments. (Their `CLAUDE.md` just points here.)
- [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes/blob/master/AGENTS.md) - 🟢 short, 39 lines. Talks about: Communication Preferences · Constraints · Contributor Guidelines · Commands.
- [mattermost/mattermost](https://github.com/mattermost/mattermost/blob/master/AGENTS.md) - 🟡 medium, 89 lines. Talks about: Translations · Pull Requests · Filing GitHub issues · Responding to review bots (CodeRabbit, Bugbot).
- [ollama/ollama](https://github.com/ollama/ollama/blob/main/AGENTS.md) - 🟢 short, 21 lines. Talks about: Building. (Their `CLAUDE.md` just points here.)
- [prometheus/prometheus](https://github.com/prometheus/prometheus/blob/main/AGENTS.md) - 🟡 medium, 176 lines. Talks about: PR Title Format · Commits · Release Notes Block · Tests. (Their `CLAUDE.md` just points here.)
- [temporalio/temporal](https://github.com/temporalio/temporal/blob/main/AGENTS.md) - 🟢 short, 47 lines. Talks about: Project Structure · Development Commands · Code Conventions · Development Workflow.
- [traefik/traefik](https://github.com/traefik/traefik/blob/master/AGENTS.md) - 🟡 medium, 148 lines. Talks about: Core vocabulary · Where things live · Before you edit · Build, test, lint. (Their `CLAUDE.md` just points here.)

### Java & Kotlin

- [apache/kafka](https://github.com/apache/kafka/blob/master/AGENTS.md) - 🟡 medium, 160 lines. Talks about: Project overview · Repository layout (high level) · Build commands · Test commands.
- [elastic/elasticsearch](https://github.com/elastic/elasticsearch/blob/main/AGENTS.md) - 🔴 long, 201 lines. Talks about: Toolchain Snapshot · Build & Run Commands · Verification & Lint Tasks · Project Structure. (Their `CLAUDE.md` just points here.)
- [JetBrains/kotlin](https://github.com/JetBrains/kotlin/blob/main/CLAUDE.md) - 🟢 short, 18 lines. Uses `CLAUDE.md`. Talks about: Project Guidelines · Individual Preferences.
- [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot/blob/main/AGENTS.md) - 🟢 short, 53 lines. Talks about: Security-sensitive changes: stop before coding · Before opening a pull request · Writing issues and pull requests · Commits.

### C, C++ & Zig

- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md) - 🔴 long, 250 lines. Talks about: Rules · Before writing code · Code style · Before pushing.
- [neovim/neovim](https://github.com/neovim/neovim/blob/master/AGENTS.md) - 🟢 short, 7 lines. Talks about: AI Disclosure.
- [oven-sh/bun](https://github.com/oven-sh/bun/blob/main/CLAUDE.md) - 🔴 long, 248 lines. Uses `CLAUDE.md`. Talks about: Building and Running Bun · Testing · Code Architecture · JavaScript Modules (`src/js/`). (Their `AGENTS.md` just points here.)

### Ruby & PHP

- [appwrite/appwrite](https://github.com/appwrite/appwrite/blob/main/AGENTS.md) - 🔴 long, 335 lines. Talks about: Commands · Stack · Layout · Console. (Their `CLAUDE.md` just points here.)
- [rails/rails](https://github.com/rails/rails/blob/main/AGENTS.md) - 🟡 medium, 200 lines. Talks about: Architecture Overview · Testing Commands · Configuration Testing Patterns · Code Conventions.

## Handy tricks

Smart ideas we spotted while reading these files:

- **Write it once, use it everywhere.** Different AI tools look for different file names. Many projects write everything in `AGENTS.md`, then make `CLAUDE.md` a one-line pointer to it. Examples: [appwrite](https://github.com/appwrite/appwrite/blob/main/CLAUDE.md), [ollama](https://github.com/ollama/ollama/blob/main/CLAUDE.md) and [cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk/blob/main/CLAUDE.md). [Bun](https://github.com/oven-sh/bun/blob/main/CLAUDE.md) does it the other way around.
- **Short is fine.** You don't need a novel. [Kubernetes](https://github.com/kubernetes/kubernetes/blob/master/AGENTS.md) uses 39 lines and [CPython](https://github.com/python/cpython/blob/main/AGENTS.md) uses 29.
- **Set rules for AI-written code.** Some projects use the file to say how AI help must be disclosed in pull requests. See [Rust](https://github.com/rust-lang/rust/blob/main/AGENTS.md), [scikit-learn](https://github.com/scikit-learn/scikit-learn/blob/main/AGENTS.md), [Neovim](https://github.com/neovim/neovim/blob/master/AGENTS.md) and [Gradio](https://github.com/gradio-app/gradio/blob/main/AGENTS.md).
- **Split big topics into separate files.** Instead of one giant file, [tRPC](https://github.com/trpc/trpc/blob/main/AGENTS.md), [Prisma](https://github.com/prisma/prisma/blob/main/AGENTS.md) and [Sentry](https://github.com/getsentry/sentry/blob/master/AGENTS.md) point the AI to smaller guides for each area.
- **Keep it tidy in a folder.** [Diffusers](https://github.com/huggingface/diffusers/blob/main/.ai/AGENTS.md) keeps its file in a `.ai/` folder.

## Learn more

- [agents.md](https://agents.md) - The official site for the `AGENTS.md` format, with a simple example to copy ([source on GitHub](https://github.com/agentsmd/agents.md)).

## Add a project

Found a great `AGENTS.md` or `CLAUDE.md` that isn't here? Please add it! It takes about two minutes. See [CONTRIBUTING.md](CONTRIBUTING.md) for how.

If you don't want to edit files, just [open an issue](https://github.com/sagafm29-star/awesome-agents-md/issues/new/choose) with the link and we'll add it.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

This list is free for anyone to use. The linked files belong to their own projects.
