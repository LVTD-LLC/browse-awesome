---
title: "Best open-source AI tools on GitHub (2026)"
seo_title: Best Open-Source AI Tools on GitHub (2026) — Updated Monthly
description: >-
  The open-source AI tools gaining the most GitHub stars, from local voice
  cloning and HTML-to-video to a free LLM API router, with what each one does,
  how to install it, and the caveats to check first. Refreshed monthly from
  Browse Awesome snapshots.
meta_description: The open-source AI tools gaining the most GitHub stars, with install commands, licenses and caveats. Refreshed monthly from Browse Awesome snapshots.
edition: November 2026
published_at: 2026-12-06T16:00:00+03:00
updated_at: 2026-12-06T18:00:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - Open-source AI
tags:
  - GitHub star growth
  - Open-source AI
  - Local AI
keywords:
  - open source ai
  - open source ai tools
  - open source ai projects
  - trending github repositories
  - free llm api
  - open source ai video editor
  - comfyui
featured_repositories:
  - morluto/rea
  - debpalash/VoiceStudio
  - heygen-com/hyperframes
  - tashfeenahmed/freellmapi
  - D4Vinci/Scrapling
  - HKUDS/DeepTutor
  - TauricResearch/TradingAgents
  - rohitg00/ai-engineering-from-scratch
  - jingyaogong/minimind
  - Comfy-Org/ComfyUI
  - lightpanda-io/browser
  - Thysrael/Horizon
  - The-PR-Agent/pr-agent
faq:
  - question: What are the trending open-source AI projects on GitHub right now?
    answer: >-
      By stars gained at a 30-day pace in November 2026, the leaders among 582
      open-source AI repositories Browse Awesome tracks were morluto/rea (+69,103),
      debpalash/VoiceStudio (+24,009), heygen-com/hyperframes (+16,860),
      tashfeenahmed/freellmapi (+15,508) and D4Vinci/Scrapling (+14,393). By
      percentage, freellmapi (34.3%) and Thysrael/Horizon (30.3%) grew fastest.
  - question: Is there a free LLM API?
    answer: >-
      Many LLM providers offer free tiers, and tashfeenahmed/freellmapi is a
      self-hosted router that pools them behind one OpenAI-compatible endpoint. You
      add your own provider keys; it picks a model per request, fails over on rate
      limits and tracks usage to stay under each free cap. Its README says it is for
      personal experimentation, not production, and each provider's terms still apply.
  - question: What is the best open-source AI video editor?
    answer: >-
      For programmatic video, heygen-com/hyperframes turns HTML, CSS and JavaScript
      animations into MP4 and ships skills so coding agents can write and edit videos.
      For generating video with open models such as Wan, LTX-Video or HunyuanVideo on
      your own GPU, Comfy-Org/ComfyUI is the node-based engine most people use.
  - question: What is the best open-source AI tool for local voice cloning?
    answer: >-
      In the November 2026 edition, debpalash/VoiceStudio was the fastest-growing local voice
      app: it does voice cloning, dubbing, dictation and narration on macOS, Windows,
      Linux and mobile. Its default OmniVoice weights are non-commercial, so check the
      model license before paid work, and only clone voices with the owner's
      permission.
  - question: How does Browse Awesome measure trending repositories?
    answer: >-
      We compare the stored snapshot closest to November 1 with the one closest to
      December 1 for every repository on Awesome Opensource AI, scale the change to a
      30-day pace, and re-check each featured repository on GitHub before publishing.
      Stars measure attention, not quality.
---

**Short answer:** In the latest edition (November 2026 data), the open-source AI projects gaining the most GitHub stars were a reverse-engineering toolkit for coding agents (morluto/rea), a local voice cloning studio (debpalash/VoiceStudio), an HTML-to-video framework from HeyGen (heygen-com/hyperframes), and a router that pools free LLM API tiers (tashfeenahmed/freellmapi). Behind them: scraping and browser tools for agents, AI tutors and learning repos, and ComfyUI, still adding thousands of stars a month at almost 150,000.

This page covers the 582 open-source AI repositories on [Awesome Opensource AI](/lists/awesome-opensource-ai/) with usable November snapshots. For each project you get what it does, who it's for, how to install it, and what to check before you adopt it. We read every README and release page on December 6, 2026; growth numbers come from our own repository snapshots.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI tools report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Claude Code skill packs are left out.** Four big gainers (Nutlope/hallmark, mvanhorn/last30days-skill, Panniantong/Agent-Reach and JuliusBrussee/caveman) are coding-agent add-ons, so they live in our [best open-source AI agents](/best/open-source-ai-agents/) guide instead.
- **Three high-growth repos were excluded.** tt-a1i/archify for affiliate links to API resellers, p-e-w/heretic because it was archived on November 28, 2026, and cactus-compute/cactus because a mid-month repository merge inflated its counts.

