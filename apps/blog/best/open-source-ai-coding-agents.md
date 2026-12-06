---
title: "Best open-source AI coding agents (2026): the most actively developed"
seo_title: Best Open-Source AI Coding Agents (2026) — Updated Monthly
description: >-
  The open-source AI agent and coding agent repositories shipping the most
  commits, what each one does, how to install it, and which ones work as
  open-source alternatives to Claude Code. Refreshed monthly from Browse Awesome
  snapshots.
meta_description: The open-source AI coding agents with the most commits, which ones work as Claude Code alternatives, and what to check first. Refreshed monthly.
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
  - Repository activity
  - Open-source coding agents
  - Claude Code alternatives
keywords:
  - open source AI coding agent
  - open source AI agents
  - Claude Code alternatives
  - most active AI agent repositories
  - self-hosted AI agent
featured_repositories:
  - NousResearch/hermes-agent
  - openclaw/openclaw
  - kirodotdev/KiroCrew
  - razzant/ouroboros
  - Agenta-AI/agenta
  - paperclipai/paperclip
  - tinyhumansai/openhuman
  - earendil-works/pi
  - strukto-ai/mirage
  - mksglu/context-mode
  - garrytan/gstack
  - samugit83/redamon
  - tirth8205/code-review-graph
  - sierra-research/tau2-bench
  - OpenAdaptAI/OpenAdapt
faq:
  - question: What is the best open-source alternative to Claude Code?
    answer: >-
      It depends on what you want. Among the actively developed projects in our November
      data, earendil-works/pi is the closest to a minimal, hackable terminal coding agent
      (MIT, works with OpenAI, Anthropic, Google and other providers). NousResearch/hermes-agent
      is a self-hosted agent you can reach from chat apps, tinyhumansai/openhuman is a
      lightweight Rust harness, and Muvon/octomind is a single-binary agent built for CI.
  - question: Which open-source AI agents have the most commits right now?
    answer: >-
      In the November 2026 edition, NousResearch/hermes-agent recorded about 18,000 commits at a 30-day pace, followed by
      openclaw/openclaw at about 11,500 and kirodotdev/KiroCrew at about 8,400. Counts this high
      usually include automated or agent-generated commits.
  - question: Are high commit counts a sign of a healthy project?
    answer: >-
      Not on their own. Self-improving agents such as razzant/ouroboros commit to their own code,
      and some projects release daily. Read a sample of the commit history, check open issues and
      releases, and test the project on a small real task before relying on it.
  - question: How do I reduce Claude Code's context window and token usage?
    answer: >-
      Two projects on this page target that directly. mksglu/context-mode keeps large tool output
      in a local SQLite index and returns only what the agent asks for, and
      tirth8205/code-review-graph serves a graph of the code a change can affect so the agent
      reads only relevant files. Both quote their own token savings in their READMEs.
---

