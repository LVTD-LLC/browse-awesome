---
title: "Best open-source AI agents on GitHub (2026)"
seo_title: Best Open-Source AI Agents on GitHub (2026) — Updated Monthly
description: >-
  The open-source AI agent repositories gaining the most GitHub stars, with what
  each one does, who it's for, how to install it, and the license and caveats to
  check first. Refreshed monthly from Browse Awesome snapshots.
meta_description: The fastest-growing open-source AI agent repos on GitHub, from Claude Code skills to memory plugins, with install notes. Refreshed monthly.
edition: November 2026
published_at: 2026-12-06T11:00:00+03:00
updated_at: 2026-12-18T02:00:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - AI agents
tags:
  - GitHub star growth
  - Claude Code skills
  - Open-source AI agents
keywords:
  - best open source AI agents
  - trending AI agent repos
  - trending GitHub repositories
  - open source AI agents
  - agent harness
featured_repositories:
  - mattpocock/skills
  - obra/superpowers
  - affaan-m/ECC
  - firecrawl/firecrawl
  - Graphify-Labs/graphify
  - anthropics/skills
  - thedotmack/claude-mem
  - addyosmani/agent-skills
  - HKUDS/CLI-Anything
  - paperclipai/paperclip
  - Muvon/octomind
  - busabase/busabase
  - Tracer-Cloud/opensre
  - xerj-org/xerj
  - openai/codex-security
  - runkids/skillshare
  - harbor-framework/terminal-bench
  - claw-eval/claw-eval
  - google/skills
faq:
  - question: What are the trending AI agent repositories on GitHub right now?
    answer: >-
      In the November 2026 edition, by stars gained at a 30-day pace, the leaders among the 378 agent repositories
      Browse Awesome tracks were mattpocock/skills (+28,459), obra/superpowers (+20,818),
      affaan-m/ECC (+19,626), firecrawl/firecrawl (+16,429) and Graphify-Labs/graphify
      (+15,416). By percentage growth, Muvon/octomind (202 to 659 stars) and
      busabase/busabase (552 to 932) grew fastest.
  - question: What are the most popular Claude Code skills on GitHub right now?
    answer: >-
      In our November data the most-starred skill collections were mattpocock/skills,
      obra/superpowers, anthropics/skills and addyosmani/agent-skills, all above 120,000
      stars. Superpowers and Addy Osmani's pack enforce a full spec, plan, test and review
      workflow; Matt Pocock's skills are smaller and composable; Anthropic's repository is
      the reference implementation, including the docx, pdf, pptx and xlsx skills.
      Our guide to the best Claude Code skills compares these and other packs by job,
      with install commands, licenses and what each one changes on your machine.
  - question: How do I give Claude Code memory between sessions?
    answer: >-
      Start with Claude Code's built-in memory: CLAUDE.md files you write and auto memory,
      which Claude keeps itself. thedotmack/claude-mem is the most-starred add-on on this
      page; it records what the agent does, compresses it into observations, and injects a
      compact index into new sessions. Graphify-Labs/graphify takes a different approach: it
      builds a knowledge graph of the codebase itself. Our Claude Code memory guide compares
      the built-in memory with claude-mem and other memory plugins and MCP servers.
  - question: What is an agent harness?
    answer: >-
      An agent harness is the runtime around a model that turns it into a working agent:
      the tool loop, context management, memory, permissions and integrations. Claude Code,
      Codex and Pi are harnesses; projects like affaan-m/ECC and obra/superpowers configure
      or extend them.
  - question: How does Browse Awesome measure trending repositories?
    answer: >-
      We compare the stored snapshot closest to the start of the month with the one
      closest to the end (November 1 and December 1 for the November 2026 edition) for every
      repository on five agent-focused awesome lists, scale the change to a 30-day pace, and
      re-check every featured repository against GitHub before publishing. The page is
      refreshed monthly. Stars measure attention, not quality.
---

**Short answer:** The fastest-growing AI agent repositories on GitHub are mostly not agents. In the latest edition (November 2026 data), they were **skills**: folders of instructions that teach Claude Code, Codex and other coding agents how to do a specific job. Three of the top six star gainers are skill collections, and most of the rest give agents memory, codebase context, or the live web.

