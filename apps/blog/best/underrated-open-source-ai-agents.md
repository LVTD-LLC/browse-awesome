---
title: "Underrated open-source AI agents under 2,500 stars"
seo_title: Underrated Open-Source AI Agents Under 2,500 Stars (2026)
description: >-
  Small open-source AI agent, orchestration and evaluation projects on GitHub with
  fewer than 2,500 stars but real growth and steady development, with what each
  does, how to try it, and what to watch for. Refreshed monthly from Browse
  Awesome snapshots.
meta_description: Underrated open-source AI agent repos under 2,500 GitHub stars, from multi-agent orchestrators to agent benchmarks, with install notes. Refreshed monthly.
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
  - Hidden gems
  - Agent orchestration
  - AI agent benchmarks
keywords:
  - best open source AI agents
  - underrated GitHub repos
  - multi-agent orchestration
  - run multiple coding agents in parallel
  - AI agent benchmark
featured_repositories:
  - Muvon/octomind
  - GoogleCloudPlatform/scion
  - awslabs/cli-agent-orchestrator
  - the-open-engine/zeroshot
  - busabase/busabase
  - OpenAdaptAI/OpenAdapt
  - NVIDIA-NeMo/Gym
  - harbor-framework/terminal-bench
  - razzant/ouroboros
faq:
  - question: How can I run multiple AI coding agents in parallel?
    answer: >-
      Three small projects on this page do it differently. GoogleCloudPlatform/scion runs
      agents such as Claude Code, Codex and Gemini CLI in isolated containers with their own
      workspaces. awslabs/cli-agent-orchestrator runs a supervisor agent that hands work to
      worker CLIs in separate tmux sessions. the-open-engine/zeroshot defines the work as a graph
      of writer, reviewer and test steps that agents can't skip.
  - question: How do you pick hidden-gem repositories?
    answer: >-
      A repository had to finish the monthly window with fewer than 2,500 stars, start with at least 50,
      and record at least 100 commits per 30 days. We ranked the survivors on a mix of star gain
      and commit activity, then read each README, license and release history.
  - question: How do I benchmark an AI coding agent?
    answer: >-
      Terminal-Bench measures agents on hard real-world terminal tasks through the Harbor
      framework, and NVIDIA's NeMo Gym runs agents on task sets with verifiers and can turn
      the results into training data. Both cost real model spend, so start with a small task
      subset.
---

**Short answer:** the best small AI agent projects right now are mostly about **running several coding agents at once and checking their work**. In the latest edition (November 2026 data), Google's Scion, AWS Labs' CLI Agent Orchestrator and zeroshot all coordinate Claude Code, Codex and similar agents, and none of them had more than 2,300 stars at the end of the month.

The agent repositories everyone stars are easy to find. These are the ones worth checking before everyone else does. To qualify, a repository had to finish the month with **fewer than 2,500 stars**, start with at least 50, and record **at least 100 commits per 30 days**. We ranked the survivors on a mix of star gain and commit activity, then read every README, license and release page. It's a filter, not a verdict: each project still needs your own review. This is part of our [best open-source AI agents](/best/open-source-ai-agents/) guides.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI agents report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Orchestration dominated the shortlist.** Scion, CLI Agent Orchestrator and zeroshot all coordinate several coding agents, and Scion added about 1,400 commits per 30 days with only about 2,100 stars.
- **Read the fine print:** Muvon/octomind's planning and cross-session learning depend on Besydr, a closed-source plugin, and razzant/ouroboros's commit count likely includes the agent's own commits.

