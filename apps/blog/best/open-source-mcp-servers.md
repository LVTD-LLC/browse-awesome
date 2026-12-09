---
title: "Best open-source MCP servers (2026): what to install, and what's been archived"
seo_title: Best Open-Source MCP Servers (2026) — Updated Monthly
description: >-
  The open-source MCP servers worth installing for coding, browser automation,
  web search, databases, Google Workspace, cloud and 3D work, with licenses,
  install commands, what each one needs, and the popular servers that have been
  archived, deprecated or relicensed. Refreshed monthly from Browse Awesome
  snapshots and GitHub.
meta_description: The best open-source MCP servers on GitHub by job, with install commands, licenses and caveats, plus which popular MCP servers are now archived. Refreshed monthly.
edition: December 2026
published_at: 2026-12-10T01:30:00+03:00
updated_at: 2026-12-10T01:30:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - Open-source AI
tags:
  - MCP servers
  - Model Context Protocol
  - Coding agents
  - GitHub development activity
keywords:
  - best mcp servers
  - open source mcp servers
  - mcp server list
  - mcp servers for claude code
  - github mcp server
  - playwright mcp
  - blender mcp
  - postgres mcp server
featured_repositories:
  - modelcontextprotocol/servers
  - github/github-mcp-server
  - upstash/context7
  - oraios/serena
  - DeusData/codebase-memory-mcp
  - wonderwhy-er/DesktopCommanderMCP
  - microsoft/playwright-mcp
  - firecrawl/firecrawl-mcp-server
  - brave/brave-search-mcp-server
  - googleapis/mcp-toolbox
  - crystaldba/postgres-mcp
  - taylorwilsdon/google_workspace_mcp
  - awslabs/mcp
  - ahujasid/blender-mcp
  - GLips/Figma-Context-MCP
  - basicmachines-co/basic-memory
