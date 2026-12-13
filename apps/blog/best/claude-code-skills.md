---
title: "Best Claude Code skills (2026): what to install, by job"
seo_title: Best Claude Code Skills (2026) — Updated Monthly
description: >-
  The open-source Claude Code skill packs worth installing for planning, testing,
  code review, security audits, front-end work and notes, with install commands,
  licenses, recent commit activity and what each pack changes on your machine.
  Refreshed monthly from Browse Awesome snapshots and GitHub.
meta_description: The best Claude Code skills on GitHub by job, with install commands, licenses, 30-day commit activity and what each pack changes on your machine. Refreshed monthly.
edition: December 2026
published_at: 2026-12-12T01:30:00+03:00
updated_at: 2026-12-14T01:45:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - AI agents
tags:
  - Claude Code skills
  - Agent Skills
  - Coding agents
  - GitHub development activity
keywords:
  - best claude code skills
  - best claude skills
  - claude code skills
  - claude skills github
  - agent skills
  - superpowers claude code
  - how to install claude code skills
featured_repositories:
  - anthropics/skills
  - mattpocock/skills
  - obra/superpowers
  - addyosmani/agent-skills
  - garrytan/gstack
  - Jeffallan/claude-skills
  - trailofbits/skills
  - vercel-labs/agent-skills
  - google/skills
  - obsidianmd/obsidian-skills
  - vercel-labs/skills
  - runkids/skillshare
faq:
  - question: What is a Claude Code skill?
    answer: >-
      A skill is a folder with a SKILL.md file: YAML frontmatter with a name and a description,
      followed by instructions Claude follows when the skill runs. It can also hold scripts and
      reference files. Claude Code loads a skill automatically when your request matches its
      description, or you run it yourself as a slash command named after the folder.
  - question: Where do Claude Code skills go?
    answer: >-
      Personal skills go in ~/.claude/skills/<skill-name>/SKILL.md and load in every project on
      your machine. Project skills go in .claude/skills/<skill-name>/SKILL.md inside a repository,
      so everyone who clones it gets them. Skills installed with a plugin live inside the plugin
      and run as /plugin-name:skill-name.
  - question: What are the best Claude Code skills to install first?
    answer: >-
      For coding, start with one workflow pack rather than several: mattpocock/skills if you want
      small skills you call when you need them, or obra/superpowers if you want the agent to follow
      a full brainstorm, plan, test and review process on its own. Add Anthropic's document skills
      if you work with Word, PDF, PowerPoint or Excel files, and a domain pack such as Trail of Bits
      for security reviews or Vercel's React rules for front-end work.
  - question: How do I install Claude Code skills from GitHub?
    answer: >-
      Most packs are Claude Code plugins: run /plugin marketplace add owner/repo, then
      /plugin install with the plugin name from the README. Packs that follow the Agent Skills
      format also install with npx skills add owner/repo, which copies the skills into the agents
      you choose. You can also copy a skill folder into ~/.claude/skills/ by hand.
  - question: Are Claude Code skills safe to install?
    answer: >-
      Read a skill before you install it. Skills are instructions the agent follows with your
      permissions, and many include scripts. Some packs also register hooks: gstack's setup adds
      a PreToolUse hook and a Stop hook to ~/.claude/settings.json. Install from repositories you
      trust, pin a version where the pack offers releases, and check the license if you plan to
      copy skills into your own repositories.
  - question: Do Claude Code skills work with Codex, Cursor and other agents?
    answer: >-
      Often, yes. Skills that follow the open Agent Skills format work in other agents that support
      it, and several packs here document installs for Codex, Cursor, GitHub Copilot, Gemini CLI and
      OpenCode. Hooks and slash commands are less portable than the SKILL.md instructions themselves.
---

