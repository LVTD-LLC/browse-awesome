---
title: "Claude Code memory (2026): built-in memory vs the best memory plugins and MCP servers"
seo_title: Claude Code Memory Tools (2026) — Built-In vs Plugins, Updated Monthly
description: >-
  How Claude Code remembers between sessions with CLAUDE.md and auto memory, and
  when a memory plugin or MCP server is worth adding. For claude-mem, MCP Memory
  Service, AgentMemory, Basic Memory, MemPalace and the reference memory server:
  where memories are stored, what runs without you asking, and what it costs.
meta_description: Claude Code's built-in memory (CLAUDE.md and auto memory) compared with claude-mem, MCP Memory Service, Basic Memory and other memory tools, including where each stores data and what it runs.
edition: December 2026
published_at: 2026-12-18T02:00:00+03:00
updated_at: 2026-12-18T02:00:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - AI agents
tags:
  - Claude Code memory
  - Claude Code plugins
  - MCP servers
  - Coding agents
keywords:
  - claude code memory
  - claude code memory plugin
  - best claude code memory
  - claude code auto memory
  - claude-mem
  - claude code persistent memory
  - mcp memory server
featured_repositories:
  - thedotmack/claude-mem
  - doobidoo/mcp-memory-service
  - rohitg00/agentmemory
  - basicmachines-co/basic-memory
  - MemPalace/mempalace
  - modelcontextprotocol/servers
faq:
  - question: Does Claude Code have memory between sessions?
    answer: >-
      Yes, in two built-in forms. CLAUDE.md files hold instructions you write, and Claude Code loads
      them at the start of every session. Auto memory, on by default in local sessions, holds notes
      Claude writes itself in ~/.claude/projects/<project>/memory/, and the first 200 lines or 25KB of
      its MEMORY.md index load at the start of each session. Each session still starts with a fresh
      context window; only these files carry over.
  - question: Where does Claude Code store its memory?
    answer: >-
      CLAUDE.md files live where you put them: ./CLAUDE.md or ./.claude/CLAUDE.md for a project,
      ~/.claude/CLAUDE.md for all your projects, and ./CLAUDE.local.md for personal project notes.
      Auto memory lives in ~/.claude/projects/<project>/memory/, one directory per Git repository,
      shared by all of its worktrees. You can move it with the autoMemoryDirectory setting.
  - question: How do I turn off Claude Code auto memory?
    answer: >-
      Open /memory in a session and use the auto memory toggle, which saves autoMemoryEnabled to
      ~/.claude/settings.json. To turn it off for one project, set "autoMemoryEnabled": false in that
      project's settings file. To turn it off with an environment variable, set
      CLAUDE_CODE_DISABLE_AUTO_MEMORY=1.
  - question: Do I need a memory plugin for Claude Code?
    answer: >-
      Usually not to start. CLAUDE.md and auto memory cover project rules, your preferences and the
      corrections you give Claude. A plugin such as claude-mem or MCP Memory Service adds automatic
      capture of what happened in each session and search over that history. That's useful on long
      projects, but it means hooks that run on every session, a local service and, for claude-mem, model
      calls on your Claude plan.
  - question: Is claude-mem free?
    answer: >-
      The plugin is open source under Apache-2.0 and stores memory locally in ~/.claude-mem. By default
      its observer uses Claude Haiku through your Claude subscription, so it uses up part of your plan's
      allowance. Cloud sync is optional and costs $12 a month after a 30-day trial, and anonymous usage
      analytics are on until you run npx claude-mem telemetry disable.
  - question: What happens to old Claude Code sessions?
    answer: >-
      Claude Code deletes session transcripts after cleanupPeriodDays, which defaults to 30 days, and
      they disappear from /resume. Auto memory files are excluded from that cleanup and stay until you or
      Claude edit or delete them. If you want to search old conversations, raise cleanupPeriodDays or
      use a tool that copies transcripts into its own store, such as MemPalace.
---

**Short answer:** start with what Claude Code already has. Put the rules you'd otherwise repeat in a [`CLAUDE.md`](#claudemd-instructions-you-write) file, and leave [auto memory](#auto-memory-notes-claude-writes-itself) on so Claude keeps notes on your preferences and corrections. Add a memory tool only for a specific gap: [claude-mem](#thedotmackclaude-mem-automatic-capture-with-a-second-agent) or [MCP Memory Service](#doobidoomcp-memory-service-local-capture-without-an-observer-model) if you want every session captured and searchable, [Basic Memory](#basicmachines-cobasic-memory-notes-as-markdown-files-you-can-edit) if you want notes you can read and edit yourself, and [AgentMemory](#rohitg00agentmemory-one-memory-for-claude-code-and-codex) if you switch between Claude Code and Codex.

