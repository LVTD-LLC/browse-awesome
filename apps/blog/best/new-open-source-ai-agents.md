---
title: "New open-source AI agents of 2026"
seo_title: New Open-Source AI Agents of 2026 — Updated Monthly
description: >-
  Open-source AI agent repositories created in 2026 that are still gaining stars
  or shipping heavily, with what each one does, how to try it, and the license
  and maturity caveats to check. Refreshed monthly from Browse Awesome snapshots.
meta_description: New open-source AI agent tools of 2026 that keep growing, including agent harnesses, agent search and connector gateways. Refreshed monthly.
edition: November 2026
published_at: 2026-12-06T11:00:00+03:00
updated_at: 2026-12-06T18:00:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - AI agents
tags:
  - New repositories
  - Agent harnesses
  - Open-source AI agents
keywords:
  - new AI agents
  - new open source AI agent tools 2026
  - open source agent harness
  - MCP server for AI agents
  - new GitHub repos
featured_repositories:
  - xerj-org/xerj
  - openai/codex-security
  - EverMind-AI/Raven
  - langchain-ai/openwiki
  - kirodotdev/KiroCrew
  - busabase/busabase
  - truefoundry/trueforge
  - oomol-lab/open-connector
  - strukto-ai/mirage
faq:
  - question: What new open-source AI agent tools launched in 2026?
    answer: >-
      Among repositories created between May and July 2026 on the agent lists Browse Awesome
      tracks, the ones still growing in the November 2026 edition were xerj-org/xerj (a local search engine and
      MCP server for agents), openai/codex-security, EverMind-AI/Raven, langchain-ai/openwiki,
      kirodotdev/KiroCrew, busabase/busabase, truefoundry/trueforge, oomol-lab/open-connector
      and strukto-ai/mirage.
  - question: What is an open-source agent harness?
    answer: >-
      A harness is the runtime that turns a model into a working agent: the tool loop, MCP tools,
      skills, sandboxing, approvals and context management. truefoundry/trueforge and
      EverMind-AI/Raven are two new open-source harnesses on this page; Raven also orchestrates
      other coding agents.
  - question: How do I let an AI agent use Gmail, Slack or GitHub without giving it my credentials?
    answer: >-
      oomol-lab/open-connector is a self-hostable gateway that stores the API keys and OAuth
      tokens and exposes actions to agents through MCP, a CLI, an SDK or HTTP, with scopes and
      redacted logs. Check its modified Apache license if you plan to offer it as a hosted
      service.
---