This page covers the 378 agent repositories on five curated lists that Browse Awesome tracks. For each project below you get what it actually does, who it's for, how to install it, and what to check before adopting it. We read every README and release page on December 6, 2026; the growth numbers come from our own repository snapshots.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI agents report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Skills led the star gains.** Three of the top six star gainers are skill collections, and mattpocock/skills gained the most stars of any agent repository while its commit activity stayed almost flat.
- **Left out:** forks, archived repositories, awesome lists themselves, one repository that no longer resolves on GitHub, and one whose star count reset mid-window.
- **License check:** several fast-growing projects aren't permissive open source, including Firecrawl's AGPL-3.0 server.

**Quick picks by job**

- **Make your coding agent follow a real engineering process:** [obra/superpowers](#2-obrasuperpowers-a-brainstorm-plan-tdd-review-workflow) or [addyosmani/agent-skills](#8-addyosmaniagent-skills-a-full-dev-lifecycle-in-26-skills)
- **Small, composable Claude Code skills:** [mattpocock/skills](#1-mattpocockskills-composable-engineering-skills)
- **Give Claude Code memory between sessions:** [thedotmack/claude-mem](#7-thedotmackclaude-mem-persistent-memory-for-coding-agents)
- **Give an agent a map of a large codebase:** [Graphify-Labs/graphify](#5-graphify-labsgraphify-a-knowledge-graph-of-your-codebase)
- **Feed web pages to an agent:** [firecrawl/firecrawl](#4-firecrawlfirecrawl-web-pages-as-clean-markdown-for-agents)
- **Run many agents like a team:** [paperclipai/paperclip](#10-paperclipaipaperclip-a-control-panel-for-a-team-of-agents)
- **An open-source, model-agnostic coding agent:** [Muvon/octomind](#muvonoctomind-a-single-binary-coding-agent-for-ci-and-daemons)

## Rising this month: the 10 AI agent repos that gained the most stars

| # | Repository | Stars (end of window) | Gained per 30 days | Growth |
| --- | --- | --- | --- | --- |
| 1 | [mattpocock/skills](https://github.com/mattpocock/skills) | 333,670 | +28,459 | 9.6% |
| 2 | [obra/superpowers](https://github.com/obra/superpowers) | 330,961 | +20,818 | 6.7% |
| 3 | [affaan-m/ECC](https://github.com/affaan-m/ECC) | 313,779 | +19,626 | 6.7% |
| 4 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 213,875 | +16,429 | 8.3% |
| 5 | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 155,486 | +15,416 | 11.0% |
| 6 | [anthropics/skills](https://github.com/anthropics/skills) | 201,987 | +14,968 | 8.2% |
| 7 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 120,946 | +12,919 | 12.0% |
| 8 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 120,451 | +9,633 | 8.9% |
| 9 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 67,614 | +9,165 | 16.5% |
| 10 | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 118,513 | +8,979 | 8.2% |

### 1. mattpocock/skills: composable engineering skills

**Best for:** developers who want small, opinionated workflows for Claude Code, Codex or Copilot · **License:** MIT · **Latest release:** v1.3.2 (Oct 29, 2026)

TypeScript educator Matt Pocock's personal skill collection. Some skills are slash commands you call yourself, such as `/grill-me` (an interview that pins down requirements) and `/implement-spec` (runs implementer subagents across a ticket task graph, then reviews the result). Others, such as `tdd` and `diagnosing-bugs`, are picked up by the agent automatically. `/grill-with-docs` builds a `GLOSSARY.md` and architecture decision records while it questions you.

**Install:** `claude plugin install mattpocock-skills@claude-plugins-official` (it's in the official Claude plugin marketplace; Codex and Copilot marketplaces also carry it).

**Worth knowing:** it's one person's workflow, built around an issue tracker, and has only four contributors. Installing both the plugin and the `npx skills` copy duplicates every skill. Commit activity was almost flat (+16 per 30 days) while it gained the most stars of any agent repository: the attention is in the content, not code churn.

### 2. obra/superpowers: a brainstorm, plan, TDD, review workflow

**Best for:** making a coding agent work through requirements, design, tests and review instead of jumping into code · **License:** MIT · **Latest release:** v7.0.2 (Nov 3, 2026)

Jesse Vincent's skills library chains skills in sequence: brainstorming, git worktrees, writing plans, subagent-driven development, test-driven development, code review, and finishing the branch. A bootstrap instruction injected at session start makes the agent check for relevant skills on its own. It installs as a plugin for Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode, Pi and about a dozen other agents.

**Install:** `/plugin install superpowers@claude-plugins-official`

**Worth knowing:** the workflow is mandatory by design. The TDD skill deletes code written before its tests, which can feel heavy for a one-line fix. The maintainers generally don't accept new skills from contributors.

### 3. affaan-m/ECC: a full configuration pack for Claude Code

**Best for:** Claude Code users who want agents, skills, hooks, memory and a security scanner set up in one go · **License:** MIT · **Latest release:** v2.2.3 (Oct 1, 2026)

ECC bundles 72 agents, 328 skills, hooks that enforce standards and write session summaries, and AgentShield, a scanner that checks prompts, hooks, MCP configuration, permissions and secrets. A setup wizard picks the install scope and hook profile, and it also configures Codex and Kimi Code. Unlike the skill collections above, it logged substantial development: about 850 commits at a 30-day pace.

**Install:** `npx ecc-universal@2.2.3 setup`

**Worth knowing:** it works best with Claude Code; other harnesses get partial support. Its scope adds a lot of context and configuration. The README warns that unofficial re-uploads may contain malware, so install only from the official repository or npm package. A paid hosted tier (ECC Pro) exists for private repositories.

### 4. firecrawl/firecrawl: web pages as clean Markdown for agents

**Best for:** feeding live web content to agents and RAG pipelines · **License:** AGPL-3.0 · **Latest tagged release:** v2.11.0 (Jun 19, 2026)

Firecrawl scrapes, crawls and maps websites, including JavaScript-heavy pages, and returns Markdown, schema-shaped JSON or screenshots. Agents reach it through REST, SDKs in seven languages, a CLI that configures Claude Code and OpenCode, or an MCP server. It comes as a local binary, a self-hosted server, or the hosted Firecrawl Cloud, which includes 1,000 free credits a month without an API key.

**Try it:** `npx -y firecrawl-cli@latest scrape https://firecrawl.dev`

**Worth knowing:** the server is AGPL-3.0, which matters if you modify it and offer it as a network service. Search, the Agent endpoint and some other features are cloud-only. Tagged releases lag well behind the commit history.

### 5. Graphify-Labs/graphify: a knowledge graph of your codebase

**Best for:** giving coding agents structural context on a large or unfamiliar codebase · **License:** Apache-2.0 · **Latest release:** v0.9.127 (Dec 5, 2026)

Graphify parses code locally with tree-sitter across about 40 languages, resolving calls, imports and inheritance with no LLM and no vector store. Docs, PDFs and media get a semantic pass with your assistant's model. You get an interactive `graph.html`, a `GRAPH_REPORT.md` summary, and query commands like `graphify path A B` that work from Claude Code, Cursor, Codex and 20+ other assistants.

**Install:** `uv tool install graphifyy && graphify install`, then run `/graphify .` in your assistant. Note the PyPI package name has a double "y"; other graphify packages aren't affiliated.

**Worth knowing:** the README promotes a paid hosted version, which is where cross-repository graphs live. The release cadence is very fast, and there are 1,800+ open issues.

### 6. anthropics/skills: Anthropic's reference skills

**Best for:** learning how to build Claude skills, and using the official document skills · **License:** Apache-2.0 per the README (no top-level license file) · **Releases:** none; updated in place

Anthropic's public repository of example Agent Skills. Each skill is a folder with a `SKILL.md` and optional scripts. It includes the docx, pdf, pptx and xlsx skills behind Claude's file-creation features, plus the Agent Skills specification and a starter template. The same skills work in Claude Code, on paid Claude.ai plans, and through the Claude API.

**Install:** `/plugin marketplace add anthropics/skills`, then `/plugin install document-skills@anthropic-agent-skills`

**Worth knowing:** the README says the skills are for demonstration, and Claude's built-in behavior may differ. Check the license inside each skill folder before reusing one.

### 7. thedotmack/claude-mem: persistent memory for coding agents

**Best for:** Claude Code users who want context to carry over between sessions · **License:** Apache-2.0 · **Latest release:** v17.2.4 (Dec 4, 2026)

claude-mem registers hooks in each coding agent it finds and runs a local "observer" that takes notes while you work. Notes are compressed into observations and stored under `~/.claude-mem`. New sessions start with a compact index, and a search skill fetches full details only when needed. Full capture works with Claude Code, Codex, Cursor, OpenCode, Pi and OpenClaw; several others get search only.

**Install:** `npx claude-mem install`, or `/plugin marketplace add thedotmack/claude-mem` in Claude Code

**Worth knowing:** anonymous usage analytics are on by default (`npx claude-mem telemetry disable` turns them off). By default the observer runs on Claude Haiku through your Claude subscription, so it uses part of your plan's allowance. Cloud sync is optional; on December 17 its README described a 30-day trial that needs no card, then $12 a month. Our [Claude Code memory guide](/best/claude-code-memory/) compares it with Claude Code's built-in memory and other memory tools.

### 8. addyosmani/agent-skills: a full dev lifecycle in 26 skills

**Best for:** teams that want spec-first, test-driven habits enforced across several agents · **License:** MIT · **Latest release:** 0.6.19 (Dec 3, 2026)

Addy Osmani's pack has 26 skills and 10 slash commands (`/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship` and more). Each skill has verification gates and "anti-rationalization" tables that list the excuses an agent uses to skip a step. `/build auto` plans and implements every task after a single approval, still committing per task with TDD. It also includes browser testing through Chrome DevTools MCP and performance and accessibility audits.

**Install:** `npx skills add addyosmani/agent-skills`

**Worth knowing:** the slash commands are Claude Code features; in Copilot you call skills by name. It's instruction content, not enforcement code, so results depend on how closely each agent follows it.

### 9. HKUDS/CLI-Anything: make any software usable by agents

**Best for:** letting agents drive desktop software such as GIMP, Blender or LibreOffice · **License:** Apache-2.0 · **Latest release:** v0.4.0 (Jun 25, 2026)

From the University of Hong Kong's Data Intelligence Lab. `/cli-anything <path-or-repo>` runs a seven-phase pipeline that analyzes a program's source and generates a JSON-speaking command-line interface, tests and a `SKILL.md` for it. CLI-Hub is the registry of community-built CLIs, covering GIMP, Blender, FreeCAD, QGIS, Zotero, Obsidian, n8n and more. It had the highest percentage growth in this top 10: 16.5%.

**Install:** `pip install cli-anything-hub` for ready-made CLIs, or `/plugin marketplace add HKUDS/CLI-Anything` in Claude Code

**Worth knowing:** the underlying application still has to be installed, and quality varies between community CLIs. The last tagged release is from June even though commits continue.

### 10. paperclipai/paperclip: a control panel for a team of agents

**Best for:** coordinating and budgeting many coding agents working toward shared goals · **License:** MIT · **Latest release:** v2026.1202.0 (Dec 3, 2026)

Paperclip looks like a task manager: you set goals, give agents roles in an org chart, assign tasks, set budgets and approve work from one dashboard. Agents connect through adapters for Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Pi, Hermes and OpenClaw, and are woken from a queue that checks budgets and injects secrets before each run. Locally it's one Node.js process with an embedded PostgreSQL.

**Install:** `npx paperclipai@latest onboard --yes`

**Worth knowing:** it needs Node.js 24.11+, and agent chat is experimental. You still pay for the underlying models, and budget stops rely on recorded spend, so in-flight work can overrun a little.

## The fastest-growing AI agent repos by percentage

Big repositories dominate absolute gains, so this ranking divides the gain by the starting count. Only repositories with at least 100 stars at the start qualify.

| # | Repository | Stars, start → end | Growth per 30 days |
| --- | --- | --- | --- |
| 1 | [Muvon/octomind](https://github.com/Muvon/octomind) | 202 → 659 | 226.2% |
| 2 | [busabase/busabase](https://github.com/busabase/busabase) | 552 → 932 | 54.3% |
| 3 | [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | 12,641 → 17,071 | 35.0% |
| 4 | [xerj-org/xerj](https://github.com/xerj-org/xerj) | 17,958 → 23,014 | 28.2% |
| 5 | [openai/codex-security](https://github.com/openai/codex-security) | 11,179 → 14,543 | 22.0% |
| 6 | [runkids/skillshare](https://github.com/runkids/skillshare) | 2,872 → 3,500 | 21.9% |
| 7 | [harbor-framework/terminal-bench](https://github.com/harbor-framework/terminal-bench) | 929 → 1,134 | 17.9% |
| 8 | [claw-eval/claw-eval](https://github.com/claw-eval/claw-eval) | 778 → 948 | 17.3% |
| 9 | [google/skills](https://github.com/google/skills) | 21,737 → 25,351 | 16.6% |
| 10 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 55,700 → 67,614 | 16.5% |

### Muvon/octomind: a single-binary coding agent for CI and daemons

**Best for:** running a model-agnostic coding agent unattended · **Language:** Rust · **License:** Apache-2.0

An open-source coding agent shipped as one Rust binary. It works with your own key for OpenRouter, Anthropic, OpenAI, DeepSeek or Ollama, gets its tools over MCP, and runs as a CLI, a pipe, a daemon, a WebSocket server, or an ACP agent in an editor. Instead of approval prompts, guardrails in `.agents/guardrails.toml` decide what it may do, so it can run non-interactively in CI. Install with `brew install muvon/tap/octomind`, then `octomind run developer`. Its planning and cross-session learning rely on Besydr, an optional closed-source plugin, and its benchmark wins come from the maintainer's own test suite. More in our [hidden gems roundup](/best/underrated-open-source-ai-agents/).

### busabase/busabase: a shared database for agents and people

**Best for:** giving several agents one system of record with human review · **Language:** TypeScript · **License:** MIT

Agents and people share typed records, docs, files and skills, and every agent write arrives as a change request with a diff that a person can approve. Agents connect over MCP, an Agent Skill, OpenAPI, or SDKs. Start it with `npx -y busabase@latest server`. It was created in June 2026 and has about six contributors; multi-user permissions are a paid cloud feature.

### Tracer-Cloud/opensre: an agent that fixes red CI builds

**Best for:** diagnosing failed CI runs and production incidents · **Language:** Python · **License:** Apache-2.0

OpenSRE reads the logs of a failed CI/CD run, works out whether CI or the code is at fault, and pushes a proposed fix to the PR branch for review. The same agent investigates incidents across tools such as Grafana, Datadog, Sentry and Kubernetes. It was the biggest percentage gainer above 10,000 stars. It's labeled public alpha, and the interactive shell requires signing in to an account.

### xerj-org/xerj: a local search engine and MCP server for agents

**Best for:** letting coding agents search code and docs instead of reading files one by one · **Language:** Rust · **License:** Apache-2.0 (engine)

One binary that indexes code, docs, logs, CSV and PDFs for full-text, vector and hybrid search behind an Elasticsearch-compatible API. `xerj init` wires it into Claude Code or Cursor. It's still a 1.0 release candidate, and its Query-1 model ships only in the proprietary release binaries. Full write-up in our [newcomers guide](/best/new-open-source-ai-agents/).

### openai/codex-security: OpenAI's vulnerability scanner CLI

**Best for:** AI-assisted security scans and fix generation · **Language:** TypeScript · **License:** Apache-2.0

`cs scan .` scans a repository, validates candidate findings, writes a report and threat model, and can generate patches. Findings export as SARIF, JSON or CSV, and it runs as a GitHub Action. Install with `npm install --global @openai/codex-security`. Scans use paid model credits, and the tool is pre-1.0.

### runkids/skillshare: one skills folder, synced to every agent

**Best for:** keeping skills, rules and MCP configuration in sync across Claude Code, Codex, OpenCode and others · **Language:** Go · **License:** MIT

You keep one source folder of skills, agents, rules, MCP connections and hooks, and `skillshare sync` links them into each tool's config. A built-in `audit` command scans skills before they reach an agent, and project mode commits skills alongside your code. It's a single Go binary (`brew`, Nix or an install script). It's pre-1.0, and symlink sync can fail on some setups, where copy mode helps.

### harbor-framework/terminal-bench and claw-eval/claw-eval: agent benchmarks

**Best for:** measuring how well an agent or model actually completes tasks

[Terminal-Bench](https://github.com/harbor-framework/terminal-bench) is a benchmark of hard, real-world terminal tasks with a public leaderboard; you run it through the Harbor framework, typically on Modal sandboxes. [Claw-Eval](https://github.com/claw-eval/claw-eval) has 300 human-verified tasks graded on completion, safety and robustness, and only counts a task if it passes three runs in a row. Both cost real API spend to run, and scores are only comparable within the same dataset version. Both grew about 17–18%, a sign that more teams are comparing agents carefully.

### google/skills: Google's official skills for Google Cloud

**Best for:** teaching coding agents to use GKE, BigQuery, Cloud Storage, Spanner and the Gemini APIs correctly · **License:** Apache-2.0

More than 100 skills in the open Agent Skills format, including GKE GPU and TPU troubleshooting playbooks and BigQuery migration tools. Install with `npx skills add google/skills`. Nearly all of them assume a Google Cloud project, and there are no versioned releases to pin.

## What the latest data says about AI agents

- **Skills are where the attention is.** mattpocock/skills, superpowers, anthropics/skills and agent-skills together added more than 70,000 stars at a 30-day pace, with very little code churn. Skills are portable between agents, which helps explain why they spread faster than any single agent.
- **Context is the next bottleneck.** Graphify, claude-mem and xerj all try to stop agents from re-reading files or forgetting what happened last session. Two more context tools show up in our [development activity ranking](/best/open-source-ai-coding-agents/): context-mode and code-review-graph.
- **Evaluation is becoming infrastructure.** Terminal-Bench and Claw-Eval both grew faster than most agents. If you're choosing between harnesses, benchmark them on your own tasks before trusting README claims, including the ones quoted on this page.
- **Check the license.** Several fast-growing projects aren't permissive open source: Firecrawl's server is AGPL-3.0, and in the companion guides context-mode is source-available (Elastic License 2.0) and open-connector uses a modified Apache license.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and compared star and commit counts. Most windows ran November 1 to December 1; others ran as early as October 18 or as late as December 3, so every "per 30 days" figure scales the observed change to a 30-day pace. Star counts are from the end of each window.

The pool is the 378 repositories with usable November snapshots from [Awesome Agent Harness](/lists/awesome-agent-harness/), [Awesome Harness Engineering](/lists/awesome-harness-engineering/), [Awesome CLI Coding Agents](/lists/awesome-cli-coding-agents/), [Awesome Agents](/lists/awesome-agents/) and [Awesome Claws](/lists/awesome-claws/). We excluded forks, archived repositories, awesome lists themselves, one repository that no longer resolves on GitHub, and one whose star count reset mid-window. Project descriptions, licenses and releases were read from each repository on December 6, 2026. Benchmark figures are the projects' own claims unless stated otherwise.

Stars measure attention, not quality. See [how to read GitHub star growth](/blog/github-star-growth/) for the caveats, and [how to shortlist GitHub repositories](/blog/how-to-shortlist-github-repositories/) before you adopt anything. We repeat this every month and update the page in place.

## More open-source AI agent guides

- [Most actively developed open-source AI agents](/best/open-source-ai-coding-agents/): ranked by commits, with open-source alternatives to Claude Code
- [Best Claude Code skills](/best/claude-code-skills/): the skill packs worth installing by job, with install commands and licenses
- [Underrated open-source AI agent tools under 2,500 stars](/best/underrated-open-source-ai-agents/)
- [New AI agent repos of 2026 that are already growing](/best/new-open-source-ai-agents/)
- Beyond coding agents: [open-source AI tools](/best/open-source-ai-tools/) for local LLMs, voice cloning, video and scraping, with a separate guide to [local LLM tools](/best/local-llm-tools/)

Browse the full catalogs on [Awesome Agent Harness](/lists/awesome-agent-harness/) and [Awesome CLI Coding Agents](/lists/awesome-cli-coding-agents/), or sort any list by star growth in [repository search](/repos/).
