---
title: "Best Claude Code plugins (2026): what each one installs and runs"
seo_title: Best Claude Code Plugins (2026) — Updated Monthly
description: >-
  The Claude Code plugins worth installing for code review, commits, feature work,
  security checks, language servers and integrations, with the commands, agents,
  hooks and servers each one adds, what runs without you asking, and what it needs
  first. Checked against Anthropic's official marketplace and GitHub.
meta_description: The best Claude Code plugins by job, with what each one installs (commands, agents, hooks, MCP and LSP servers), what runs automatically and what it needs. Refreshed monthly.
edition: December 2026
published_at: 2026-12-14T01:45:00+03:00
updated_at: 2026-12-18T02:00:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - AI agents
tags:
  - Claude Code plugins
  - Coding agents
  - Code review
  - MCP servers
keywords:
  - best claude code plugins
  - claude code plugins
  - claude code plugin marketplace
  - claude-plugins-official
  - claude code code review plugin
  - ralph loop claude code
  - claude code lsp
featured_repositories:
  - anthropics/claude-plugins-official
  - obra/superpowers
  - wshobson/agents
  - upstash/context7
  - github/github-mcp-server
  - microsoft/playwright-mcp
  - ChromeDevTools/chrome-devtools-mcp
  - oraios/serena
faq:
  - question: What is a Claude Code plugin?
    answer: >-
      A plugin is a folder that bundles any mix of slash commands, subagents, skills, hooks, MCP
      servers and LSP servers, described by a .claude-plugin/plugin.json file. You install it from a
      marketplace with /plugin install name@marketplace, and Claude Code adds everything in it at
      once. A skill pack is one kind of plugin; a plugin can also run code on events through hooks
      or start servers.
  - question: How do I install a Claude Code plugin?
    answer: >-
      In the terminal, run /plugin install followed by the plugin name and marketplace, for example
      /plugin install commit-commands@claude-plugins-official. Claude Code adds Anthropic's official
      marketplace the first time you start an interactive session. For other marketplaces, run
      /plugin marketplace add owner/repo first. Run /plugin with no name to browse, review what a
      plugin will install and pick a user, project or local scope.
  - question: What are the best Claude Code plugins to install first?
    answer: >-
      For most developers: commit-commands for commits and pull requests, code-review or
      pr-review-toolkit for reviewing changes, and the LSP plugin for your main language so Claude
      gets go-to-definition and type errors. Add security-guidance if you want automatic security
      checks on every turn and commit, and Context7 if you want current library documentation.
  - question: What is the difference between Claude Code plugins and skills?
    answer: >-
      A skill is a SKILL.md file of instructions that Claude loads when your request matches it. A
      plugin is the package: it can contain skills, but also slash commands, subagents, hooks that
      run on events such as the end of a turn, and MCP or LSP servers. Skills only change what Claude
      reads; plugins with hooks or servers also run programs on your machine.
  - question: Are Claude Code plugins safe?
    answer: >-
      Read what a plugin installs before you add it. Hooks run shell commands on events without you
      typing anything, and MCP servers can start processes or connect to outside services. Anthropic's
      marketplace README says Anthropic does not control what third-party plugins include and cannot
      verify them, so prefer plugins whose source you can read, and check the Will install list in
      /plugin before installing.
  - question: Do Claude Code plugins cost anything?
    answer: >-
      The plugins here are free and open source, but some spend tokens or call paid services.
      security-guidance sends each turn's diff to a Claude model using your sign-in or API key, the
      review plugins launch several subagents per run, and an unbounded Ralph loop keeps working
      until you stop it. Integration plugins such as GitHub need an account and a token.
---