**Short answer:** the breakout new AI agent repository of 2026 is [xerj](#xerj-orgxerj-a-local-search-engine-for-coding-agents), a local search engine and MCP server for coding agents created on June 30 that passed 23,000 stars by December 1. In the latest edition (November 2026 data), most of the other newcomers still growing are **infrastructure for agents**: harnesses, connector gateways, documentation generators, and a virtual terminal.

Most repositories created in a given month don't survive the next one. Every project here was created between May and July 2026, and each was still gaining at least 100 stars or shipping at least 200 commits per 30 days in the latest window (November 2026 data). We read each README, license and release page to explain what they do and what to check before using them. This is part of our [best open-source AI agents](/best/open-source-ai-agents/) guides.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI agents report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Left out:** Human-Agent-Society/reef, the only tracked agent repository created in August or later to clear our activity bar, isn't ranked because its star count fell from 7,746 to 7,563.
- **License check:** oomol-lab/open-connector releases after v1.9.4 use a modified Apache-2.0 license that requires a commercial agreement for hosted connector services, and xerj's Query-1 model ships only in proprietary release binaries.

| Repository | Created | Stars (end) | Gained per 30 days |
| --- | --- | --- | --- |
| [xerj-org/xerj](https://github.com/xerj-org/xerj) | Jun 30, 2026 | 23,014 | +5,056 |
| [openai/codex-security](https://github.com/openai/codex-security) | Jul 13, 2026 | 14,543 | +2,461 |
| [EverMind-AI/Raven](https://github.com/EverMind-AI/Raven) | May 21, 2026 | 6,317 | +657 |
| [langchain-ai/openwiki](https://github.com/langchain-ai/openwiki) | Jun 22, 2026 | 18,194 | +549 |
| [kirodotdev/KiroCrew](https://github.com/kirodotdev/KiroCrew) | Jul 16, 2026 | 5,044 | +473 |
| [busabase/busabase](https://github.com/busabase/busabase) | Jun 23, 2026 | 932 | +300 |
| [truefoundry/trueforge](https://github.com/truefoundry/trueforge) | Jul 23, 2026 | 6,653 | +256 |
| [oomol-lab/open-connector](https://github.com/oomol-lab/open-connector) | Jun 29, 2026 | 6,321 | +200 |
| [strukto-ai/mirage](https://github.com/strukto-ai/mirage) | May 6, 2026 | 3,931 | +186 |

## The breakouts

### xerj-org/xerj: a local search engine for coding agents

**Best for:** letting coding agents search code and reference material instead of reading files one at a time · **Language:** Rust · **License:** Apache-2.0 for the engine · **Latest release:** v1.0.0-rc.105 (Nov 23, 2026)

xerj grew 28% in November alone. It's a single binary that indexes code, docs, logs, JSONL, CSV and PDFs for full-text (BM25), vector and hybrid search behind an Elasticsearch-compatible API. `xerj init` registers it with Claude Code or Cursor as an MCP server plus a skill, and any MCP client can use it. Its "reference coding" workflow clones and indexes related open-source repositories so the agent can reuse existing solutions, and `xerj gain` reports the tokens it saved. The README claims a controlled study with 2.7 times fewer agent output tokens at the same solve rate.

**Install:** `curl -fsSL https://xerj.org/get | sh`, start the node, then `xerj init` and `xerj autoindex ~/my-project`

**Worth knowing:** it's still a 1.0 release candidate, and rc.101 changed the data format. Its Query-1 question-answering model ships only in proprietary release binaries. The `--insecure` flag shown in quick starts disables TLS and authentication, so keep it to single-user local use.

### openai/codex-security: OpenAI's code security scanner

**Best for:** AI-assisted vulnerability scanning, validation and patching · **Language:** TypeScript · **License:** Apache-2.0 · **Latest release:** npm-v0.12.1 (Dec 3, 2026)

OpenAI's `cs` CLI and TypeScript SDK scan a repository, selected paths or a Git diff, validate candidate findings, and generate or verify patches. Each scan writes a Markdown report and a threat model, and findings export as SARIF, JSON or CSV or go straight to Linear, Jira or GitHub. It also runs as a plugin in Codex sessions and as a GitHub Action; the example workflow sets a $5 cost limit per scan. It grew 22% at a 30-day pace and added about 630 commits.

**Install:** `npm install --global @openai/codex-security && cs login && cs scan .`

**Worth knowing:** scans use paid model credits, and it's pre-1.0 with specific Node.js and Python version requirements. Besides OpenAI, it supports Amazon Bedrock, OpenRouter and Fireworks AI.

### langchain-ai/openwiki: an auto-maintained wiki for your codebase

**Best for:** teams that want agent-readable documentation that stays current · **Language:** TypeScript · **License:** MIT · **Latest release:** v0.9.0 (Nov 5, 2026)

From LangChain. OpenWiki installs into your existing coding agent (Claude Code, Codex, Cursor, OpenCode, Copilot CLI, Kiro and others) and reuses its model session to research the repository and write a linked Markdown wiki into an `openwiki/` folder. It tracks which source code backs each statement, so later runs only update what changed, and agents read the wiki through local MCP tools that make no model calls. CI templates open documentation PRs on a schedule. It's already above 18,000 stars, though its November pace (+3%) was calmer than xerj's.

**Install:** `npm install -g openwiki`, then `openwiki integrations install claude`

**Worth knowing:** pre-1.0, needs Node.js 22.22+, and the graph visualizer loads libraries from a public CDN.

## New agent harnesses

### EverMind-AI/Raven: "the harness of harnesses"

**Best for:** orchestrating built-in and third-party agents on long, multi-step projects · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.2.9 (Dec 1, 2026)

Raven is a host agent that breaks a task into a graph of subtasks and assigns them to its four built-in agents (Research, Code, Design and Oncall) or to third-party coding agents, with presets for 17 of them over ACP, CLI or OpenAI-compatible APIs. A web UI shows a task board and a waterfall view of multi-agent runs. An experimental self-improvement loop proposes and benchmarks changes to its own harness.

**Install:** `curl -fsSL https://raven.evermind.ai/install.sh | bash`, or Docker Compose

**Worth knowing:** it's at v0.2.x, the self-improvement feature is experimental and repository-only, and its benchmark results come from the vendor's own report.

### truefoundry/trueforge: an open-source agent harness with a UI and API

**Best for:** teams building and hosting their own agents with a ready-made chat UI and API · **Language:** TypeScript · **License:** MIT

TrueForge runs the agent loop for you: model calls, MCP tools, skills, sandboxing, approvals, context compaction and session state. You configure models (OpenAI, Anthropic, Gemini or any OpenAI-compatible endpoint), MCP servers and Git-backed skills in YAML, and use the result through a chat UI, an HTTP API with a TypeScript SDK, or an embeddable UI kit. It runs locally on SQLite or hosted on Postgres and Redis.

**Install:** `npx @truefoundry/trueforge@latest`

**Worth knowing:** local mode has no login and isn't meant for internet-facing use, and sandboxing currently supports only Daytona. The README's cost comparison with Claude Managed Agents comes with a reproducible benchmark folder, but it's still the vendor's own test.

### kirodotdev/KiroCrew: a persistent, self-improving workspace

KiroCrew, created July 16 by the Kiro team, recorded more than 8,000 commits at a 30-day pace, more than any other newcomer, which likely reflects automated activity. It keeps sessions, memory, schedules and checkpoints across restarts. See its full write-up in our [development activity ranking](/best/open-source-ai-coding-agents/).

## Infrastructure for agents

### oomol-lab/open-connector: connect agents to SaaS without sharing credentials

**Best for:** giving agents scoped access to GitHub, Gmail, Notion, Slack and other APIs through one gateway · **Language:** TypeScript · **License:** modified Apache-2.0 · **Latest release:** v1.11.0 (Nov 27, 2026)

An open-source alternative to Composio and Pipedream. The gateway stores API keys and OAuth tokens, holds a catalog of providers and actions, and enforces scopes, runtime tokens, allow and block policies, and redacted run logs. Agents call it through an SDK, the `oo` CLI, an MCP endpoint with a built-in OAuth 2.1 server, or HTTP. The repository description says it covers more than 1,700 SaaS providers.

**Install:** `docker compose up`, then open `http://localhost:3000`

**Worth knowing:** releases after v1.9.4 use a modified license that requires a commercial agreement if you offer it to others as a hosted connector service. Self-hosting means registering your own OAuth apps with each provider.

### strukto-ai/mirage and busabase/busabase

[strukto-ai/mirage](https://github.com/strukto-ai/mirage), created May 6, is a virtual terminal that mounts S3, Slack, Gmail, GitHub and other services as one filesystem for agents, with a policy engine on every command. It recorded about 2,000 commits at a 30-day pace; full details are in the [development activity ranking](/best/open-source-ai-coding-agents/). [busabase/busabase](https://github.com/busabase/busabase), created June 23, gives agents and people a shared database where every agent write is a reviewable change request; see the [hidden gems roundup](/best/underrated-open-source-ai-agents/).

## One that didn't make the table

Only one tracked agent repository created in August or later cleared our activity bar: [Human-Agent-Society/reef](https://github.com/Human-Agent-Society/reef), created August 31. Reef serves an agent's model, records user feedback on each call, and uses it to train new weights or improve the agent's prompts and skills. It recorded about 400 commits at a 30-day pace, but its star count fell from 7,746 to 7,563, so it's not ranked. It's at v0.1.x, and weight training needs GPUs. For agent projects on the lists we track, the newest arrivals with momentum are three to six months old.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and compared star and commit counts. Most windows ran November 1 to December 1; others ran as early as October 18 or as late as December 3, so every "per 30 days" figure scales the observed change to a 30-day pace.

"Created" is the repository creation date GitHub reports; a repository can be created long before its first public release. The pool is the 378 repositories with usable November snapshots from [Awesome Agent Harness](/lists/awesome-agent-harness/), [Awesome Harness Engineering](/lists/awesome-harness-engineering/), [Awesome CLI Coding Agents](/lists/awesome-cli-coding-agents/), [Awesome Agents](/lists/awesome-agents/) and [Awesome Claws](/lists/awesome-claws/), excluding forks, archived repositories and awesome lists. Project details were read from each repository on December 6, 2026; benchmark figures are the projects' own claims. We repeat this every month and update the page in place.

## More open-source AI agent guides

- [Best open-source AI agents on GitHub](/best/open-source-ai-agents/)
- [Most actively developed open-source AI agents](/best/open-source-ai-coding-agents/)
- [Underrated open-source AI agent tools under 2,500 stars](/best/underrated-open-source-ai-agents/)