Most "Claude Code memory" lists rank memory tools by stars. Stars say nothing about whether a tool runs hooks on every session, sends your activity to a model, or keeps memories somewhere you can't easily read. This guide starts with the built-in memory, then compares the add-ons on the things that decide whether you want them on your machine: where memories are stored, what runs without you asking, and what it costs.

We read Anthropic's [Claude Code memory documentation](https://code.claude.com/docs/en/memory) and settings reference, and the README and docs of each project below on GitHub, on December 17, 2026. We did not benchmark recall quality; where a project publishes benchmark numbers, they are its own claims.

## What changed in this edition

- **First edition (December 2026).** This page is refreshed every month at this URL. From the next update, this section lists new entries, tools that dropped out and the biggest changes.
- **The built-in memory now does part of what plugins were built for.** Auto memory writes notes about your preferences, corrections and ongoing work without any setup. Plugins still add things it doesn't do: a full record of what Claude did in each session, and search across it.

**Quick picks by need**

- **Rules Claude should follow every session:** [CLAUDE.md](#claudemd-instructions-you-write)
- **Claude remembering your preferences and corrections:** [auto memory](#auto-memory-notes-claude-writes-itself)
- **Keeping CLAUDE.md current:** [claude-md-management](#keeping-claudemd-current-the-claude-md-management-plugin)
- **Every session captured and searchable, with a web viewer:** [claude-mem](#thedotmackclaude-mem-automatic-capture-with-a-second-agent)
- **Automatic capture that stays on your machine:** [MCP Memory Service](#doobidoomcp-memory-service-local-capture-without-an-observer-model)
- **One memory across Claude Code and Codex:** [AgentMemory](#rohitg00agentmemory-one-memory-for-claude-code-and-codex)
- **Notes you can open in an editor or Obsidian:** [Basic Memory](#basicmachines-cobasic-memory-notes-as-markdown-files-you-can-edit)
- **Searching old conversations word for word:** [MemPalace](#mempalacemempalace-a-searchable-archive-of-past-sessions)
- **The smallest possible add-on:** [the reference memory server](#the-reference-memory-server-a-knowledge-graph-in-one-file)

## Comparison table

| Tool | What it remembers | Where it's stored | Runs without you asking? | Needs | License |
| --- | --- | --- | --- | --- | --- |
| CLAUDE.md | Instructions you write | Markdown files in your project and `~/.claude/` | Loads every session | Nothing | Built in |
| Auto memory | Claude's notes on you and the project | `~/.claude/projects/<project>/memory/` | Loads the index every session; Claude decides what to save | Nothing; on by default locally | Built in |
| claude-mem | Observations and summaries of every session | SQLite in `~/.claude-mem/` | Yes: hooks on session start, prompts and tool use, plus a local worker | Node.js; Bun (installed for you); model calls on your Claude plan by default | Apache-2.0 |
| MCP Memory Service | Session summaries, decisions, errors | Local SQLite (or Cloudflare if you choose) | Yes, with its plugin: hooks on session start, prompts, turn end and session end | Python via `uvx`, Node.js | Apache-2.0 |
| AgentMemory | Session events from several agents | `~/.agentmemory/` on a local server | Yes, with its plugin: 12 hooks | Node.js 20+; a server you start | Apache-2.0 |
| Basic Memory | Notes Claude and you write | Markdown in `~/basic-memory`, plus a SQLite index | Only with its optional plugin | Python via `uvx` | AGPL-3.0 |
| MemPalace | Your conversations, verbatim | ChromaDB by default | No, unless you wire its hooks | Python | MIT |
| Reference memory server | Entities, relations and facts | One JSONL file | No | Node.js | MIT / Apache-2.0 |

"Runs without you asking" means hooks: commands Claude Code runs on events such as the start of a session or a tool call. Tools without hooks only act when Claude decides to call one of their MCP tools.

## Built-in memory: start here

Each Claude Code session starts with a fresh context window. Two kinds of files carry knowledge from one session to the next, and you don't need to install anything for either.

### CLAUDE.md: instructions you write

**Best for:** build commands, conventions and "always do X" rules · **Set up:** run `/init` in a project, or create the file yourself

You write `CLAUDE.md` files, and Claude Code loads them at the start of every session. A project file lives at `./CLAUDE.md` or `./.claude/CLAUDE.md` and is shared with your team through Git; `~/.claude/CLAUDE.md` applies to all your projects; `./CLAUDE.local.md` is for personal project notes you keep out of Git. `/init` writes a first version from your codebase, and if a file already exists it suggests improvements instead of overwriting it. Claude can also read an existing `AGENTS.md` instead.

**Worth knowing:** Anthropic's docs suggest keeping each file under 200 lines, because longer files use more context and are followed less reliably. `CLAUDE.md` is context, not enforcement: Claude reads it and tries to follow it. To block an action no matter what Claude decides, use a hook. Instructions that matter only for part of the codebase can go in path-scoped rules in `.claude/rules/`, which load only when Claude works with matching files.

### Auto memory: notes Claude writes itself

**Best for:** your preferences, the corrections you give Claude and context it can't get from the code · **Set up:** nothing; it's on by default in local sessions

As it works, Claude saves notes in `~/.claude/projects/<project>/memory/`: a `MEMORY.md` index with one line per memory, and one Markdown file per memory. Anthropic's docs list four kinds of notes: who you are and how you work, corrections and approaches you've confirmed, ongoing work and decisions, and where to find things outside the project. Claude skips anything it can work out from the code or Git history. The first 200 lines or 25KB of `MEMORY.md` load at the start of each session; the other files are read only when Claude needs them.

The memory directory is per Git repository, so all worktrees of a repository share it. When you ask Claude to "remember" something, it goes to auto memory; ask it to "add this to CLAUDE.md" if you want it in the file your team shares.

**Worth knowing:** these are plain Markdown files. Run `/memory` to open them, edit or delete what you don't want, or turn auto memory off (the toggle saves `autoMemoryEnabled` to `~/.claude/settings.json`; `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` also works). Claude Code deletes old session transcripts after 30 days by default (the `cleanupPeriodDays` setting), but memory files are excluded from that cleanup.

### Keeping CLAUDE.md current: the claude-md-management plugin

**Best for:** projects whose `CLAUDE.md` has drifted from the code · **Install:** `/plugin install claude-md-management@claude-plugins-official`

Anthropic's own plugin adds two tools: a `claude-md-improver` skill that audits your `CLAUDE.md` files against the current codebase when you ask, and a `/revise-claude-md` command that writes what you learned in the current session into `CLAUDE.md`. It has no hooks, so it does nothing until you use it. Review its edits before you commit them, because every line in `CLAUDE.md` is loaded into every session. More plugins are compared in [our Claude Code plugins guide](/best/claude-code-plugins/).

## Plugins that capture every session

These tools go further than auto memory: they record what happens in each session automatically and let Claude search that history later. That takes hooks that run on every session and a local service in the background, so know what each one runs before installing it.

### thedotmack/claude-mem: automatic capture with a second agent

**Best for:** long projects where you want Claude to start each session knowing what happened in the last ones, and a web viewer to browse it · **Install:** `/plugin marketplace add thedotmack/claude-mem`, then `/plugin install claude-mem`, or `npx claude-mem install` · **License:** Apache-2.0 · **Latest release:** v17.13.0 (Dec 16, 2026) · **Source:** [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)

claude-mem is the most-starred project in this guide (123,243 stars on December 17). Its hooks pass each tool call (what Claude reads, edits and runs) to a small local worker. A second agent, the "observer", turns that activity into short observations and writes a summary when the session ends. From your second session in a project, Claude starts with a compact index of past observations and fetches details through three MCP search tools only when it needs them. Everything is stored in a SQLite database at `~/.claude-mem/claude-mem.db`, and the worker serves a viewer on localhost.

**Worth knowing:** the observer is a model. By default it uses Claude Haiku on your Claude subscription, so capture uses part of your plan's allowance (it pauses by default when the allowance is nearly used up). You can switch it to Codex, Gemini, OpenRouter or any OpenAI-compatible endpoint. Anonymous usage analytics are on by default; `npx claude-mem telemetry disable` turns them off. Wrap anything sensitive in `<private>` tags to keep it out of automatic capture. Cloud sync is optional ($12 a month after a 30-day trial). It needs Node.js 20.19+ or 22.12+ and installs Bun for you. Note that `npm install -g claude-mem` installs only the library, not the hooks.

### doobidoo/mcp-memory-service: local capture without an observer model

**Best for:** automatic session memory that stays in a local database · **Install:** `/plugin marketplace add doobidoo/mcp-memory-service-claude-plugin`, then `/plugin install mcp-memory-service@mcp-memory-service-claude-plugin` · **License:** Apache-2.0 · **Latest release:** v13.4.0 (Dec 15, 2026) · **Source:** [doobidoo/mcp-memory-service](https://github.com/doobidoo/mcp-memory-service)

The plugin bundles an MCP server with memory tools and four kinds of hooks. When a session starts, it runs `git` in your project to recognise it (branch, recent commits, status, remote URL) and loads matching memories. On each prompt it checks whether earlier work looks relevant and searches if so. When Claude finishes a turn, it reads the transcript and stores exchanges that look like a decision, an error or a lesson; when the session ends, it stores a summary. Memories go into a local SQLite database, and embeddings for semantic search are computed locally with ONNX.

**Worth knowing:** the hooks are Node.js scripts, and the server runs through `uvx`, so you need both Node.js and Python tooling. It talks to the memory service at `http://127.0.0.1:8000` by default; if you point it at another machine, or set the storage backend to Cloudflare or hybrid, your session content leaves your computer. If you only want the memory tools without automatic capture, `claude mcp add memory -- memory server` after a `pip install` is enough.

### rohitg00/agentmemory: one memory for Claude Code and Codex

**Best for:** people who switch between coding agents and want one shared memory · **Install:** start the server with `npx -y @agentmemory/agentmemory@latest`, then `/plugin marketplace add rohitg00/agentmemory` and `/plugin install agentmemory` · **License:** Apache-2.0 · **Latest release:** v0.9.37 (Dec 16, 2026) · **Source:** [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory)

AgentMemory runs a local memory server, and its plugins for Claude Code (12 hooks plus an MCP server, per its README) and Codex write to the same store, so a decision saved in one agent can be recalled in the other. Search works without any API key using keyword (BM25) ranking; setting `EMBEDDING_PROVIDER=local` adds on-device semantic search. The API listens on `localhost:3111` and a live viewer on `localhost:3113`, both bound to loopback by default, and configuration lives in `~/.agentmemory/.env`.

**Worth knowing:** the server has to be running for the hooks to do anything, so it's one more process to keep alive. It's younger than claude-mem and moves fast (version 0.9.x, with frequent releases). If you wire its MCP server through `~/.claude.json` instead of `/plugin install`, the README notes you'll have to point the hook scripts at absolute paths yourself; `agentmemory connect claude-code --with-hooks` does that for you.

## Memory you control by hand

These tools don't capture sessions on their own unless you add their hooks. Claude reads and writes memory through MCP tools when it decides to, or when you ask.

### basicmachines-co/basic-memory: notes as Markdown files you can edit

**Best for:** a knowledge base that you and Claude both write, in plain files you own · **Install:** `claude mcp add basic-memory -- uvx basic-memory mcp` · **License:** AGPL-3.0 · **Latest release:** v1.1.0 (Dec 6, 2026) · **Source:** [basicmachines-co/basic-memory](https://github.com/basicmachines-co/basic-memory)

Basic Memory stores every note as a Markdown file, in `~/basic-memory` by default, with a local SQLite index for full-text and semantic search. Notes link to each other with wikilinks, which Basic Memory turns into a knowledge graph. Because they're ordinary files, you can open the folder in Obsidian or any editor and change what Claude wrote. The same notes work from Claude Desktop, Codex, Cursor and other MCP clients.

**Worth knowing:** on its own, the MCP server waits for Claude to call it. For automatic behaviour, the optional Claude Code plugin (`bm install claude-code`) adds session-start briefings, checkpoints before context compaction and `/remember`-style commands, and it needs the MCP server set up first. The license is AGPL-3.0, which matters if you plan to build it into a service you run for others. A hosted cloud version is optional ($19 a month for individuals).

### MemPalace/mempalace: a searchable archive of past sessions

**Best for:** finding something from an old conversation word for word · **Install:** `pip install mempalace`, or `npx skills add MemPalace/mempalace` and let your agent set it up · **License:** MIT · **Latest release:** v3.12.0 (Nov 12, 2026) · **Source:** [MemPalace/mempalace](https://github.com/MemPalace/mempalace)

MemPalace stores conversation history verbatim, without summarising, and retrieves it with semantic search. `mempalace mine ~/.claude/projects/ --mode convos` imports your Claude Code sessions, and it also runs as an MCP server so Claude can search the archive during a session. ChromaDB is the default store; SQLite-based backends are also available.

**Worth knowing:** its README warns that Claude Code sessions expire after 30 days unless you wire its auto-save hooks. That's Claude Code's default transcript cleanup, so import or hook it before the sessions you care about are deleted. Its dependencies (ChromaDB, ONNX Runtime) make it a heavier Python install than the other tools here.

### The reference memory server: a knowledge graph in one file

**Best for:** trying MCP-based memory with the fewest moving parts · **Install:** `claude mcp add memory --env MEMORY_FILE_PATH=$HOME/claude-memory.jsonl -- npx -y @modelcontextprotocol/server-memory` · **License:** MIT / Apache-2.0 (the MCP project is moving to Apache-2.0)

The Knowledge Graph Memory Server from the [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) repository stores entities (people, projects, tools), the relations between them and short facts about each, all in one JSONL file. It has no hooks, no database and no background service.

**Worth knowing:** always set `MEMORY_FILE_PATH` to a file you own. The default file sits inside the server's own folder, which under `npx` is in an npm cache that reinstalling the server or clearing the cache can delete, taking your memory with it. The folder in the path must already exist. Claude only uses it when it decides to call the tools, so add a line to `CLAUDE.md` if you want it used consistently. Several other reference servers in the same repository have been archived; see [our MCP server guide](/best/open-source-mcp-servers/).

## Other memory projects we checked

These are memory layers for building agents and apps rather than add-ons for a Claude Code workflow. They take more setup (a database, an LLM API key or a hosted service), so we left them out of the picks:

- **[mem0ai/mem0](https://github.com/mem0ai/mem0)** (Apache-2.0, 70,643 stars on December 17): a memory layer for AI applications, with a fully managed service option.
- **[topoteretes/cognee](https://github.com/topoteretes/cognee)** (Apache-2.0) and **[getzep/graphiti](https://github.com/getzep/graphiti)** (Apache-2.0): knowledge-graph memory for agents; Graphiti builds graphs that track how facts change over time.
- **[supermemoryai/supermemory](https://github.com/supermemoryai/supermemory)** (MIT): a memory and context API with an app, which can also run locally.
- **[CaviraOSS/LongMemory](https://github.com/CaviraOSS/LongMemory)** (Apache-2.0), formerly OpenMemory: a local-first memory engine with a Claude Code plugin you load from a clone of the repository.

## How to choose

1. **Write a `CLAUDE.md` first.** Most "Claude forgot" problems are rules that were never written down. Keep it short and specific.
2. **Leave auto memory on for a week, then read it.** Open `/memory` and look at what Claude saved. If it's useful, you may not need anything else.
3. **Add a capture plugin only for a gap you can name,** such as "Claude doesn't know what we tried yesterday" on a long project. Pick claude-mem for the richest summaries and a viewer, if you accept model calls on your plan; MCP Memory Service if capture should stay in a local database; AgentMemory if you also use Codex.
4. **Don't run two capture plugins at once.** Each injects context at the start of every session, and two will compete with each other and with auto memory for the same context window.

## How we chose these tools

We started from the memory projects in the awesome lists Browse Awesome tracks, including [Awesome Agent Harness](/lists/awesome-agent-harness/), [Awesome MCP Servers](/lists/awesome-mcp-servers/) and [Awesome Open-Source AI](/lists/awesome-opensource-ai/), and kept the ones that document a Claude Code setup. For each, we read the README, setup docs and hook descriptions on GitHub on December 17, 2026, and recorded where memories are stored, what runs automatically, what leaves your machine by default, and the license and latest release. Star counts and versions are from that date. We have not measured how well each tool recalls the right memory.

For skill packs, see [the best Claude Code skills](/best/claude-code-skills/); for agents and harnesses, see [the best open-source AI agents](/best/open-source-ai-agents/).