**Short answer:** install [commit-commands](#commit-commands-commits-pushes-and-pull-requests) and one review plugin ([code-review](#code-review-four-agents-and-a-confidence-filter) for a quick pass over a pull request, [pr-review-toolkit](#pr-review-toolkit-six-reviewers-you-can-call-one-at-a-time) for deeper, aspect-by-aspect reviews), then the [LSP plugin for your main language](#lsp-plugins-real-code-intelligence-for-12-languages). Add [security-guidance](#security-guidance-security-checks-on-every-edit-turn-and-commit) if you want security checks that run on their own. Before you install anything with hooks, know that it will run programs on events without asking.

A Claude Code plugin is a package, not a single feature: it can add slash commands, subagents, skills, hooks, and MCP or LSP servers in one install. Two plugins with similar descriptions can behave very differently. One only adds a command you type; another runs a Python script after every edit and sends your diff to a model at the end of every turn. Most "best plugins" lists rank by popularity. This guide sorts plugins by job and tells you what each one installs, what runs without you asking, and what it needs first.

We read Anthropic's official marketplace file ([anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official), commit `c976f69`) and the source of each plugin below on GitHub on December 13, 2026. For skill packs, see [the best Claude Code skills](/best/claude-code-skills/); for standalone MCP servers, see [the best open-source MCP servers](/best/open-source-mcp-servers/).

## What changed in this edition

- **First edition (December 2026).** This page is refreshed every month at this URL. From the next update, this section lists new entries, plugins that dropped out and the biggest changes.
- **The official marketplace is shrinking to Anthropic's own plugins.** Its README says third-party plugins are now submitted through Claude's plugin directory and that `marketplace.json` "will be reduced over time to Anthropic's own plugins." On December 13 it still listed 316 plugins, but only 55 of them live in that repository; the other 261 point to code in other repositories.

**Quick picks by job**

- **Commits, pushes and pull requests:** [commit-commands](#commit-commands-commits-pushes-and-pull-requests)
- **A quick review of a pull request:** [code-review](#code-review-four-agents-and-a-confidence-filter)
- **Deeper reviews, one aspect at a time:** [pr-review-toolkit](#pr-review-toolkit-six-reviewers-you-can-call-one-at-a-time)
- **Building a feature step by step:** [feature-dev](#feature-dev-a-seven-phase-feature-workflow)
- **Automatic security checks:** [security-guidance](#security-guidance-security-checks-on-every-edit-turn-and-commit)
- **Your own guardrails without writing hook scripts:** [hookify](#hookify-write-guardrail-rules-in-plain-markdown)
- **Long unattended runs on one task:** [ralph-loop](#ralph-loop-keep-working-until-the-task-is-done)
- **Go-to-definition and type errors:** [LSP plugins](#lsp-plugins-real-code-intelligence-for-12-languages)
- **Keeping CLAUDE.md current:** [claude-md-management](#claude-md-management-keep-claudemd-up-to-date)
- **Docs, GitHub and browsers:** [integration plugins](#integration-plugins-docs-github-and-browsers)

## Comparison table

| Plugin | Job | What it installs | Runs without you asking? | Needs |
| --- | --- | --- | --- | --- |
| commit-commands | Commits and PRs | 3 commands | No | Git; `gh` for PRs |
| code-review | PR review | 1 command | No | `gh`, signed in |
| pr-review-toolkit | PR review by aspect | 1 command, 6 agents | Agents can start when your request matches | Nothing extra |
| feature-dev | Feature workflow | 1 command, 3 agents | No | Nothing extra |
| security-guidance | Security checks | Hooks on 4 events, plus commit review | Yes: on edits, turn ends and commits | Python 3.8+, model credentials |
| hookify | Custom guardrails | 4 commands, 1 agent, 1 skill, hooks | Yes: your rules run on tool use and turn ends | Python 3 |
| ralph-loop | Long-running loops | 3 commands, a Stop hook | Yes, while a loop is active | Nothing extra |
| LSP plugins (12) | Code intelligence | 1 language server config | Starts the server for matching files | The language server installed yourself |
| claude-md-management | Project memory | 1 command, 1 skill | The skill loads when you ask for an audit | Nothing extra |
| context7 | Library docs | 1 MCP server (hosted) | No | Optional API key |
| github | GitHub API | 1 MCP server (hosted) | No | A GitHub personal access token |
| playwright | Browser automation | 1 MCP server (local) | No | Node.js |

"What it installs" counts the files in each plugin folder on December 13, 2026. Claude Code shows the same list under **Will install** when you open a plugin in `/plugin`, along with a context-cost estimate for plugins in the official marketplace.

## Everyday coding workflow

These four are Anthropic's own plugins, in the `plugins/` folder of the official marketplace. None of them registers hooks: they do nothing until you run a command or your request matches one of their agents.

### commit-commands: commits, pushes and pull requests

**Best for:** turning finished changes into a commit or a pull request in one step · **Install:** `/plugin install commit-commands@claude-plugins-official`

`/commit` reads `git status`, your staged and unstaged changes and your recent commit messages, then stages the relevant files and writes a commit message in your repository's style. `/commit-push-pr` goes further: it creates a branch if you're on `main`, commits, pushes and opens a pull request with `gh pr create`. `/clean_gone` deletes local branches whose remote branch is gone, along with their worktrees.

**Worth knowing:** after installing, the commands are namespaced as `/commit-commands:commit` and so on. The README says commit messages include Claude Code attribution, so check your team's convention before using it on a shared repository.

### code-review: four agents and a confidence filter

**Best for:** a quick, low-noise review of a pull request · **Install:** `/plugin install code-review@claude-plugins-official`

`/code-review` first has a small Haiku agent check whether the pull request needs a review at all (it skips closed, draft and trivial ones, and ones Claude already commented on). It then collects your `CLAUDE.md` files and runs four review agents in parallel: two check the change against your `CLAUDE.md` rules, one looks for bugs in the diff and one reads the git history for context. Each issue gets a confidence score from 0 to 100, and only issues scoring 80 or more are reported.

**Worth knowing:** it works through the GitHub CLI, so `gh` must be installed and signed in. By default it prints the review in your terminal; add `--comment` to post it on the pull request.

### pr-review-toolkit: six reviewers you can call one at a time

**Best for:** thorough reviews where you care about specific aspects, such as tests or error handling · **Install:** `/plugin install pr-review-toolkit@claude-plugins-official`

The toolkit adds six review agents: `comment-analyzer` (are the comments accurate?), `pr-test-analyzer` (are the important paths tested?), `silent-failure-hunter` (errors swallowed in catch blocks or bad fallbacks), `type-design-analyzer`, `code-reviewer` and `code-simplifier`. `/review-pr` runs the relevant ones together, or you can name aspects, and the agents also start when you ask something like "check if the tests are thorough."

**Worth knowing:** it overlaps with code-review. Pick code-review for a fast filtered pass before merging, and this toolkit when you want each aspect reviewed in depth. Running six agents costs more tokens than one review.

### feature-dev: a seven-phase feature workflow

**Best for:** features that touch code you don't know well · **Install:** `/plugin install feature-dev@claude-plugins-official`

`/feature-dev` walks through seven phases: discovery (what are you building?), codebase exploration, clarifying questions, architecture design, implementation, quality review and a summary. Three agents do the heavy reading: `code-explorer` traces how existing features work, `code-architect` proposes designs, and `code-reviewer` checks the result.

**Worth knowing:** it asks you questions before writing code, which is the point. If you already use a workflow pack such as [obra/superpowers](https://github.com/obra/superpowers), don't run both on the same task: they give Claude competing processes for the same steps.

## Plugins that run on their own

These plugins register hooks: commands Claude Code runs on events such as a tool call or the end of a turn. That's what makes them useful, and it's why you should read them before installing.

### security-guidance: security checks on every edit, turn and commit

**Best for:** catching injection, XSS, SSRF, hardcoded secrets and similar bugs in code Claude writes · **Install:** `/plugin install security-guidance@claude-plugins-official` · **Version:** 2.0.25

It works in three layers. After every edit, a regex check warns about about 37 risky patterns (`yaml.load`, `pickle.load` on untrusted data, raw `innerHTML`, hardcoded secrets and others). When Claude finishes a turn, the diff goes to a model for review, and high-severity findings are fed back so Claude can fix them before you see the answer. On `git commit`, an agent reads related files to find problems that span several files, such as missing authorization checks, and a local scan looks for live API keys of about 20 providers in the added lines.

**Worth knowing:** the model reviews use your Claude Code sign-in, an API key or your cloud provider, and default to the newest Claude Opus, so they spend tokens on every turn. The first session installs the Agent SDK with `pip` into the plugin's data folder, and it needs Python 3.8 or later and Claude Code 2.1.144 or later. Each layer has an environment variable to turn it off (for example `ENABLE_STOP_REVIEW=0`), and commit reviews are capped at 20 an hour by default. It is the most actively developed plugin in the marketplace: 178 of the repository's 248 commits from November 13 to December 12 touched it.

### hookify: write guardrail rules in plain Markdown

**Best for:** stopping behaviour you keep correcting, such as `rm -rf` or `console.log` in TypeScript · **Install:** `/plugin install hookify@claude-plugins-official`

Writing a hook by hand means editing `hooks.json` and a script. Hookify replaces that with Markdown rule files: `/hookify Warn me when I use rm -rf commands` creates `.claude/hookify.warn-rm.local.md` with a pattern and a message, and the rule applies on the next tool use without a restart. Run `/hookify` with no arguments and it looks through the conversation for things you've corrected. `/hookify:list` and `/hookify:configure` manage the rules.

**Worth knowing:** the plugin registers Python hooks on tool use, prompt submission and turn end, so `python3` must be on your path. Rules are regular expressions; test a new rule once before trusting it.

### ralph-loop: keep working until the task is done

**Best for:** well-specified tasks with a clear finish line, such as "make all tests pass" · **Install:** `/plugin install ralph-loop@claude-plugins-official`

Ralph Loop implements the "Ralph Wiggum" technique Geoffrey Huntley described: feed an agent the same prompt again and again, and let it improve its own previous work. `/ralph-loop "<task>" --completion-promise "DONE" --max-iterations 50` starts it. When Claude tries to stop, the plugin's Stop hook blocks the exit and sends the same prompt back, until Claude outputs the completion phrase or the iteration limit is reached. `/cancel-ralph` ends it.

**Worth knowing:** `--max-iterations` has no default limit, so always set one, or a vague task can run for hours. The loop state lives in `.claude/ralph-loop.local.md` in your project, and the hook is written to act only in the session that started the loop.

## Code intelligence and project memory

### LSP plugins: real code intelligence for 12 languages

**Best for:** giving Claude go-to-definition, find references and type errors instead of text search · **Install:** for TypeScript, `/plugin install typescript-lsp@claude-plugins-official`

Anthropic publishes language server plugins for C and C++ (clangd), C#, Go (gopls), Java (Eclipse JDT.LS), Kotlin, Lua, PHP, Python (Pyright), Ruby, Rust (rust-analyzer), Swift and TypeScript/JavaScript. Each one maps file extensions to a language server, so Claude Code starts that server when it works on matching files.

**Worth knowing:** the plugin is only configuration. It does not install the language server: for TypeScript you still run `npm install -g typescript-language-server typescript`, and the Python plugin expects `pyright-langserver` on your path. If the binary is missing, the plugin installs fine but does nothing.

### claude-md-management: keep CLAUDE.md up to date

**Best for:** projects whose `CLAUDE.md` has drifted from the code · **Install:** `/plugin install claude-md-management@claude-plugins-official`

Two tools: the `claude-md-improver` skill audits your `CLAUDE.md` files against the current codebase and suggests updates when you ask ("audit my CLAUDE.md files"), and `/revise-claude-md` captures what you learned in the current session into `CLAUDE.md` at the end of it.

**Worth knowing:** it's small and hasn't changed since February 20, 2026, which is fine for a set of instructions. Review its edits before committing: `CLAUDE.md` is loaded into every session, so a bad line costs you everywhere. For memory beyond `CLAUDE.md`, including auto memory and plugins such as claude-mem, see our [Claude Code memory guide](/best/claude-code-memory/).

## Integration plugins: docs, GitHub and browsers

Many integration plugins are a thin wrapper around an MCP server: the plugin's `.mcp.json` tells Claude Code how to reach it. The server is what matters, so check where it runs and what it needs.

- **Context7** ([upstash/context7](https://github.com/upstash/context7)) connects to Upstash's hosted MCP server for current, version-specific library documentation. Nothing runs locally. It works without an account; the marketplace entry says to set `CONTEXT7_API_KEY` for higher rate limits. Install: `/plugin install context7@claude-plugins-official`.
- **GitHub** ([github/github-mcp-server](https://github.com/github/github-mcp-server)) connects to GitHub's hosted MCP server at `api.githubcopilot.com` and sends the token in your `GITHUB_PERSONAL_ACCESS_TOKEN` environment variable. Give that token only the repositories and permissions you want Claude to use.
- **Playwright** ([microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)) runs `npx @playwright/mcp@latest` on your machine to drive a browser. `@latest` means you get whatever version npm serves that day, not a pinned one.
- **Chrome DevTools** ([ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)) controls a live Chrome for performance traces, network requests and console errors with source-mapped stack traces. The marketplace pins it to a specific commit.
- **Serena** ([oraios/serena](https://github.com/oraios/serena)) adds semantic code navigation and editing through language servers. The plugin runs it with `uvx` straight from the repository's default branch, and the marketplace tags it as community-managed.

If you only want the server and not the plugin, you can add any of these with `claude mcp add`. Our [MCP server guide](/best/open-source-mcp-servers/) compares them and lists the reference servers that have been archived.

## Beyond the official marketplace

Anyone can host a marketplace: it's a Git repository with a `.claude-plugin/marketplace.json` file, added with `/plugin marketplace add owner/repo`.

- **[obra/superpowers](https://github.com/obra/superpowers)** is a workflow plugin by Jesse Vincent that the official marketplace lists, pinned to a specific commit. It's mostly skills, so it's covered in our [Claude Code skills guide](/best/claude-code-skills/#obrasuperpowers-a-full-plan-test-review-process).
- **[wshobson/agents](https://github.com/wshobson/agents)** (MIT, 43,553 stars on December 13) is one of the largest community marketplaces we track: 94 plugins grouped by stack and task, with 199 agents, 186 skills and 103 commands according to its README, and 33 commits from November 13 to December 12. Install single plugins rather than everything: each one you enable adds agent and skill descriptions to Claude's context.
- **Big bundles of hundreds of plugins** work the same way, only more so. A plugin you never use still costs context on every turn, so install for the jobs you actually do.

## How we chose these plugins

We read the official marketplace file and the source folder of each Anthropic plugin on December 13, 2026, counted its commands, agents, skills, hooks and server configurations, and read its README and hook scripts to see what runs automatically. We picked the plugins that cover common development jobs, and left out plugins for a single company's product (there are dozens for clouds, databases, CRMs and analytics tools), and example or teaching plugins. We didn't run benchmarks; where a plugin spends tokens or needs an account, we say so instead of guessing at costs. Commit counts come from the GitHub API for November 13 to December 12, 2026.

Browse Awesome tracks the official marketplace and the community marketplaces that awesome lists link to, including [Awesome Agent Harness](/lists/awesome-agent-harness/) and [Awesome Open-Source AI](/lists/awesome-opensource-ai/). Looking for the agents themselves? See [the best open-source AI coding agents](/best/open-source-ai-coding-agents/).