**Short answer:** The busiest open-source AI agents on GitHub are self-hosted, always-on agents. In the latest edition (November 2026 data), the leaders were [Hermes Agent](#1-nousresearchhermes-agent-a-self-hosted-agent-that-writes-its-own-skills), [OpenClaw](#2-openclawopenclaw-a-personal-assistant-you-reach-from-chat-apps) and [Kiro Crew](#3-kirodotdevkirocrew-a-persistent-workspace-for-unattended-work). Several of the most active codebases had fewer than 6,000 stars, so commit activity surfaces projects that star rankings miss.

Stars tell you where attention went. Commits tell you where work happened. This page ranks the 378 agent repositories Browse Awesome tracks by commits added over the latest monthly window, then explains what each project is, who it's for, and what to check before you adopt it. The [star growth ranking](/best/open-source-ai-agents/) covers the attention side.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI agents report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **High commit counts aren't all human work.** kirodotdev/KiroCrew's commit history roughly doubled in five weeks, and razzant/ouroboros commits to its own code; both likely include automated activity.
- **License check:** mksglu/context-mode uses the Elastic License 2.0 (source-available, not OSI open source), tinyhumansai/openhuman is GPL-3.0, and Agenta-AI/agenta's `ee/` directory isn't MIT.

## Looking for an open-source alternative to Claude Code?

Several projects below, plus one from our hidden gems guide, are coding agents or agent harnesses you can run with your own model keys:

- **[earendil-works/pi](#8-earendil-workspi-a-minimal-hackable-coding-agent-and-sdk):** a minimal terminal coding agent and the TypeScript SDK it's built from. Closest to a drop-in harness you can extend.
- **[NousResearch/hermes-agent](#1-nousresearchhermes-agent-a-self-hosted-agent-that-writes-its-own-skills):** a self-hosted agent with persistent memory that you can reach from Telegram, Slack or a terminal.
- **[tinyhumansai/openhuman](#7-tinyhumansaiopenhuman-a-lightweight-agent-harness-in-rust):** a Rust harness and desktop assistant built to run many agents on little hardware.
- **[Muvon/octomind](/best/underrated-open-source-ai-agents/):** a single-binary, model-agnostic coding agent designed to run unattended in CI.

None of them is a feature-for-feature copy of Claude Code. Pi deliberately leaves out sub-agents and plan mode, for example. Pick based on where you want the agent to run and how much you want to customize it.

## The 10 AI agent repos with the most commits

| # | Repository | Commits per 30 days | Total commits (end) | Stars (end) |
| --- | --- | --- | --- | --- |
| 1 | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | +18,259 | 79,154 | 267,330 |
| 2 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | +11,548 | 135,116 | 395,488 |
| 3 | [kirodotdev/KiroCrew](https://github.com/kirodotdev/KiroCrew) | +8,358 | 21,230 | 5,044 |
| 4 | [razzant/ouroboros](https://github.com/razzant/ouroboros) | +6,954 | 19,346 | 1,738 |
| 5 | [Agenta-AI/agenta](https://github.com/Agenta-AI/agenta) | +4,689 | 38,498 | 4,954 |
| 6 | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | +2,644 | 8,736 | 118,513 |
| 7 | [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman) | +2,619 | 60,325 | 42,963 |
| 8 | [earendil-works/pi](https://github.com/earendil-works/pi) | +2,275 | 9,605 | 124,948 |
| 9 | [strukto-ai/mirage](https://github.com/strukto-ai/mirage) | +1,996 | 8,202 | 3,931 |
| 10 | [mksglu/context-mode](https://github.com/mksglu/context-mode) | +1,955 | 4,784 | 34,567 |

### 1. NousResearch/hermes-agent: a self-hosted agent that writes its own skills

**Best for:** running a personal, always-on agent on your own server · **Language:** Python · **License:** MIT · **Latest release:** v0.23.6 (Dec 2, 2026)

Hermes Agent from Nous Research runs as a terminal UI plus a gateway that connects one agent to Telegram, Discord, Slack, WhatsApp, Signal and email. It keeps agent-curated memory, writes and refines its own reusable skills after complex tasks, searches past sessions, and runs cron jobs. It works with any model provider, and tools can execute locally, in Docker, over SSH, or on Modal, Daytona or Vercel sandboxes.

**Install:** `curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash` (Linux, macOS, WSL2, and a native Windows installer)

**Worth knowing:** about 600 commits a day and roughly 54,000 open issues mean it changes very quickly. Read the install script before piping it to bash. An optional paid Nous Portal subscription bundles 300+ models and hosted tools.

### 2. openclaw/openclaw: a personal assistant you reach from chat apps

**Best for:** a self-hosted assistant you can message from WhatsApp, Telegram, Slack, Discord or iMessage · **Language:** TypeScript · **License:** MIT · **Latest release:** v2026.12.3 (Dec 5, 2026)

OpenClaw runs a local gateway that manages sessions, tools and connections to 20+ messaging channels, with native apps for macOS, iOS, Android, Windows and Linux. Models and agent harnesses, including Claude and Codex, are swappable plugins, and skills and plugins are shared through ClawHub. It's stewarded by the OpenClaw Foundation, a 501(c)(3), and the README says there is no paid tier.

**Install:** `curl -fsSL https://openclaw.ai/install.sh | bash`, then follow the onboarding wizard

**Worth knowing:** tools run directly on your machine in the main session unless you configure sandboxing, so read the security guide before adding other users. A daily update check is on by default.

### 3. kirodotdev/KiroCrew: a persistent workspace for unattended work

**Best for:** developers who want an always-on coding agent that runs scheduled tasks and keeps state across restarts · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.14.2 (Dec 5, 2026)

From the Kiro team. A local gateway holds sessions, memory, approvals and schedules, and you work with it from a desktop app, web dashboard, CLI, Slack or Discord. It turns corrections into durable "lessons," synthesizes skills from repeated patterns, and spawns isolated subagents for parallel work. The default backend is Kiro's own harness, and other ACP-compatible agents can be swapped in.

**Install:** `curl -fsSL https://download.crew.kiro.dev/cli.sh | sh`, then open `http://localhost:5476`

**Worth knowing:** it's pre-1.0 with more than 2,600 open issues, expects `kiro-cli` to be installed and signed in by default, and downloads a ~610 MB embedding model on first start. Its commit history roughly doubled in five weeks, which likely includes automated activity.

### 4. razzant/ouroboros: an agent that rewrites its own code

**Best for:** experimenting with a persistent, self-modifying agent · **Language:** Python · **License:** MIT · **Latest release:** v7.13.3 (Dec 6, 2026)

Ouroboros keeps its own Git repository, memory and identity, and changes its own code, prompts and tools through reviewed commits. Changes pass deterministic checks and independent review before they land, and a background loop lets it reflect between requests. Its main model can be a Codex account, a provider API key or a local GGUF model. It ships as desktop installers for macOS, Windows and Linux.

**Install:** download an installer from the README, or `brew install --cask razzant/ouroboros/ouroboros` after tapping the repository

**Worth knowing:** it spends money on paid models in the background; defaults cap spend at $200 total and $50 per task. Nearly 7,000 commits per 30 days with under 2,000 stars is consistent with the agent committing to itself. Its benchmark results are self-reported.

### 5. Agenta-AI/agenta: shared agents for non-coding teams

**Best for:** ops, support, sales and HR teams automating work with shared, permissioned agents · **Language:** TypeScript · **License:** MIT core, with separately licensed enterprise code · **Latest release:** v0.133.1 (Dec 5, 2026)

A self-hostable workspace where a team builds agents by chatting with them, shares them, and runs them on schedules or app events, including from Slack, Telegram and WhatsApp Business. It runs Claude Code, Pi or Codex underneath, in a sandbox per session, and connects to 1,000+ apps through MCP and Composio. Every run is traced and cost-tracked.

**Try it:** Agenta Cloud, or self-host with help from `npx skills add Agenta-AI/agenta-skills`

**Worth knowing:** the `ee/` directory isn't MIT, so check which features you can self-host. It's explicitly not a coding environment.

### 6. paperclipai/paperclip

Paperclip, a dashboard for running many agents like a company, is one of the few projects near the top of both rankings: about 9,000 stars and 2,600 commits at a 30-day pace. See its full write-up in the [star growth ranking](/best/open-source-ai-agents/).

### 7. tinyhumansai/openhuman: a lightweight agent harness in Rust

**Best for:** running many agents cheaply, or a local-first desktop assistant · **Language:** Rust · **License:** GPL-3.0 · **Latest release:** v0.64.15 (Oct 9, 2026)

OpenHuman is an agent harness compiled into a single Rust process, available as a desktop, terminal or headless app and as a Rust library. It compresses large tool results, uses a small model to pick tools, and recalls memory with citations before each turn. It supports local models through Ollama, LM Studio and MLX, bring-your-own-key for 26 providers, and MCP. The README claims more than 500 agents can run on a $10 VPS.

**Install:** the install script in the README, or a desktop installer from the releases page

**Worth knowing:** it's labeled early beta. GPL-3.0 matters if you embed the library in proprietary software. Its SWE-bench comparison is self-run, though the setup is published.

### 8. earendil-works/pi: a minimal, hackable coding agent and SDK

**Best for:** developers who want a coding agent they can read, extend and embed · **Language:** TypeScript · **License:** MIT · **Latest release:** v1.8.0 (Dec 3, 2026)

Pi is a small terminal coding agent plus the libraries it's built from: a unified API across OpenAI, Anthropic, Google and other providers, an agent runtime, a durable conversation runtime, and a terminal UI library. You run it interactively, in JSON mode, over RPC or through the SDK, and extend it with packages of skills, prompts and extensions. Other projects in these guides, including OpenClaw, Scion and Paperclip, support it as a backend.

**Install:** `curl -fsSL https://pi.dev/install.sh | sh` or `npm install -g --ignore-scripts @earendil-works/pi-coding-agent`, then run `pi`

**Worth knowing:** it has no built-in permission system and runs with your user's full permissions unless you sandbox it; the docs show Docker and micro-VM setups. It needs Node.js 22.19+.

### 9. strukto-ai/mirage: a virtual terminal for agents

**Best for:** embedding a sandboxed, policy-controlled shell for agents in your own app · **Language:** TypeScript and Python · **License:** Apache-2.0 · **Latest release:** v0.1.1 (Dec 5, 2026)

Mirage mounts services such as S3, Slack, Gmail, Google Drive, GitHub and Postgres as one virtual filesystem, so agents can use `ls`, `grep` and `jq` on them. A policy engine allows, asks or denies each command, and a route policy decides where each command runs: in-process, Docker, Kubernetes, E2B, Daytona or SSH. The README claims a session takes about 10 KB of memory, so one process can serve many agents.

**Install:** `uv add mirage-ai` or `npm install @struktoai/mirage-node`

**Worth knowing:** the README marks it experimental, and each mounted service needs its own credentials.

### 10. mksglu/context-mode: keep tool output out of the context window

**Best for:** cutting context usage and token cost in long coding-agent sessions · **Language:** JavaScript · **License:** Elastic License 2.0 (source-available) · **Latest release:** v2.2.7 (Dec 4, 2026)

context-mode intercepts an agent's file reads, shell commands and web fetches, runs them in a sandbox, indexes the full output in a per-project SQLite database, and returns only what the agent asks for. A "Code Mode" lets the agent write a short script so only its printed result enters the context. It supports 11 agents, including Claude Code, Codex, Gemini CLI, OpenCode and Copilot CLI. The README claims a 99.4% median reduction in output bytes on large outputs.

**Install:** `npm i -g context-mode && context-mode setup`

**Worth knowing:** the Elastic License 2.0 is source-available, not OSI open source. It needs Node 24.15+, and a separate paid hosted gateway adds cross-session recall.

## Fastest commit growth

Absolute commit counts favor old, large repositories. This ranking divides new commits by the starting total, for repositories that began the window with at least 100 commits.

| # | Repository | Commits, start → end | Growth per 30 days |
| --- | --- | --- | --- |
| 1 | [garrytan/gstack](https://github.com/garrytan/gstack) | 765 → 1,587 | 107.5% |
| 2 | [samugit83/redamon](https://github.com/samugit83/redamon) | 1,608 → 3,797 | 104.7% |
| 3 | [mksglu/context-mode](https://github.com/mksglu/context-mode) | 2,242 → 4,784 | 87.2% |
| 4 | [kirodotdev/KiroCrew](https://github.com/kirodotdev/KiroCrew) | 11,201 → 21,230 | 74.6% |
| 5 | [razzant/ouroboros](https://github.com/razzant/ouroboros) | 10,074 → 19,346 | 69.0% |
| 6 | [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | 1,270 → 2,074 | 63.3% |
| 7 | [sierra-research/tau2-bench](https://github.com/sierra-research/tau2-bench) | 221 → 374 | 56.1% |
| 8 | [OpenAdaptAI/OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | 3,323 → 5,448 | 51.8% |

### garrytan/gstack: review and QA gates for agent-written code

**Best for:** adding plan review, code review, browser QA and a destructive-command guard to Claude Code or Codex · **Language:** TypeScript · **License:** MIT

Built by Y Combinator's Garry Tan, gstack is a set of slash-command skills and hooks: `/office-hours` pushes back on ideas, `/review` and `/qa` check the work, and `/gstack-ship` runs tests and a multi-reviewer panel before opening a PR that records what was checked. A PreToolUse hook blocks destructive shell commands. The README claims the review panel caught 78.9% of planted bugs versus 42.2% for a single review, at about 2.4 times the cost. Install by cloning into `~/.claude/skills/gstack` and running `./setup`. Setup registers hooks in `~/.claude/settings.json`, needs Bun, and new versions ship daily.

### samugit83/redamon: a self-hosted AI penetration-testing platform

**Best for:** security teams running authorized pentests with automated fix PRs · **Language:** Python · **License:** MIT

RedAmon maps a target's attack surface into a Neo4j graph, lets an agent attempt exploitation from a Kali sandbox behind human approval gates, then triages findings and opens GitHub pull requests with fixes. It also exposes an MCP server so Claude Code or Codex can drive it. The README claims 101 of 104 on the XBOW web-security benchmark. Use it only on systems you're authorized to test, and expect a heavy footprint: Docker, at least 7 GB of RAM and 80 GB of disk.

### tirth8205/code-review-graph: only read the code a change touches

**Best for:** cutting token usage and improving AI code review on large repositories · **Language:** Python · **License:** MIT

It parses a repository with tree-sitter into a local SQLite graph of functions, calls, imports and tests, then tells the agent what a change can break and which files matter. It installs MCP entries and hooks for Claude Code, Codex, Cursor, Windsurf, Zed and others. The README claims about 65 times fewer tokens than reading the whole codebase on a Flask example. Run `code-review-graph install --dry-run` first: install edits config files across your tools, and mixing 2.3.x and 2.4.x copies can break the graph.

### sierra-research/tau2-bench: a benchmark for customer-service agents

**Best for:** evaluating tool-using conversational agents in text and voice · **Language:** Python · **License:** MIT

τ²-bench from Sierra pits your agent against a simulated user in domains such as airline, retail, telecom and banking, where the agent must follow a policy and call tools correctly. Version 2.0 adds six languages and full-duplex voice. Scores from 2.0 aren't comparable with the 1.x leaderboard, and every run pays for both the agent and the simulated user.

### OpenAdaptAI/OpenAdapt: verified, replayable GUI agent workflows

**Best for:** making browser and desktop agent actions checkable and repeatable · **Language:** Python · **License:** MIT

OpenAdapt wraps computer-use agents with checks: it verifies the target record before a click, reads data back after a write, and signs a receipt for each write. A recorded workflow can be compiled into a deterministic program that replays without model calls, and served to Claude Code or Codex as an MCP tool. The README's own benchmark tables are mixed, and replay performs real saves, so test against staging.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and compared star and commit counts. Most windows ran November 1 to December 1; others ran as early as October 18 or as late as December 3, so every "per 30 days" figure scales the observed change to a 30-day pace.

Commit counts are the commits on each repository's default branch, read from the GitHub API at capture time. They can include merges, generated commits and automated releases. The pool is the 378 repositories with usable November snapshots from [Awesome Agent Harness](/lists/awesome-agent-harness/), [Awesome Harness Engineering](/lists/awesome-harness-engineering/), [Awesome CLI Coding Agents](/lists/awesome-cli-coding-agents/), [Awesome Agents](/lists/awesome-agents/) and [Awesome Claws](/lists/awesome-claws/), excluding forks, archived repositories and awesome lists. Project details were read from each repository on December 6, 2026; benchmark figures are the projects' own claims. We repeat this every month and update the page in place.

## More open-source AI agent guides

- [Best open-source AI agents on GitHub](/best/open-source-ai-agents/): the biggest star gainers, including the top Claude Code skills
- [Underrated open-source AI agent tools under 2,500 stars](/best/underrated-open-source-ai-agents/)
- [New AI agent repos of 2026 that are already growing](/best/new-open-source-ai-agents/)