**Short answer:** for everyday coding, install one workflow pack: [mattpocock/skills](#mattpocockskills-small-skills-you-call-when-you-need-them) if you want small skills you call yourself, or [obra/superpowers](#obrasuperpowers-a-full-plan-test-review-process) if you want the agent to brainstorm, plan, test and review on its own. Add [Anthropic's own skills](#anthropicsskills-the-reference-pack-and-the-office-file-skills) for Word, PDF, PowerPoint and Excel files, then one domain pack for the work you do most, such as [Trail of Bits](#trailofbitsskills-security-audits-and-static-analysis) for security reviews. Don't install several workflow packs at once: they give the agent competing instructions for the same steps.

Browse Awesome tracks the skill packs that awesome lists link to, including the most-starred ones in [Awesome Agent Harness](/lists/awesome-agent-harness/) and [Awesome Open-Source AI](/lists/awesome-opensource-ai/). We picked 12 packs by job and checked each one on GitHub on December 11, 2026: license, latest release, commits to the default branch from November 11 to December 10, the install command, and what the install changes on your machine. Stars tell you a pack is popular. They don't tell you whether it's maintained, what it will do to your settings, or whether you may reuse it.

## What changed in this edition

- **First edition (December 2026).** This page is refreshed every month at this URL. From the next update, this section lists new entries, packs that dropped out and the biggest changes.
- **Obsidian's skills moved to the Obsidian organization.** The pack is now [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills). Browse Awesome's catalog and many older guides still use `kepano/obsidian-skills`, which redirects on GitHub.

**Quick picks by job**

- **Small coding skills you run yourself:** [mattpocock/skills](#mattpocockskills-small-skills-you-call-when-you-need-them)
- **A full spec, plan, test and review process:** [obra/superpowers](#obrasuperpowers-a-full-plan-test-review-process) or [addyosmani/agent-skills](#addyosmaniagent-skills-a-define-to-ship-lifecycle)
- **Review and QA with a guard against destructive commands:** [garrytan/gstack](#garrytangstack-review-qa-and-a-destructive-command-guard)
- **Tickets, specs and trackers (Jira, GitHub, Linear):** [Jeffallan/claude-skills](#jeffallanclaude-skills-spec-driven-work-from-your-ticket-tracker)
- **Word, PDF, PowerPoint and Excel files:** [anthropics/skills](#anthropicsskills-the-reference-pack-and-the-office-file-skills)
- **Security audits and static analysis:** [trailofbits/skills](#trailofbitsskills-security-audits-and-static-analysis)
- **React, Next.js and web UI reviews:** [vercel-labs/agent-skills](#vercel-labsagent-skills-react-nextjs-and-web-ui-rules)
- **Google Cloud:** [google/skills](#googleskills-google-cloud-recipes)
- **Obsidian notes, Bases and Canvas files:** [obsidianmd/obsidian-skills](#obsidianmdobsidian-skills-notes-bases-and-canvas-files)
- **Finding, installing and syncing skills:** [vercel-labs/skills](#vercel-labsskills-the-npx-skills-installer) or [runkids/skillshare](#runkidsskillshare-one-skills-folder-for-every-agent)

## Comparison table

| Repository | Job | License | Install | Commits (30 days) | Stars |
| --- | --- | --- | --- | --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | Reference skills, Office files | Per skill (Apache-2.0 for the document skills) | Plugin marketplace | 4 | 207,092 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Small engineering skills | MIT | Official plugin marketplace | 49 | 345,021 |
| [obra/superpowers](https://github.com/obra/superpowers) | Plan, test, review workflow | MIT | Official plugin marketplace | 0 | 336,414 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Define-to-ship lifecycle | MIT | Plugin or `npx skills` | 106 | 124,207 |
| [garrytan/gstack](https://github.com/garrytan/gstack) | Review, QA, command guard | MIT | `git clone` + `./setup`, or plugin | 647 | 143,614 |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | Specs and tickets | MIT | Plugin marketplace | 485 | 12,667 |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Security audits | CC-BY-SA-4.0 | Plugin marketplace | 2 | 8,772 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | React, Next.js, web UI | No license file | `npx skills` | 1 | 35,820 |
| [google/skills](https://github.com/google/skills) | Google Cloud | Apache-2.0 | `npx skills` | 181 | 25,967 |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Obsidian vaults | MIT | Plugin marketplace | 27 | 58,157 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | Skill installer CLI | MIT | `npx skills` | 118 | 43,251 |
| [runkids/skillshare](https://github.com/runkids/skillshare) | Sync skills across agents | MIT | Install script or Homebrew | 395 | 3,687 |

Commits (30 days) counts commits to each repository's default branch from November 11 to December 10, 2026. Stars were read on December 11, 2026. A low count isn't automatically a warning: a finished pack of instructions needs fewer changes than a CLI, and Superpowers' latest release (v7.0.2) and last default-branch commit were both on November 3.

## Coding workflow packs

Pick one of these. Each one tells the agent how to plan, test and review, and two packs that both try to own those steps will contradict each other.

### mattpocock/skills: small skills you call when you need them

**Best for:** developers who want to stay in control of each step · **License:** MIT · **Latest release:** v1.3.2 (Oct 29, 2026)

Matt Pocock's pack is deliberately small and composable: the README contrasts it with frameworks that "own the process." You call a skill when you need it. `/grill-me` interviews you about a plan before any code is written, `/grill-with-docs` does the same while building a glossary and decision records for your project, `/tdd` runs red-green-refactor, `/diagnosing-bugs` works through a bug one gated phase at a time, and `/improve-codebase-architecture` surveys the codebase for structural improvements. An `ask-matt` skill tells you which one fits your situation.

**Install:** `claude plugin install mattpocock-skills@claude-plugins-official`

**Worth knowing:** the plugin updates itself. Installing through skills.sh instead copies editable files into your project that you update by hand. The README says to pick one method per agent, because installing both gives you every skill twice.

### obra/superpowers: a full plan, test, review process

**Best for:** letting the agent work for long stretches on a plan you approved · **License:** MIT · **Latest release:** v7.0.2 (Nov 3, 2026)

Superpowers changes how the agent starts work. Instead of writing code straight away, it asks what you're trying to build, shows you the design in short chunks, writes an implementation plan, and then runs it through subagents with a two-stage review (does it match the spec, then is the code good). Its skills include `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `using-git-worktrees` and `writing-skills` for building your own. The skills trigger on their own, so there's nothing to call.

**Install:** `/plugin install superpowers@claude-plugins-official`

**Worth knowing:** the optional visual companion in the brainstorming skill loads a logo from the maintainer's website, which reports the Superpowers version you use. Set `SUPERPOWERS_DISABLE_TELEMETRY`, or Claude Code's own `DISABLE_TELEMETRY`, to turn it off. The README documents installs for 15 other agents, including Codex, Cursor and Gemini CLI.

### addyosmani/agent-skills: a define-to-ship lifecycle

**Best for:** teams that want spec, plan, build, test, review and ship as named stages · **License:** MIT · **Latest release:** 0.6.19 (Dec 3, 2026)

Addy Osmani's pack has 26 skills behind 10 slash commands that follow a project from idea to production: `/spec`, `/plan`, `/build`, `/test`, `/review` and `/ship`, plus `/constraints`, `/webperf`, `/a11y` and `/code-simplify`. Skills also activate on their own: designing an API loads `api-and-interface-design`, and building UI loads `frontend-ui-engineering`. `/build auto` writes the plan and implements every task after you approve the plan once.

**Install:** `/plugin marketplace add addyosmani/agent-skills`, then `/plugin install agent-skills@addy-agent-skills`; or `npx skills add addyosmani/agent-skills` for other agents

**Worth knowing:** Claude Code's built-in `/review` takes precedence, so use `/agent-skills:review` for this pack's version. The marketplace clones over SSH; if you get a `Permission denied (publickey)` error, add the marketplace by its HTTPS URL instead.

### garrytan/gstack: review, QA and a destructive-command guard

**Best for:** checking agent-written code before it becomes a pull request · **License:** MIT · **Latest release:** v1.110.3.0 (Dec 10, 2026)

gstack, from Y Combinator's Garry Tan, is a set of slash-command skills for reviewing and shipping: `/office-hours` and the plan-review skills push back on an idea before you build it, `/review` and `/qa` check the work, and `/gstack-ship` opens a pull request that records what was checked. `/careful` warns before destructive commands, and `/freeze` and `/unfreeze` control what the agent may edit. It had the most commits of any pack on this page in our 30-day window.

**Install:** `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup`, or `/plugin marketplace add garrytan/gstack` and `/plugin install gstack@gstack`

**Worth knowing:** `./setup` needs Git and Bun, and it changes your global Claude Code settings: it links 10 core skills and adds two hooks to `~/.claude/settings.json`, a `PreToolUse` guard that blocks destructive shell commands and a `Stop` hook that cleans up the session timeline. The README publishes its own review-quality pilot results; we haven't tested them.

### Jeffallan/claude-skills: spec-driven work from your ticket tracker

**Best for:** turning tickets into specs and building each ticket test-first · **License:** MIT · **Latest release:** v0.5.4 (Dec 4, 2026)

This pack started as dozens of framework-expert skills (NestJS, Django, FastAPI, React and others that load when your request matches) and, since v0.5.0, adds a ticket-to-merge workflow. `discovery:*` commands turn rough input into tickets you approve, `spec:*` commands group tickets into specs kept as Markdown in your repository, and `ticket:execute` builds one ticket with its failing test first. Tracker adapters cover Jira, GitHub Issues, GitHub Projects and Linear.

**Install:** `/plugin marketplace add jeffallan/claude-skills`, then `/plugin install fullstack-dev-skills@fullstack-dev-skills`

**Worth knowing:** the workflow commands need [uv](https://docs.astral.sh/uv/) and a `.claude/workflow-config.json` that a setup wizard creates, and the plugin registers hooks that freeze tests during unattended runs. v0.5.0 renamed the old `project:*` commands, so older tutorials won't match.

## Documents, security and front-end

### anthropics/skills: the reference pack and the Office-file skills

**Best for:** creating and editing Word, PDF, PowerPoint and Excel files, and learning how skills are built · **License:** set per skill; the document skills and the others we checked carry Apache-2.0 · **Latest release:** no GitHub releases

Anthropic's repository holds the `docx`, `pdf`, `pptx` and `xlsx` skills behind Claude's own file-creation features, plus examples such as `frontend-design`, `webapp-testing`, `mcp-builder`, `skill-creator` and `claude-api`. It also contains the Agent Skills specification and a template. These skills are already available on paid Claude.ai plans; in Claude Code you install them as two plugins.

**Install:** `/plugin marketplace add anthropics/skills`, then `/plugin install document-skills@anthropic-agent-skills` or `/plugin install example-skills@anthropic-agent-skills`

**Worth knowing:** the README says the skills are for demonstration and education, and that what you get from Claude itself may differ from these implementations. There is no license file at the repository root, so check the `LICENSE.txt` in each skill folder before you copy one.

### trailofbits/skills: security audits and static analysis

**Best for:** security review of code changes, dependencies and smart contracts · **License:** CC-BY-SA-4.0 · **Latest release:** no GitHub releases

The security firm Trail of Bits publishes plugins for its own audit workflows: `static-analysis` (CodeQL, Semgrep and SARIF parsing), `differential-review` for security review of a change, `supply-chain-risk-auditor` for npm, PyPI and Go dependencies, `insecure-defaults`, `c-review` and `rust-review`, `agentic-actions-auditor` for AI-agent risks in GitHub Actions workflows, and a set of smart-contract scanners for six blockchains. Install the marketplace, then pick only the plugins you need.

**Install:** `/plugin marketplace add trailofbits/skills`, then `/plugin menu`

**Worth knowing:** CC-BY-SA-4.0 is a share-alike content license, not a typical software license: if you adapt these skills and share them, your version has to carry the same license. The repository had 187 open issues on December 11. A separate [trailofbits/skills-curated](https://github.com/trailofbits/skills-curated) marketplace collects third-party skills the team has reviewed.

### vercel-labs/agent-skills: React, Next.js and web UI rules

**Best for:** front-end reviews against a fixed rule set · **License:** no license file in the repository · **Latest release:** automated releases (latest Dec 11, 2026)

Vercel's pack turns its engineering guidance into skills: `react-best-practices` has more than 40 performance rules in eight categories ranked by impact, from eliminating request waterfalls to micro-optimizations, and `web-design-guidelines` audits UI code against more than 100 rules on accessibility, focus states, forms, animation and dark mode. Others cover React Native, composition patterns, view transitions, Vercel deployments and Vercel cost optimization.

**Install:** `npx skills add vercel-labs/agent-skills`, or one skill with `--skill web-design-guidelines`

**Worth knowing:** GitHub shows no license for this repository, so you can install and use the skills but shouldn't assume you may copy them into your own published pack. Several skills are about Vercel's platform; skip them if you don't deploy there.

### google/skills: Google Cloud recipes

**Best for:** setting up and building on Google Cloud with an agent · **License:** Apache-2.0 · **Latest release:** no GitHub releases

Google's pack covers onboarding, IAM authentication, a foundation builder and solution workflows on Google Cloud, such as building and deploying agents, event-driven designs with Pub/Sub and hybrid search on AlloyDB. A "Google Skill Finder" skill helps the agent pick the right one.

**Install:** `npx skills add google/skills`, then choose the skills, agents and scope (project or global) when prompted

**Worth knowing:** the skills are about Google's own products. It had 181 commits in our window, so run `npx skills update` now and then.

### obsidianmd/obsidian-skills: notes, Bases and Canvas files

**Best for:** letting an agent read and write your Obsidian vault correctly · **License:** MIT · **Latest release:** 1.2.3 (Nov 25, 2026)

Obsidian's official pack teaches an agent Obsidian Flavored Markdown (wikilinks, embeds, callouts, properties), `.base` files for Bases, JSON Canvas, the Obsidian CLI and Obsidian Headless for syncing a vault without the desktop app. It also includes `defuddle`, which turns a web page into clean Markdown and saves tokens.

**Install:** `/plugin marketplace add obsidianmd/obsidian-skills`, then `/plugin install obsidian@obsidian-skills`

**Worth knowing:** the repository moved from `kepano/obsidian-skills` to the Obsidian organization, and Browse Awesome still lists it under the old name. The README notes that the `obsidian-cli` skill doesn't work in agents that run in the cloud, such as Muse.

## Tools for finding and managing skills

### vercel-labs/skills: the `npx skills` installer

**Best for:** installing any Agent Skills pack into Claude Code and other agents · **License:** MIT · **Latest release:** v1.10.1 (Dec 4, 2026)

The `skills` CLI installs packs from GitHub into Claude Code, Codex, Cursor, OpenCode and, according to its README, more than 75 other agents. `npx skills find` searches the skills.sh directory, `npx skills use` runs a skill once without installing it, and `npx skills check` and `update` keep installed skills current. Skills install into the current project by default; add `-g` for every project.

**Install:** `npx skills add <owner/repo>` (Node.js 22.20 or later)

**Worth knowing:** the CLI collects anonymous usage data; set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to turn off telemetry and its security-audit requests.

### runkids/skillshare: one skills folder for every agent

**Best for:** people who use more than one coding agent, and teams that share skills · **License:** MIT · **Latest release:** v0.38.6 (Dec 11, 2026)

skillshare keeps skills, agents, rules, MCP connections and hooks in one source folder you can version in Git, then syncs them to Claude Code, Codex, Pi, OpenCode and other tools. `skillshare audit` scans skills before you use them, and a project mode keeps a team's shared skills in `.skillshare/` next to the code. There's a desktop app as well as the CLI.

**Install:** `brew install skillshare`, or the install script in the README, then `skillshare init` and `skillshare sync`

**Worth knowing:** it's a young project (created in January 2026) with frequent releases, so read the changelog before you update.

## Before you install: popular repos that aren't skill packs

These show up in many "best Claude skills" lists. Here's what GitHub showed on December 11, 2026:

- **[multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)** (240,082 stars) is mainly a single `CLAUDE.md` file of coding guidelines inspired by Andrej Karpathy's posts, not a skill pack. It has no license file, and its last commit was on April 20, 2026.
- **[ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)** and **[travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)** are directories of links, not installable packs. Travis's list was last updated on April 28, 2026, so check that what it links to still exists.
- **Large "100+ skills" bundles** load a description of every skill into the agent's context. Install the few skills you'll use rather than a whole bundle.

## How we chose these packs

We started from the skill repositories that awesome lists link to and Browse Awesome tracks, set aside repositories that are only directories or single instruction files, and picked the most used pack for each common job. For each one we read the README, license and releases on GitHub on December 11, 2026, and counted commits to the default branch from November 11 to December 10. We didn't run the packs' own benchmark claims, we don't run paid placements, and inclusion isn't a security endorsement. Read a skill's instructions and scripts before you let an agent follow them.

Looking for the agents these skills run in? See [the best open-source AI agents](/best/open-source-ai-agents/) and [the most actively developed open-source AI coding agents](/best/open-source-ai-coding-agents/). For tools an agent can call, see [the best open-source MCP servers](/best/open-source-mcp-servers/). For plugins that add commands, hooks and language servers rather than skills, see [the best Claude Code plugins](/best/claude-code-plugins/).