**Quick picks by job**

- **Let a coding agent reverse-engineer an app or binary:** [morluto/rea](#morlutorea-a-reverse-engineering-toolkit-for-coding-agents)
- **Clone a voice or dub a video locally:** [debpalash/VoiceStudio](#debpalashvoicestudio-a-local-voice-cloning-and-dubbing-studio)
- **Make videos with code or a coding agent:** [heygen-com/hyperframes](#heygen-comhyperframes-html-to-mp4-video-for-ai-agents)
- **Use free LLM API tiers through one endpoint:** [tashfeenahmed/freellmapi](#tashfeenahmedfreellmapi-one-endpoint-over-free-llm-api-tiers)
- **Scrape JavaScript-heavy sites in Python:** [D4Vinci/Scrapling](#d4vinciscrapling-a-python-scraping-framework-with-an-mcp-server)
- **A lighter headless browser for agents:** [lightpanda-io/browser](#lightpanda-iobrowser-a-headless-browser-built-from-scratch)
- **Study from your own documents with an AI tutor:** [HKUDS/DeepTutor](#hkudsdeeptutor-a-self-hosted-ai-tutor)
- **Learn AI engineering by building it:** [rohitg00/ai-engineering-from-scratch](#rohitg00ai-engineering-from-scratch-a-free-542-lesson-curriculum) or [jingyaogong/minimind](#jingyaogongminimind-train-a-tiny-llm-on-one-gpu)
- **Generate images and video with local models:** [Comfy-Org/ComfyUI](#comfy-orgcomfyui-the-node-graph-engine-for-local-image-and-video-generation)
- **Self-hosted AI code review on pull requests:** [The-PR-Agent/pr-agent](#the-pr-agentpr-agent-self-hosted-ai-pull-request-review)

## Rising this month: the open-source AI repos that gained the most stars

| # | Repository | Stars (end) | Gained per 30 days | Growth |
| --- | --- | --- | --- | --- |
| 1 | [morluto/rea](https://github.com/morluto/rea) | 485,014 | +69,103 | 16.6% |
| 2 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 120,990 | +24,009 | 24.8% |
| 3 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 93,495 | +16,860 | 22.0% |
| 4 | [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | 60,757 | +15,508 | 34.3% |
| 5 | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | 104,237 | +14,393 | 16.4% |
| 6 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | 64,609 | +11,643 | 22.0% |
| 7 | [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | 123,092 | +10,319 | 9.3% |
| 8 | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 80,645 | +7,237 | 10.1% |
| 9 | [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 73,081 | +6,866 | 10.7% |
| 10 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 149,684 | +5,585 | 3.9% |
| 11 | [lightpanda-io/browser](https://github.com/lightpanda-io/browser) | 42,791 | +3,447 | 8.8% |
| 12 | [Thysrael/Horizon](https://github.com/Thysrael/Horizon) | 15,200 | +3,300 | 30.3% |
| 13 | [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | 16,782 | +2,931 | 21.2% |

### Fastest by percentage

Absolute gains favor big repositories. Dividing by the starting count shows which projects grew fastest for their size.

| # | Repository | Stars, start → end | Growth per 30 days |
| --- | --- | --- | --- |
| 1 | [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | 45,248 → 60,757 | 34.3% |
| 2 | [Thysrael/Horizon](https://github.com/Thysrael/Horizon) | 10,910 → 15,200 | 30.3% |
| 3 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 96,980 → 120,990 | 24.8% |
| 4 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 76,634 → 93,495 | 22.0% |
| 5 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | 52,966 → 64,609 | 22.0% |
| 6 | [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | 13,851 → 16,782 | 21.2% |

**Where are the Claude Code skills?** Four of the month's biggest gainers on this list were Claude Code and coding-agent skill packs: Nutlope/hallmark (+19,698 per 30 days), mvanhorn/last30days-skill (+12,197), Panniantong/Agent-Reach (+8,983) and JuliusBrussee/caveman (+7,475). We left them out to keep this page about AI tools rather than add-ons for coding agents. Our [best open-source AI agents guide](/best/open-source-ai-agents/) covers that space: skills, memory plugins and harnesses.

**What we left out.** tt-a1i/archify (+9,689 per 30 days) would have ranked eighth, but its README is full of affiliate links to discounted Claude and OpenAI API resellers. p-e-w/heretic (+5,863) was archived by its author on November 28, 2026.

## The 13 trending open-source AI tools, one by one

### morluto/rea: a reverse-engineering toolkit for coding agents

**Best for:** developers and security researchers who want a coding agent to inspect binaries, apps or websites and explain how features work · **Language:** TypeScript · **License:** MIT · **Latest release:** rea-agents-7.0.0 (Nov 30, 2026)

REA connects a coding agent to reverse-engineering tools over MCP, and offers the same steps as a CLI. It can inspect native binaries (through Hopper, Ghidra, IDA or Kuna), JavaScript and Electron apps, .NET assemblies, Android apps, firmware, websites and recorded network activity. Each conclusion comes back with its evidence and stated unknowns, and analysis runs locally. It added +69,103 stars at a 30-day pace, the largest gain on this page, and the repository lists 488 contributors and 4,378 closed issues.

**Install:** `npx rea-agents setup`

**Worth knowing:** close to 490,000 stars in under eight months is far above comparable tools. The activity behind it looks real (488 contributors and 4,378 closed issues on December 6), but stars won't tell you whether it fits your work. Reverse engineering can breach licenses, terms of service or laws; the README limits use to lawful research, interoperability and software you're authorized to analyze. Commercial decompilers need your own license.

### debpalash/VoiceStudio: a local voice cloning and dubbing studio

**Best for:** creators who want voice cloning, video dubbing, narration and dictation on their own hardware · **Language:** Python · **License:** AGPL-3.0 · **Latest release:** v0.5.8 (Nov 12, 2026)

VoiceStudio is a desktop and mobile app that clones a voice from a reference recording, designs a voice from a text description, translates and dubs video, transcribes, and narrates audiobooks. The default engine is k2-fsa/OmniVoice, and a Model Manager downloads only the engines you pick. It also exposes a local API, an MCP server and watch folders. It gained +24,009 stars per 30 days and has 179 contributors. We compare it with other local TTS projects in our [open-source ElevenLabs alternatives guide](/best/open-source-elevenlabs-alternatives/).

**Install:** `curl -fsSL https://voicestudio.sh/install | sh` on macOS and Linux; on Windows, `irm https://voicestudio.sh/install.ps1 | iex`

**Worth knowing:** the AGPL covers the app code only; the default OmniVoice weights are non-commercial (CC-BY-NC), so check each model's license before paid work. There's a closed-source paid Pro build and a planned paid Cloud API. Only clone a voice with its owner's permission. The README embeds a view-tracking pixel and contributors sign a CLA. Apple Silicon is required on macOS.

### heygen-com/hyperframes: HTML-to-MP4 video for AI agents

**Best for:** developers and coding-agent users who want to make or edit explainers, captions and product demos by writing HTML · **Language:** TypeScript · **License:** Apache-2.0 · **Latest release:** v0.10.15 (Dec 4, 2026)

HyperFrames renders HTML, CSS, JavaScript, media and seekable animations (GSAP, CSS, Lottie, Three.js, Anime.js, WAAPI) to MP4. It steps through every frame in headless Chrome and encodes with FFmpeg, so the same input gives the same output. It ships agent skills for Claude Code, Codex, Cursor and Gemini CLI, about 450 catalog blocks, a CLI with live preview, and rendering locally, in Docker, in the cloud or on AWS Lambda. It's the closest thing to an open-source AI video editor in this list, and gained +16,860 stars per 30 days with 163 contributors.

**Install:** `npx skills add heygen-com/hyperframes`, or by hand: `npx hyperframes init my-video && cd my-video && npx hyperframes preview`

**Worth knowing:** it's made by HeyGen. The framework is Apache-2.0, but the Studio app's built-in agent and premium video, voice and music models need the paid Pro plan ($25/month), and the README doesn't say whether Studio is open source. It's pre-1.0, and needs Node.js 22.19+ and FFmpeg. The README compares it directly with Remotion, which uses a source-available license.

### tashfeenahmed/freellmapi: one endpoint over free LLM API tiers

**Best for:** individual developers who want to pool many providers' free tiers behind one OpenAI-compatible API · **Language:** TypeScript · **License:** MIT · **Latest release:** v0.16.66 (Dec 5, 2026)

If you're looking for a free LLM API, this is the project most people starred in the November 2026 data. FreeLLMAPI is a self-hosted router: you add your own provider keys (stored AES-256-GCM encrypted in SQLite), and it picks a model per request, fails over on rate limits or errors, and tracks per-key usage to stay under each free cap. Beyond chat completions it serves embeddings, images, speech and transcription, plus Anthropic Messages, Gemini and Ollama-style APIs so Claude Code, Codex CLI and Gemini CLI can point at it. It had the highest percentage growth here, 34.3% per 30 days, and 155 contributors.

**Install:** `curl -fsSL https://freellmapi.co/install.sh | bash` (sets up a Docker container), then open `http://localhost:3001` and add provider keys.

**Worth knowing:** the README says it's for personal experimentation, not production, and each provider's terms still apply to proxied traffic. The model catalog comes from freellmapi.co; free installs get catalog updates 30 days late, and same-day updates cost $19 a year. Requests labeled with Claude model names may be answered by other free models unless you pin them. Its usage and provider counts are self-reported. The README positions it against OpenRouter, LiteLLM and Portkey.

### D4Vinci/Scrapling: a Python scraping framework with an MCP server

**Best for:** Python developers and AI agents that need to fetch, parse and crawl JavaScript-heavy or bot-protected pages · **Language:** Python · **License:** BSD-3-Clause · **Latest release:** v0.5.2 (Nov 29, 2026)

Scrapling combines HTTP fetching, stealth headless browsers and HTML parsing in one library. Fetchers can impersonate browser TLS fingerprints and render JavaScript through Playwright, and a Scrapy-like Spider API adds concurrent crawling, proxy rotation, pause and resume, and robots.txt support. "Adaptive" element tracking relocates elements after a site changes. It also ships an MCP server, an Agent Skill and page-to-Markdown output for RAG. It gained +14,393 stars per 30 days.

**Install:** `pip install "scrapling[fetchers]"` then `scrapling install`; for the MCP server, `pip install "scrapling[ai]"`

**Worth knowing:** it markets Cloudflare and CAPTCHA bypass; the README's own disclaimer says you must respect site terms, robots.txt and scraping and privacy laws. The README carries a long block of paid proxy vendor ads, and its speed benchmarks are self-reported. It's pre-1.0 with breaking changes in the latest release, and pull requests are limited to collaborators.

### HKUDS/DeepTutor: a self-hosted AI tutor

**Best for:** students and self-learners who want an LLM tutor grounded in their own documents · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v1.7.5 (Dec 3, 2026)

DeepTutor, from the University of Hong Kong's Data Intelligence Lab, is a learning workspace built around an LLM agent. It offers chat, quizzes, step-by-step solving, "Mastery Path" study plans, interactive "Books" generated from your sources, and a notebook with Anki flashcard export. Knowledge bases can use LlamaIndex, PageIndex, GraphRAG or LightRAG. It gained +11,643 stars per 30 days (22.0%) and has 410 contributors.

**Install:** `docker run --rm --name deeptutor -p 127.0.0.1:3782:3782 -v deeptutor-data:/app/data ghcr.io/hkuds/deeptutor:latest`

**Worth knowing:** it isn't a model; you plug in a hosted or local LLM. The feature surface is large and changes fast, including a breaking package split at 1.7.0. Desktop builds are labeled preview and Windows builds are unsigned. The README carries a sponsor ad for an API reseller.

### TauricResearch/TradingAgents: an AI research agent for markets

**Best for:** investors and analysts who want an agent to research companies, macro and risk with cited sources · **Language:** TypeScript · **License:** Apache-2.0 · **Latest release:** v1.0.2 (Dec 4, 2026)

TradingAgents is a terminal app: you ask a finance question, and a main agent plans the research, pulls data, runs calculations and can brief specialist sub-agents for equity research, macro, quant and risk. Built-in skills cover DCF, earnings previews and portfolio reviews, and every figure is tagged with its source. It works with OpenAI, Anthropic, Google, DeepSeek, OpenRouter or self-hosted models through vLLM or Ollama. It researches only and doesn't place trades. It added +10,319 stars per 30 days.

**Install:** `npm i -g @tauric/tradingagents`, then run `tradingagents`

**Worth knowing:** it's now a client for Tauric's commercial service: filings, statements and news come through a Tauric API key even if you use another model provider. v1.0 replaced the original multi-agent research framework from the arXiv paper, so older tutorials won't match. Output is not financial advice.

### rohitg00/ai-engineering-from-scratch: a free 542-lesson curriculum

**Best for:** programmers who want to learn ML, LLMs and agents by building small versions of each piece · **Language:** Python · **License:** MIT · **Latest release:** v2026.11.6 (Nov 30, 2026)

A free curriculum of 542 lessons in 20 phases, from math and deep learning through transformers, LLMs from scratch, MCP and tools, agents, multi-agent systems and production. Each lesson has docs and runnable code in Python, TypeScript, Rust, Julia or Go: you write a small version first, then see how production tools do the same job. Projects come with starter code and local graders, and you can install it as agent skills so a coding agent acts as your tutor. It gained +7,237 stars per 30 days.

**Install:** `npx skills add rohitg00/ai-engineering-from-scratch`, or clone the repository and run the setup check in `phases/00-setup-and-tooling`.

**Worth knowing:** it's learning material, not a tool. The README estimates about 306 hours for the full path. It's sponsor-supported.

### jingyaogong/minimind: train a tiny LLM on one GPU

**Best for:** learners who want to understand LLM training end to end on a consumer GPU · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v2 (Oct 21, 2025)

MiniMind is from-scratch PyTorch code for a very small language model (64M parameters dense, or 198M MoE with 64M active) structured like Qwen3. It covers the whole pipeline: tokenizer training, pretraining, SFT, LoRA, DPO, PPO/GRPO, tool calling, agentic RL and distillation, without high-level framework wrappers. It ships datasets, pretrained weights, an OpenAI-compatible server and a chat UI, and the models run in Ollama, vLLM and llama.cpp. It gained +6,866 stars per 30 days.

**Install:** `git clone --depth 1 https://github.com/jingyaogong/minimind && cd minimind && pip install -r requirements.txt`, or try a model with `ollama run jingyaogong/minimind-3`

**Worth knowing:** the main README and most datasets are in Chinese (there's a `README_en.md`). The models are tiny and, per the README, weak on facts: this is for learning. The author estimates pretraining plus SFT at about 2.3 hours on one RTX 3090.

### Comfy-Org/ComfyUI: the node-graph engine for local image and video generation

**Best for:** creators and developers who want full control over local diffusion and media-generation workflows · **Language:** Python · **License:** GPL-3.0 · **Latest release:** v0.47.0 (Dec 2, 2026)

ComfyUI lets you build generation pipelines by wiring nodes on a canvas and run them locally. It supports open models for image (SDXL, SD3.5, Flux, Qwen Image, HiDream), video (Wan 2.1/2.2, LTX-Video, HunyuanVideo), audio (ACE-Step, Stable Audio), 3D and text. Workflows are saved as JSON inside the generated files, so dropping an output back on the canvas restores the workflow. At almost 150,000 stars it still added +5,585 per 30 days, with 369 contributors and 5,294 closed issues.

**Install:** the Comfy Desktop installer on Windows and macOS, or `pip install comfy-cli && comfy install`

**Worth knowing:** GPL-3.0. Optional paid "API nodes" call closed cloud models; run with `--offline` to disable them. There's a commercial side (Comfy Cloud and Enterprise licensing). The README says big models can run on 4 GB VRAM plus 8 GB RAM through offloading, and its performance claims are its own.

### lightpanda-io/browser: a headless browser built from scratch

**Best for:** scraping, automation and AI agents that need a lighter alternative to headless Chrome · **Language:** Zig · **License:** AGPL-3.0 · **Latest release:** 1.0.7 (Dec 4, 2026)

Lightpanda is a headless browser written in Zig, not a Chromium or WebKit fork. It uses V8 for JavaScript and supports DOM APIs, Fetch, cookies, forms, proxies and network interception. It exposes a CDP server for Puppeteer and Playwright, WebDriver BiDi, a native MCP server, a `fetch` command that outputs HTML, Markdown, PNG or PDF, and an LLM-driven agent mode. It gained +3,447 stars per 30 days, with +1,205 commits per 30 days.

**Install:** `brew install lightpanda-io/browser/lightpanda`, then `lightpanda serve --host 127.0.0.1 --port 9222`

**Worth knowing:** AGPL-3.0 matters if you offer it as a network service. Telemetry is on by default (`LIGHTPANDA_DISABLE_TELEMETRY=true` turns it off). The speed and memory claims against Chrome are the vendor's own benchmark, and web-platform coverage is still incomplete. There's no native Windows build (use WSL2) and no musl/Alpine support.

### Thysrael/Horizon: an AI-curated daily news briefing

**Best for:** people who want a personal, AI-filtered daily digest from feeds, forums and social sources · **Language:** Python · **License:** MIT

Horizon collects items from RSS, Hacker News, Reddit, Telegram, X, GitHub, Google News and more. An LLM scores each item against a profile such as tech-news or ai-creator, drops low scores, merges duplicates and adds context and community discussion. It writes English and Chinese Markdown briefings you can publish to GitHub Pages or send by email, Slack, Discord and other webhooks. It works with OpenAI, Claude, Gemini, DeepSeek or Ollama, and grew 30.3% per 30 days, the second-fastest rate here.

**Install:** `git clone https://github.com/Thysrael/Horizon.git && cd Horizon && uv sync`, then `uv run horizon-wizard` and `uv run horizon`

**Worth knowing:** there are no tagged releases; you run from main. Several sources rely on scraping or third-party APIs (X needs an Apify account), so check each site's terms. Community support is mostly a QQ group.

### The-PR-Agent/pr-agent: self-hosted AI pull request review

**Best for:** teams that want AI PR descriptions and reviews on their own infrastructure with their own LLM keys · **Language:** Python · **License:** MIT · **Latest release:** v0.51.0 (Nov 30, 2026)

PR-Agent posts LLM reviews as PR comments. Commands like `/describe`, `/review` and `/ask` run from comments or the CLI, on GitHub, GitLab, Bitbucket, Azure DevOps and Gitea. It runs as a GitHub Action, CLI, Docker container or webhook server, and works with OpenAI, Claude, Gemini, DeepSeek, Mistral or anything LiteLLM reaches, including Ollama. It grew 21.2% per 30 days and has 499 contributors.

**Install:** `pip install "pr-agent[github]"`, then `pr-agent --pr_url <PR_URL> review`; or add a workflow using `the-pr-agent/pr-agent@main`.

**Worth knowing:** Qodo donated it and it's now community-maintained; it isn't Qodo's current commercial product. v0.51.0 has breaking changes (`/improve` now runs `/review`), and Docker images moved from `codiumai/pr-agent` to `pragent/pr-agent`. Your code goes to whichever LLM provider you configure.

## Takeaways

- **Local voice is the breakout category.** VoiceStudio added +24,009 stars at a 30-day pace, more than any project except rea. Read the model licenses: the app is AGPL, but its default voice weights are non-commercial. More options are in our [ElevenLabs alternatives guide](/best/open-source-elevenlabs-alternatives/).
- **AI video is being built as code.** HyperFrames (+16,860) treats video as HTML that coding agents can write, while ComfyUI keeps growing as the engine for open video models like Wan and HunyuanVideo.
- **Developers want free model access.** freellmapi had the highest percentage growth of the 13 (34.3%). Pooling free tiers is useful for experiments, but the project itself warns against production use. If you want to avoid API limits entirely, see our [local LLM tools roundup](/best/local-llm-tools/).
- **Learning repos are a large share of attention.** ai-engineering-from-scratch, minimind and DeepTutor together added more than 25,000 stars per 30 days. Several of the newest high-growth repos here (rea, VoiceStudio, freellmapi) passed 60,000 stars within eight months of creation, so check contributors, issues and releases as well as stars.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and scaled the change to a 30-day pace. Windows ran between October 16 and December 5, so every "per 30 days" figure is a pace, not a raw count. Star counts in the tables are from the end of each window.

The pool is the 582 repositories with usable November snapshots on [Awesome Opensource AI](/lists/awesome-opensource-ai/), excluding forks, archived repositories, awesome lists, and repositories already covered in our [AI agent guides](/best/open-source-ai-agents/). We left out cactus-compute/cactus because its star and commit counts jumped when another repository was merged into it mid-month. Project details, licenses, releases, contributor and closed-issue counts were read from each repository on December 6, 2026. Benchmark claims are the projects' own. We repeat this every month and update the page in place.

Stars measure attention, not quality. Before you adopt anything, run through our [repository shortlisting checklist](/blog/how-to-shortlist-github-repositories/).

## More open-source AI tool guides

- [Best local LLM tools](/best/local-llm-tools/)
- [Best open-source ElevenLabs alternatives and local TTS](/best/open-source-elevenlabs-alternatives/)
- [Underrated open-source AI tools under 10,000 stars](/best/underrated-open-source-ai-tools/)
- [New open-source AI tools of 2026](/best/new-open-source-ai-tools/)
- [Best open-source AI agents on GitHub](/best/open-source-ai-agents/)

Browse the full catalog on [Awesome Opensource AI](/lists/awesome-opensource-ai/), or sort any list by star growth in [repository search](/repos/).