| Repository | What it does | Stars (end) | Commits per 30 days |
| --- | --- | --- | --- |
| [Muvon/octomind](https://github.com/Muvon/octomind) | Single-binary coding agent | 659 | +293 |
| [GoogleCloudPlatform/scion](https://github.com/GoogleCloudPlatform/scion) | Run agent teams in containers | 2,138 | +1,387 |
| [awslabs/cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Supervisor and worker CLIs | 1,672 | +245 |
| [the-open-engine/zeroshot](https://github.com/the-open-engine/zeroshot) | Enforced review and test loops | 2,256 | +255 |
| [busabase/busabase](https://github.com/busabase/busabase) | Shared database for agents | 932 | +107 |
| [OpenAdaptAI/OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | Verified GUI agent workflows | 1,902 | +1,723 |
| [NVIDIA-NeMo/Gym](https://github.com/NVIDIA-NeMo/Gym) | Agent evaluation and RL data | 1,358 | +816 |
| [harbor-framework/terminal-bench](https://github.com/harbor-framework/terminal-bench) | Terminal agent benchmark | 1,134 | +135 |
| [razzant/ouroboros](https://github.com/razzant/ouroboros) | Self-modifying agent | 1,738 | +6,954 |

## Coding agents and orchestrators

### Muvon/octomind: a coding agent built to run unattended

**Best for:** a model-agnostic coding agent in CI, scripts or a daemon · **Language:** Rust · **License:** Apache-2.0 · **Latest release:** 0.77.0 (Dec 5, 2026)

Octomind had the highest percentage star growth of any agent repository we track that started with at least 100 stars: 202 to 659. It's an open-source coding agent shipped as a single Rust binary that works with your own key for OpenRouter, Anthropic, OpenAI, DeepSeek or Ollama, and gets tools over MCP. Instead of approval prompts, deterministic guardrails in `.agents/guardrails.toml` decide what it can do, so it can run non-interactively. It has per-request and per-session spend caps, and a non-interactive run that goes over budget exits with a distinct code.

**Install:** `brew install muvon/tap/octomind`, then `octomind run developer` in your project

**Worth knowing:** planning, completion checks and cross-session learning depend on Besydr, a closed-source plugin that's currently free and can be turned off. The README's head-to-head wins over OpenCode and Codex CLI come from the maintainer's own benchmark suite.

### GoogleCloudPlatform/scion: run teams of coding agents in containers

**Best for:** running many CLI coding agents in parallel with isolation and visibility · **Language:** Go · **License:** Apache-2.0 · **Latest release:** v0.3.0 (Nov 11, 2026)

Scion runs each agent inside a container (Docker, Podman, Apple Container, Kubernetes or Cloud Run) with a Git worktree, clone or shared directory as its workspace. Agents get roles, delegate tasks and message each other, and you follow along through a web UI, `tmux attach`, or Slack, Discord and Teams. It bundles ten harnesses, including Claude Code, Codex, Gemini CLI, GitHub Copilot, OpenCode, Hermes and Pi. About 1,400 commits per 30 days with only about 2,100 stars makes it one of the least-noticed active projects we track.

**Install:** `brew install homebrew-scion/scion/scion` after tapping it, then `scion server start`, `scion init` and `scion start my-agent "Your task here"`

**Worth knowing:** it lives in a Google Cloud GitHub organization, but the README says it isn't an officially supported Google product. It's pre-1.0 and needs a container runtime.

### awslabs/cli-agent-orchestrator: a supervisor that delegates to worker CLIs

**Best for:** a supervisor-plus-workers team of coding CLIs on one codebase · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v2.5.5 (Nov 24, 2026)

CLI Agent Orchestrator (CAO) from AWS Labs is a lighter take on the same problem. It starts each agent as a full CLI process in its own tmux session, and a supervisor profile gets tools to hand tasks to workers in parallel or in sequence. It supports 13 CLIs, including Kiro CLI, Claude Code, Codex, Copilot CLI, Cursor CLI and OpenCode, each keeping its own authentication. You control it from a web UI on port 9889, the shell, or an MCP server, and the docs cover running it on EC2 or EKS.

**Install:** `uv tool install git+https://github.com/awslabs/cli-agent-orchestrator.git@main`, then `cao install code_supervisor` and `cao-server`

**Worth knowing:** it needs Python 3.11+, tmux 3.3+ and at least one agent CLI that's already signed in. Kiro CLI is the default provider, so you'll override it to use Claude Code or Codex.

### the-open-engine/zeroshot: review and test steps an agent can't skip

**Best for:** enforcing independent review and tests around agent-written changes · **Language:** Rust (installed with npm) · **License:** MIT · **Latest release:** v17.6.2 (Dec 3, 2026)

zeroshot calls itself "the software factory factory." You describe the work as a JSON graph of steps: a writer, independent reviewers, tests, CI and merge. Failing reviews loop the work back, and the engine validates the graph before running so loops can't be unbounded. Each step can use a different agent and model. The README explains the design with its own test: in 100 sessions where an agent was asked to build and then check its own program, all 100 stopped after the first build.

**Install:** `npm install -g @the-open-engine-company/zeroshot`

**Worth knowing:** the agent edits your working folder directly, so commit first. Multiple reviewers mean more model usage per task, and stacked PRs are a hosted-platform feature.

## Infrastructure for agents

### busabase/busabase: a shared database with human review

**Best for:** giving several agents a durable system of record that people can review · **Language:** TypeScript · **License:** MIT · **Latest release:** v1.6.0 (Nov 28, 2026)

Busabase is a self-hostable workspace of typed records, docs, files, skills and small apps that agents and people share. Every agent write arrives as a change request with a diff and history, and permissions decide whether it merges straight away or waits for a person. Agents connect through an Agent Skill, MCP, OpenAPI, a CLI, or TypeScript and Python SDKs. It grew from 552 to 932 stars and also appears in our [newcomers guide](/best/new-open-source-ai-agents/).

**Install:** `npx -y busabase@latest server`, or Docker and desktop apps

**Worth knowing:** created in June 2026 with about six contributors. The embedded database allows one process at a time, and multi-user roles are positioned as a paid cloud feature.

### OpenAdaptAI/OpenAdapt: checks and receipts for computer-use agents

**Best for:** making browser and desktop agent writes verifiable and repeatable · **Language:** Python · **License:** MIT

Older than most of this list (created in 2023), OpenAdapt added about 1,700 commits at a 30-day pace. It wraps a GUI agent so each write is checked against the target record, read back afterward and signed, and it can compile a recorded workflow into a deterministic replay that needs no model calls. It also publishes an open-weights 4B verifier model.

**Install:** `uvx --python 3.12 openadapt@latest quickstart`

**Worth knowing:** its own benchmark tables are mixed, and replay performs real saves without approval, so use a staging environment.

## Evaluation

### NVIDIA-NeMo/Gym: evaluate agents and generate training data

**Best for:** benchmarking agents and producing RL or fine-tuning rollouts · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.7.0 (Oct 12, 2026)

NeMo Gym runs agents on task sets, scores every attempt with verifiers, and turns the results into training data. It ships harnesses for Claude Code, Codex, Hermes and OpenClaw, runs attempts in sandboxes such as Docker or Daytona, and can reuse environments written for Harbor and other frameworks. The README says NVIDIA uses it to evaluate its Nemotron models.

**Worth knowing:** it needs Python 3.13.14+ and a model endpoint, some environments need GPUs, and it's pre-1.0 with about 1,950 open issues.

### harbor-framework/terminal-bench: the terminal agent benchmark

**Best for:** measuring how well an agent completes real command-line tasks · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v4.1.0 (Nov 3, 2026)

Terminal-Bench is a continuously updated set of hard terminal tasks with a public leaderboard. You run it through the Harbor framework, picking an agent such as `claude-code` and a model, usually on Modal sandboxes. The README recommends running the reference solutions five times first to validate your sandbox.

**Worth knowing:** it's a benchmark, not a tool, and runs cost model spend. Compare scores only within the same dataset version.

## The outlier

### razzant/ouroboros: a self-creating agent

**Best for:** experimenting with an agent that modifies its own code · **Language:** Python · **License:** MIT

Ouroboros recorded nearly 7,000 commits per 30 days. Given that it changes its own code through reviewed commits, that volume likely includes the agent's own work, so skim the history before reading the count as maintainer effort. It's one of the more interesting experiments in the category, with default spend caps of $200 total and $50 per task. Full write-up in our [development activity ranking](/best/open-source-ai-coding-agents/).

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and compared star and commit counts. Most windows ran November 1 to December 1; others ran as early as October 18 or as late as December 3, so every "per 30 days" figure scales the observed change to a 30-day pace.

The pool is the 378 repositories with usable November snapshots from [Awesome Agent Harness](/lists/awesome-agent-harness/), [Awesome Harness Engineering](/lists/awesome-harness-engineering/), [Awesome CLI Coding Agents](/lists/awesome-cli-coding-agents/), [Awesome Agents](/lists/awesome-agents/) and [Awesome Claws](/lists/awesome-claws/), excluding forks, archived repositories and awesome lists. Project details were read from each repository on December 6, 2026; benchmark figures are the projects' own claims. Before adopting a small project, use our [repository shortlisting checklist](/blog/how-to-shortlist-github-repositories/). We repeat this every month and update the page in place.

## More open-source AI agent guides

- [Best open-source AI agents on GitHub](/best/open-source-ai-agents/)
- [Most actively developed open-source AI agents](/best/open-source-ai-coding-agents/)
- [New AI agent repos of 2026 that are already growing](/best/new-open-source-ai-agents/)