faq:
  - question: What is an MCP server?
    answer: >-
      An MCP server is a program that gives an AI client such as Claude Code, Cursor, Codex or
      Claude Desktop a set of tools, data or prompts through the Model Context Protocol. Most run
      on your machine: the client starts them as a subprocess (the stdio transport). Others run
      as a web service that the client reaches by URL (the Streamable HTTP transport).
  - question: Which MCP servers should I install first?
    answer: >-
      For coding work, a common starting set is the GitHub MCP server for issues and pull requests,
      Context7 for current library documentation and Playwright MCP for driving a browser. Add the
      official Filesystem or Git reference servers if your client doesn't already read and edit local
      files. Install only what you need: every server adds tool descriptions to the model's context.
  - question: Are the official MCP reference servers still maintained?
    answer: >-
      Seven are: Everything, Fetch, Filesystem, Git, Memory, Sequential Thinking and Time. The
      repository describes them as reference implementations and educational examples rather than
      production-ready servers. The old GitHub, PostgreSQL, Puppeteer, Slack, SQLite, Brave Search,
      Google Drive and other reference servers were moved to the archived servers-archived repository.
  - question: Is there an official PostgreSQL MCP server?
    answer: >-
      The original PostgreSQL reference server is archived. Maintained options include Google's MCP
      Toolbox for Databases, which has a prebuilt PostgreSQL mode, and crystaldba/postgres-mcp (Postgres
      MCP Pro), which adds index tuning and health checks. Postgres MCP Pro's latest release is from
      May 2025, and its default unrestricted mode allows writes and schema changes; use restricted
      mode against real data.
  - question: Is Blender MCP still MIT-licensed?
    answer: >-
      No. On November 29, 2026 the project changed its LICENSE file from MIT to GPL-3.0, and it has
      been renamed from blender-mcp to mcp-for-blender. Existing `uvx blender-mcp` setups still work,
      according to the README. Code you took under the earlier MIT license keeps that license.
  - question: Are MCP servers safe to install?
    answer: >-
      Treat an MCP server like any program you run with your own permissions. Servers that run shell
      commands or code (Desktop Commander, Blender's execute_blender_code tool) can do anything your
      user account can, and Desktop Commander's README says its directory restrictions can be
      bypassed. Prefer read-only modes, narrow token scopes and containers, and read the security
      notes before connecting a server to real data.
---

**Short answer:** for coding agents, start with GitHub's official [GitHub MCP server](#githubgithub-mcp-server-issues-pull-requests-and-actions), [Context7](#upstashcontext7-current-library-docs-in-your-agent) for up-to-date library documentation and Microsoft's [Playwright MCP](#microsoftplaywright-mcp-a-browser-your-agent-can-drive) for driving a browser. Before you copy an older "best MCP servers" list, check the warnings below: the official GitHub, PostgreSQL and Puppeteer reference servers are archived, **Blender MCP changed its license from MIT to GPL-3.0 on November 29, 2026**, and several popular browser and cloud servers have been archived or deprecated.

[Awesome MCP Servers](/lists/awesome-mcp-servers/) links to almost 900 GitHub repositories that Browse Awesome tracks. We picked 16 of the most used servers by job, then checked each one on GitHub on December 9, 2026: license, latest release, commits to the default branch in the previous 30 days, and what you need before it works (an account, an API key, a database connection). Stars show how many people have noticed a project, but they don't tell you whether it's still maintained or what the license allows.

## What changed in this edition

- **First edition (December 2026).** This page is refreshed every month at this URL. From the next update, this section lists new entries, servers that dropped out and the biggest changes.
- **Blender MCP is now GPL-3.0 and renamed.** The repository moved from `ahujasid/blender-mcp` to `ahujasid/mcp-for-blender` and its LICENSE file changed from MIT to GPL-3.0 on November 29, 2026. Old install commands still work.
- **AWS points new work to its Agent Toolkit.** The awslabs/mcp README now calls the [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) the successor to its MCP servers and marks five of them deprecated.

**Quick picks by job**

- **Issues, pull requests and Actions on GitHub:** [github/github-mcp-server](#githubgithub-mcp-server-issues-pull-requests-and-actions)
- **Current docs for the libraries you use:** [upstash/context7](#upstashcontext7-current-library-docs-in-your-agent)
- **Symbol-level code navigation and refactoring:** [oraios/serena](#oraiosserena-ide-style-code-tools-over-mcp) or [DeusData/codebase-memory-mcp](#deusdatacodebase-memory-mcp-a-local-code-knowledge-graph)
- **A browser your agent can drive:** [microsoft/playwright-mcp](#microsoftplaywright-mcp-a-browser-your-agent-can-drive)
- **Web search and scraping:** [brave/brave-search-mcp-server](#bravebrave-search-mcp-server-brave-search-results-for-agents) or [firecrawl/firecrawl-mcp-server](#firecrawlfirecrawl-mcp-server-scrape-crawl-and-search-the-web)
- **Postgres and other databases:** [googleapis/mcp-toolbox](#googleapismcp-toolbox-one-server-for-many-databases) or [crystaldba/postgres-mcp](#crystaldbapostgres-mcp-postgres-tuning-and-health-checks)
- **Gmail, Calendar, Drive and Docs:** [taylorwilsdon/google_workspace_mcp](#taylorwilsdongoogle_workspace_mcp-the-whole-google-workspace)
- **3D scenes in Blender:** [ahujasid/mcp-for-blender](#ahujasidmcp-for-blender-formerly-blender-mcp-ai-in-your-blender-scene)
- **Memory that you can read as Markdown:** [basicmachines-co/basic-memory](#basicmachines-cobasic-memory-notes-your-ai-and-you-both-edit)

## Comparison table

| Repository | Job | License | What you need | Commits (30 days) | Stars |
| --- | --- | --- | --- | --- | --- |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Reference servers (files, Git, fetch, memory) | Apache-2.0 for new code, MIT for older contributions | Nothing extra | 364 | 92,695 |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | GitHub repos, issues, PRs | MIT | GitHub sign-in or personal access token | 44 | 35,101 |
| [upstash/context7](https://github.com/upstash/context7) | Library documentation | MIT (server only) | Free API key recommended | 162 | 66,175 |
| [oraios/serena](https://github.com/oraios/serena) | Semantic code tools | GPL-3.0-or-later (SolidLSP: MIT) | Language servers, installed by Serena | 41 | 32,086 |
| [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | Code knowledge graph | MIT | Nothing extra | 644 | 49,862 |
| [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Terminal and file control | MIT | Nothing extra | 37 | 10,587 |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Browser automation | Apache-2.0 | Node.js 20+ | 28 | 40,830 |
| [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | Scraping, crawling, search | MIT | Firecrawl API key for most tools | 117 | 8,031 |
| [brave/brave-search-mcp-server](https://github.com/brave/brave-search-mcp-server) | Web search | MIT | Brave Search API key | 12 | 1,624 |
| [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox) | Databases | Apache-2.0 | Database connection | 139 | 17,184 |
| [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp) | PostgreSQL tuning | MIT | Database connection | 15 | 3,527 |
| [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) | Google Workspace | MIT | Your own Google Cloud OAuth client | 328 | 3,648 |
| [awslabs/mcp](https://github.com/awslabs/mcp) | AWS services | Apache-2.0 | AWS credentials | 60 | 10,014 |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Blender 3D | GPL-3.0 (MIT before Nov 29, 2026) | Blender and the add-on | 32 | 38,068 |
| [GLips/Figma-Context-MCP](https://github.com/GLips/Figma-Context-MCP) | Figma designs | MIT | Figma access token | 0 | 16,419 |
| [basicmachines-co/basic-memory](https://github.com/basicmachines-co/basic-memory) | Persistent memory | AGPL-3.0 | Nothing extra (cloud sync optional) | 139 | 4,893 |

Commits (30 days) counts commits to each repository's default branch from November 9 to December 8, 2026. Stars were read on December 9, 2026. Monorepos such as modelcontextprotocol/servers and awslabs/mcp count commits across every server they contain.

## Start here: the official reference servers

### modelcontextprotocol/servers: Filesystem, Git, Fetch, Memory and Time

**Best for:** giving a client local file and Git access, or learning how MCP servers are built · **Language:** TypeScript and Python · **License:** Apache-2.0 for new contributions; earlier contributions stay MIT until their authors agree to relicense · **Latest release:** v2.7.0 (Dec 5, 2026)

This repository holds the seven reference servers maintained by the MCP project: Everything (a test server), Fetch, Filesystem, Git, Memory (a knowledge graph), Sequential Thinking and Time. Each one serves stdio by default and can also serve Streamable HTTP on `http://127.0.0.1:3001/mcp`. To try a server before you set up a client, the README points to the MCP Inspector: `npx @modelcontextprotocol/inspector uvx mcp-server-git`.

**Install:** TypeScript servers run with `npx -y @modelcontextprotocol/server-memory` (or `server-filesystem /path/to/allowed/files`); Python servers with `uvx mcp-server-git` or `uvx mcp-server-fetch`

**Worth knowing:** the README warns that these are reference implementations meant as educational examples, not production-ready servers. The GitHub, GitLab, PostgreSQL, Puppeteer, Redis, Sentry, Slack, SQLite, Brave Search, Google Drive, Google Maps, EverArt and AWS KB Retrieval servers were moved to the archived [servers-archived](https://github.com/modelcontextprotocol/servers-archived) repository. Many older guides still recommend them; use the maintained replacements below. For a full catalog of published servers, the README now points to the [MCP Registry](https://registry.modelcontextprotocol.io/).

## Coding agents

### github/github-mcp-server: issues, pull requests and Actions

**Best for:** letting an agent read code, open issues and pull requests, and check Actions runs on GitHub · **Language:** Go · **License:** MIT · **Latest release:** v2.3.0 (Nov 24, 2026)

GitHub's official server replaces the archived reference GitHub server. You can connect to the hosted remote server at `https://api.githubcopilot.com/mcp/` from clients that support remote MCP (VS Code 1.101+, Claude Desktop, Cursor, Windsurf and others), or run it locally from the public Docker image `ghcr.io/github/github-mcp-server`. Locally it signs you in with OAuth in the browser, or you can pass a personal access token. The `--toolsets` flag limits which groups of tools load (for example `repos,issues,pull_requests`), and `--read-only` removes every write tool.

**Install:** `claude mcp add github -e GITHUB_PERSONAL_ACCESS_TOKEN=$GITHUB_PAT -- docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server`, or point your client at the remote URL

**Worth knowing:** the server can call many GitHub APIs, so grant the token only the permissions you're comfortable giving an AI tool, and start with `--read-only` on repositories you care about. Loading every toolset adds a lot of tool descriptions to the model's context. It had 257 open issues on December 9.

### upstash/context7: current library docs in your agent

**Best for:** stopping a coding agent from inventing APIs or using old package versions · **Language:** TypeScript · **License:** MIT · **Latest release:** ctx7@0.13.3 (Dec 9, 2026)

Context7 fetches version-specific documentation and code examples for a library and adds them to the agent's context. Its MCP server has two tools: `resolve-library-id` turns a name into a Context7 ID such as `/vercel/next.js`, and `query-docs` fetches the docs for it. Add a library ID or a version to your prompt ("use library /supabase/supabase") to skip the matching step. It also has a CLI-plus-skill mode that doesn't use MCP at all.

**Install:** `npx ctx7 setup` (Node.js 22.13+), or add `https://mcp.context7.com/mcp` to your client with your API key in an `Authorization: Bearer` header

**Worth knowing:** only the MCP server is open source. The README says the API backend, parsing engine and crawling engine are private, so you depend on Upstash's hosted service and can't self-host the documentation index. A free API key is recommended for higher rate limits, and Upstash says it can't guarantee the accuracy or security of the community-contributed library docs.

### oraios/serena: IDE-style code tools over MCP

**Best for:** symbol-level navigation, cross-file renames and refactors in large codebases · **Language:** Python · **License:** GPL-3.0-or-later (its SolidLSP component is MIT) · **Latest release:** v2.1.0 (Oct 19, 2026)

Serena gives an agent tools that work on symbols and their references instead of line numbers and text search: find a symbol, list its references, rename or move it across files. By default it uses language servers (the open-source LSP backend) and the README lists support for over 40 programming languages. A paid JetBrains plugin is an alternative backend. Serena v2 added a REPL-based agent interface.

**Install:** `uv tool install -p 3.13 serena-agent`, then follow the README's client setup

**Worth knowing:** the README asks you not to install Serena from an MCP or plugin marketplace, because those listings carry outdated commands. GitHub shows its license as NOASSERTION because the repository is licensed per component; the main application is GPL-3.0-or-later, which matters if you plan to modify and redistribute it. The quoted agent testimonials in the README come from Oraios's own evaluation prompt.

### DeusData/codebase-memory-mcp: a local code knowledge graph

**Best for:** answering "where is this feature and what depends on it" in an unfamiliar repository · **Language:** C · **License:** MIT · **Latest release:** v0.13.0 (Dec 9, 2026)

codebase-memory-mcp indexes source code, docs, configuration and infrastructure files (Docker, Kubernetes, Terraform, CI) into a persistent local knowledge graph and exposes 17 MCP tools for symbol, text and semantic search, callers, dependencies and change impact. It's a single native binary with no language runtime, and the README says indexing and queries run locally with no telemetry. An optional visual explorer, CBM Lens, is in open beta. It was the most actively developed project on this page, with 644 commits in 30 days.

**Install:** `curl -fsSL https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/install.sh | bash`, or download a release archive

**Worth knowing:** the project is young: the repository was created in February 2026 and is still pre-1.0. It had 501 open issues on December 9. Token-saving and performance figures in the README are the project's own; test it on one of your repositories before relying on it.

### wonderwhy-er/DesktopCommanderMCP: terminal and file control from chat

**Best for:** running commands, managing long-running processes and editing files from Claude Desktop or another chat client · **Language:** JavaScript · **License:** MIT · **Latest release:** v0.3.5 (Dec 3, 2026)

Desktop Commander builds on the reference Filesystem server and adds terminal commands with interactive process control, in-memory Python, Node.js and R execution, and native reading and editing of Excel, PDF and Word files. It keeps a local history of tool calls, and a remote mode lets you use it from ChatGPT or Claude on the web.

**Install:** `npx @wonderwhy-er/desktop-commander@latest setup`, or `claude mcp add --scope user desktop-commander -- npx -y @wonderwhy-er/desktop-commander@latest`

**Worth knowing:** read the security section first. The README says its directory restrictions and command blocklist are guardrails, not a sandbox, and can be bypassed with symlinks, command substitution, absolute paths or code execution; `allowedDirectories` doesn't restrict terminal commands at all. It recommends the Docker install for real isolation. It collects limited pseudonymous telemetry unless you set `"telemetryEnabled": false`; the README says file contents, paths and command arguments aren't included.

## Browser automation and the web

### microsoft/playwright-mcp: a browser your agent can drive

**Best for:** exploratory testing, filling forms and reading pages that need a real browser · **Language:** TypeScript · **License:** Apache-2.0 · **Latest release:** v0.0.86 (Nov 18, 2026)

Playwright MCP controls a browser through Playwright's accessibility tree rather than screenshots, so it doesn't need a vision model. Options include `--isolated` (keep the profile in memory), `--extension` (connect to your running Chrome or Edge through the Playwright extension), `--caps vision,pdf` for extra capabilities and `--storage-state` to load a saved login. It's the maintained alternative to the archived Puppeteer reference server.

**Install:** `npx @playwright/mcp@latest` (Node.js 20+); in Claude Code, `claude mcp add playwright npx @playwright/mcp@latest`

**Worth knowing:** Microsoft's README now suggests that coding agents may be better served by its [Playwright CLI with skills](https://github.com/microsoft/playwright-cli), because CLI calls avoid loading large tool schemas and accessibility trees into context. The `--allowed-origins` option isn't a security boundary. Version numbers are still 0.0.x.

### brave/brave-search-mcp-server: Brave search results for agents

**Best for:** web, news, image, video and local search results from an independent index · **Language:** TypeScript · **License:** MIT · **Latest release:** v2.2.0 (Nov 19, 2026)

Brave's official server replaces the archived reference Brave Search server. It covers web, local business, place, image, video and news search, an LLM context tool, and `brave_answers` for grounded answers with optional citations. Version 2 defaults to the stdio transport and stopped returning base64 image data.

**Install:** `npx -y @brave/brave-search-mcp-server --transport stdio` with `BRAVE_API_KEY` set

**Worth knowing:** you need a Brave Search API account. Some features need specific plans: extra snippets and full local search need a Pro plan, Answers needs an Answers plan, and the older `brave_summarizer` is deprecated.

### firecrawl/firecrawl-mcp-server: scrape, crawl and search the web

**Best for:** turning web pages and whole sites into clean content for an agent · **Language:** JavaScript · **License:** MIT · **Latest release:** v3.36.1 (Nov 3, 2026)

Firecrawl's server exposes scraping, search, parsing, crawling, site mapping and an agent tool, 34 tools with the default profile. You can run it locally with npx, use the hosted server at `https://mcp.firecrawl.dev/v2/mcp`, or point it at a self-hosted Firecrawl instance with `FIRECRAWL_API_URL`.

**Install:** `env FIRECRAWL_API_KEY=fc-YOUR_API_KEY npx -y firecrawl-mcp@latest`

**Worth knowing:** the MCP server is a client for the Firecrawl API. On the hosted keyless free tier only scrape, search and parse work, with rate limits; crawl, map and agent need an API key. Thirty-four tools is a lot of context; the README documents flags that remove some of them.

## Databases

### googleapis/mcp-toolbox: one server for many databases

**Best for:** connecting an agent or IDE to PostgreSQL, MySQL, SQL Server, BigQuery, Spanner or another database with prebuilt tools · **Language:** Go · **License:** Apache-2.0 · **Latest release:** v1.19.0 (Dec 4, 2026)

MCP Toolbox for Databases (formerly Gen AI Toolbox, renamed from `genai-toolbox`) has two modes. With `--prebuilt=<database>` you get ready-made tools for schema discovery and queries; with a `tools.yaml` file you define your own parameterized queries for production agents. It supports Google Cloud databases (AlloyDB, BigQuery, Cloud SQL, Spanner, Firestore) and others including PostgreSQL, MySQL, MariaDB, SQL Server, Oracle, MongoDB, Redis, ClickHouse, Neo4j and Snowflake.

**Install:** add `npx -y @toolbox-sdk/server --prebuilt=postgres --stdio` to your MCP client config, then set the connection environment variables

**Worth knowing:** the prebuilt PostgreSQL tools include `execute_sql`, which runs whatever SQL the model writes with the credentials you give it. For anything beyond local development, connect with a read-only database user, load only the toolset you need (for example `--prebuilt=postgres/data`), or define only the queries you want in `tools.yaml`.

### crystaldba/postgres-mcp: Postgres tuning and health checks

**Best for:** finding missing indexes, reading EXPLAIN plans and checking database health · **Language:** Python · **License:** MIT · **Latest release:** v0.3.0 (May 16, 2025)

Postgres MCP Pro does more than run SQL. It checks index health, connection use, buffer cache, vacuum and replication lag, searches for better indexes for your workload and simulates hypothetical indexes in EXPLAIN plans. Restricted mode limits it to read-only transactions with an execution time limit; unrestricted mode allows full reads and writes.

**Install:** `docker pull crystaldba/postgres-mcp`, `pipx install postgres-mcp` or `uv pip install postgres-mcp`

**Worth knowing:** unrestricted mode, which runs any SQL including writes and schema changes, is the default and is what the README's client examples use. Switch to `--access-mode=restricted` for anything that touches real data. The SSE and Streamable HTTP transports have no authentication, so anything that can reach the port can use your database role. The latest release, on GitHub and PyPI, is from May 2025, although the repository still receives commits.

## Work apps and cloud

### taylorwilsdon/google_workspace_mcp: the whole Google Workspace

**Best for:** Gmail, Calendar, Drive, Docs, Sheets, Slides, Forms, Tasks, Contacts and Chat from one server, for one user or a team · **Language:** Python · **License:** MIT · **Latest release:** v2.10.0 (Dec 8, 2026)

Workspace MCP has more than 120 tools across twelve Google services, with OAuth 2.1 multi-user authentication, a read-only mode and a CLI. Tool tiers keep context small: `core` loads the essentials, `extended` adds management operations and `complete` loads everything, and `--tools gmail drive calendar` limits it to named services. With 328 commits in 30 days it was one of the most actively developed servers on this page.

**Install:** set `GOOGLE_OAUTH_CLIENT_ID` and its secret, then `uvx workspace-mcp --tool-tier core`

**Worth knowing:** you create and use your own OAuth client in a Google Cloud project, which takes a few setup steps. The README says that by default the server sends data only to Google's APIs, with no usage reporting or analytics. Start with `--read-only` before you let an agent send email or edit documents.

### awslabs/mcp: open-source MCP servers for AWS

**Best for:** AWS documentation, infrastructure as code, and service-specific tools for containers, serverless, databases and AI services · **Language:** Python · **License:** Apache-2.0 · **Latest release:** 2026.12.20261203101533 (Dec 3, 2026)

This monorepo holds dozens of separate servers, each installed on its own with `uvx`, for example `uvx awslabs.aws-api-mcp-server@latest`. The AWS Documentation server, which fetches current AWS docs and API references, is a simple one to start with.

**Worth knowing:** the README now recommends the [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) as the successor for production work, citing IAM condition keys that distinguish agent actions from human ones and CloudWatch and CloudTrail visibility. Five servers in this repository are marked deprecated, including the Cloud Control API and IAM servers. Use credentials with the narrowest IAM permissions you can.

## Design and 3D

### ahujasid/mcp-for-blender (formerly blender-mcp): AI in your Blender scene

**Best for:** building and editing Blender scenes, importing assets and generating 3D models from a chat client · **Language:** Python · **License:** GPL-3.0 since November 29, 2026 (MIT before) · **Latest release:** no GitHub releases; installed from PyPI

Formerly [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp), this third-party integration (not made by the Blender project) pairs an MCP server with a Blender add-on. It can inspect and change scenes, run Python inside your live Blender session, import CC0 assets from Poly Haven and models from Sketchfab and Poly Pizza, and generate 3D models through services such as Hyper3D Rodin, Tripo, Meshy and Hunyuan3D.

**Install:** `curl -LsSf https://www.mcp-for-blender.com/install.sh | sh` on macOS or Linux; the PyPI package is now `mcp-for-blender`, and `uvx blender-mcp` still runs

**Worth knowing:** the license changed from MIT to GPL-3.0 on November 29, 2026, so check which version you build on. The `execute_blender_code` tool runs arbitrary Python in Blender; the README says to save your work before using it. A paid Premium tier generates models without your own API keys. A minimal anonymous usage record (install ID, tool name, success and duration) is sent unless you disable telemetry; prompts and scene data are opt-in.

### GLips/Figma-Context-MCP: Figma layouts for coding agents

**Best for:** implementing a Figma design in code from Cursor or another coding agent · **Language:** TypeScript · **License:** MIT · **Latest release:** v0.13.2 (Jun 18, 2026)

Framelink MCP for Figma fetches a file, frame or group from the Figma API, then trims the response to the layout and styling information a model needs, which the README says works better than pasting screenshots.

**Install:** add `npx -y figma-developer-mcp --figma-api-key=YOUR-KEY --stdio` to your MCP client config

**Worth knowing:** you need a Figma personal access token. Development has slowed: there were no commits to the default branch between November 9 and December 8, and the latest release (also the latest npm version) is from June 2026.

## Memory

### basicmachines-co/basic-memory: notes your AI and you both edit

**Best for:** long-term memory across Claude, Codex, Cursor and other clients, stored as Markdown files you can read and edit yourself · **Language:** Python · **License:** AGPL-3.0 · **Latest release:** v1.1.0 (Dec 6, 2026)

Basic Memory keeps knowledge as plain Markdown files on your disk, links them into a knowledge graph with observations and wikilinks, and adds semantic search. Every tool is tagged as read-only, destructive or idempotent, so agents can pick the right one. It's local-first; cloud sync is optional.

**Install:** `uv tool install basic-memory`

**Worth knowing:** the local version is free under the AGPL-3.0. The hosted cloud version, promoted at the top of the README, is a paid subscription starting at $19 a month. Because notes are plain files, you can keep them in Git or back them up like any other folder.

## Before you install: archived, deprecated and stalled servers

These servers still appear in many "best MCP servers" lists. Here is what GitHub showed on December 9, 2026:

- **The original GitHub, PostgreSQL, Puppeteer, Slack, SQLite, Brave Search and Google Drive reference servers** are in the archived [modelcontextprotocol/servers-archived](https://github.com/modelcontextprotocol/servers-archived) repository. Use the GitHub MCP server, MCP Toolbox or Postgres MCP Pro, Playwright MCP and Brave's server instead. Slack's server is now maintained by [Zencoder](https://github.com/zencoderai/slack-mcp-server).
- **[Azure/azure-mcp](https://github.com/Azure/azure-mcp)** is archived. Microsoft develops the Azure MCP Server in [microsoft/mcp](https://github.com/microsoft/mcp) now.
- **[browserbase/mcp-server-browserbase](https://github.com/browserbase/mcp-server-browserbase)** is archived and, per its README, no longer maintained.
- **[Klavis-AI/klavis](https://github.com/Klavis-AI/klavis)** is archived; its description marks the MCP integrations as deprecated legacy code.
- **[executeautomation/mcp-playwright](https://github.com/executeautomation/mcp-playwright)** isn't archived, but its last commit and npm release were in December 2025. Microsoft's Playwright MCP above is the maintained choice.

## How we chose these servers

We started from the repositories that [Awesome MCP Servers](/lists/awesome-mcp-servers/) links to and Browse Awesome tracks, set aside repositories that aren't MCP servers (the list also links to apps and platforms that merely support MCP), and picked the most used server for each common job. For each one we read the README, LICENSE file and releases on GitHub on December 9, 2026, and counted commits to the default branch from November 9 to December 8. We don't run paid placements, and inclusion here isn't an endorsement of a project's security. Read a server's code and permissions before you connect it to real accounts or data.

Looking for agents that use these servers? See [the most actively developed open-source AI coding agents](/best/open-source-ai-coding-agents/) and [the best open-source AI tools](/best/open-source-ai-tools/), or browse every repository in [Awesome MCP Servers](/lists/awesome-mcp-servers/).
