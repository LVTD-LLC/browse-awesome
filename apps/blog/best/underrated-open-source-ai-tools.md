---
title: "Underrated open-source AI tools under 10,000 stars"
seo_title: Underrated Open-Source AI Tools Under 10K Stars (2026)
description: >-
  Open-source AI projects on GitHub with fewer than 10,000 stars but steady growth
  or development, from a local model-swapping proxy and LLM gateways to KV-cache
  infrastructure, document extraction and RL training, with install notes and
  caveats. Refreshed monthly from Browse Awesome snapshots.
meta_description: Underrated open-source AI tools under 10,000 GitHub stars, from llama-swap and LLM gateways to RAG and RL training. Refreshed monthly.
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
  - Hidden gems
  - LLM gateways
  - Self-hosted LLM
  - LLM serving
keywords:
  - underrated GitHub repos
  - open source AI projects
  - self hosted LLM
  - LLM gateway
  - model swapping llama.cpp
featured_repositories:
  - mostlygeek/llama-swap
  - theroyallab/tabbyAPI
  - Mobile-Artificial-Intelligence/maid
  - maximhq/bifrost
  - llm-d/llm-d
  - kvcache-ai/Mooncake
  - kenn-io/agentsview
  - vitali87/code-graph-rag
  - shcherbak-ai/contextgem
  - michaelfeil/infinity
  - ASCIT31/Dark-Moon
  - PrimeIntellect-ai/prime-rl
faq:
  - question: What are some underrated open-source AI tools?
    answer: >-
      In the November 2026 edition, twelve projects under 10,000 GitHub stars stood out to us:
      llama-swap for switching local models, tabbyAPI and Maid for running models locally,
      Bifrost, llm-d and Mooncake for gateways and serving at scale, agentsview and
      code-graph-rag for developers, ContextGem and Infinity for documents and RAG,
      Dark-Moon for authorized pentesting, and prime-rl for RL training. Each was growing or
      actively developed, and each has caveats listed on this page.
  - question: How do I switch between local models automatically?
    answer: >-
      llama-swap is a single Go binary that sits in front of local inference servers such
      as llama.cpp or vLLM. It reads the model name in each OpenAI- or Anthropic-style
      request and starts or stops the matching server, with optional TTL auto-unload. You
      describe each model and its launch command in a YAML config.
  - question: What is an LLM gateway?
    answer: >-
      An LLM gateway is a proxy that puts many model providers behind one API, usually
      OpenAI-compatible, and adds things like failover, load balancing across keys,
      caching, rate limits and budgets. Bifrost is a self-hosted example written in Go
      that supports 23+ providers. For local models only, llama-swap plays a similar
      routing role on one machine.
  - question: How do you pick hidden-gem repositories?
    answer: >-
      A repository had to finish the measured month with fewer than 10,000 stars, start with at least
      1,000, and either gain at least 40 stars or add at least 50 commits per 30 days. From
      the repositories that passed, we hand-picked the most useful after reading each README,
      license and release history.
---

**Short answer:** in the latest edition (November 2026 data), the most useful under-the-radar open-source AI projects were mostly **plumbing**: [llama-swap](#mostlygeekllama-swap-swap-local-models-on-demand-behind-one-endpoint) for switching local models on demand, [Bifrost](#maximhqbifrost-a-self-hosted-gateway-for-23-llm-providers) as a self-hosted LLM gateway, and [llm-d](#llm-dllm-d-distributed-llm-serving-on-kubernetes) and [Mooncake](#kvcache-aimooncake-shared-kv-cache-for-large-inference-clusters) for serving models at cluster scale. None of them had 10,000 stars at the end of the measured window.

The AI repositories with six-figure star counts are easy to find. This list is for the next tier down: projects with a real user base, steady work, and much less attention. To qualify, a repository had to finish the measured month with **fewer than 10,000 stars**, start with **at least 1,000**, and either **gain at least 40 stars or add at least 50 commits per 30 days**. We then hand-picked twelve for usefulness after reading each README, license and release page. It's a filter, not an endorsement: check each project against your own needs. This is part of our [best open-source AI tools](/best/open-source-ai-tools/) guides.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI tools report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Bifrost is about to outgrow this list.** It ended its measured window at 9,784 stars and had passed 10,000 by December 6, 2026.
- **Two license surprises.** Infinity's v3 server uses a custom "Infinity Restricted MIT License" even though GitHub labels it MIT, and Dark-Moon moved from GPL-3.0 to AGPL-3.0 with v1.7.0.

**Quick picks by job**

- **Switch between local models automatically:** [mostlygeek/llama-swap](#mostlygeekllama-swap-swap-local-models-on-demand-behind-one-endpoint)
- **Serve EXL3 quantized models on an NVIDIA GPU:** [theroyallab/tabbyAPI](#theroyallabtabbyapi-an-openai-compatible-server-for-exllamav3)
- **Run GGUF models on an Android phone:** [Mobile-Artificial-Intelligence/maid](#mobile-artificial-intelligencemaid-local-and-remote-llm-chat-on-android)
- **Put many LLM providers behind one API:** [maximhq/bifrost](#maximhqbifrost-a-self-hosted-gateway-for-23-llm-providers)
- **Serve open models at scale on Kubernetes:** [llm-d/llm-d](#llm-dllm-d-distributed-llm-serving-on-kubernetes)
- **Search past coding agent sessions and track token spend:** [kenn-io/agentsview](#kenn-ioagentsview-search-and-cost-track-your-coding-agent-sessions)
- **Ask questions about a large codebase:** [vitali87/code-graph-rag](#vitali87code-graph-rag-query-a-codebase-as-a-knowledge-graph)
- **Extract typed data from contracts and other documents:** [shcherbak-ai/contextgem](#shcherbak-aicontextgem-extract-typed-source-linked-data-from-documents)
- **Self-host embeddings and reranking:** [michaelfeil/infinity](#michaelfeilinfinity-a-self-hosted-embedding-and-reranking-server)
- **Train open LLMs with reinforcement learning:** [PrimeIntellect-ai/prime-rl](#primeintellect-aiprime-rl-asynchronous-rl-training-for-open-llms)

| Repository | What it does | Stars (end) | Commits per 30 days |
| --- | --- | --- | --- |
| [mostlygeek/llama-swap](https://github.com/mostlygeek/llama-swap) | Hot-swap proxy for local model servers | 6,331 | +58 |
| [theroyallab/tabbyAPI](https://github.com/theroyallab/tabbyAPI) | OpenAI-compatible ExLlamaV3 server | 1,540 | +50 |
| [Mobile-Artificial-Intelligence/maid](https://github.com/Mobile-Artificial-Intelligence/maid) | Android app for local and remote LLMs | 2,792 | +2 |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | Self-hosted LLM gateway | 9,784 | +970 |
| [llm-d/llm-d](https://github.com/llm-d/llm-d) | Distributed LLM serving on Kubernetes | 5,371 | +86 |
| [kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake) | KV cache transfer and storage | 7,143 | +336 |
| [kenn-io/agentsview](https://github.com/kenn-io/agentsview) | Coding agent session browser | 6,577 | +737 |
| [vitali87/code-graph-rag](https://github.com/vitali87/code-graph-rag) | Knowledge-graph RAG for codebases | 5,452 | +2,431 |
| [shcherbak-ai/contextgem](https://github.com/shcherbak-ai/contextgem) | LLM extraction from documents | 2,099 | +104 |
| [michaelfeil/infinity](https://github.com/michaelfeil/infinity) | Embedding and reranking server | 2,992 | +212 |
| [ASCIT31/Dark-Moon](https://github.com/ASCIT31/Dark-Moon) | AI penetration testing agents | 1,295 | +83 |
| [PrimeIntellect-ai/prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) | Asynchronous RL training for LLMs | 2,283 | +246 |

## Local model plumbing

### mostlygeek/llama-swap: swap local models on demand behind one endpoint

**Best for:** home-lab and local-AI setups running several models behind one OpenAI- or Anthropic-compatible endpoint · **Language:** Go · **License:** MIT · **Latest release:** v279 (Dec 4, 2026)

llama-swap is a single Go binary that sits in front of local inference servers like llama.cpp, vLLM and stable-diffusion.cpp, and starts or stops them based on the model named in each request. It exposes OpenAI-compatible endpoints (chat, completions, responses, embeddings, audio, images, realtime), the Anthropic messages API, and llama.cpp extras such as rerank and infill. You can auto-unload idle models with a TTL, run several at once through a swap matrix, and launch backends as Docker or Podman containers. A web UI adds a playground, token metrics, request inspection and live logs, and there's a Prometheus endpoint. It gained about 248 stars per 30 days to reach 6,331.

**Install:** `brew tap mostlygeek/llama-swap && brew install llama-swap && llama-swap --config path/to/config.yaml --listen localhost:8080` (Docker images, WinGet, MacPorts and release binaries also exist)

**Worth knowing:** it only manages processes and routes requests; it doesn't run models itself, and you write the YAML config. The WinGet and MacPorts packages are community-maintained. It also appears in our [local LLM tools roundup](/best/local-llm-tools/), next to the model runners it sits in front of.

### theroyallab/tabbyAPI: an OpenAI-compatible server for ExLlamaV3

**Best for:** local LLM users on NVIDIA (or some AMD) GPUs who want an API server for EXL3 quantized models · **Language:** Python · **License:** AGPL-3.0

TabbyAPI is the official API server for ExLlamaV3, built on FastAPI. It offers an OpenAI-compatible API with model loading and unloading, Hugging Face downloads, embedding models, JSON schema, regex and EBNF constrained output, speculative decoding with draft models, tool calling and continuous batching with paged attention. It supports EXL3 (recommended) and FP16/BF16 models. It's a small but steady project: about 50 commits per 30 days and 1,540 stars.

**Install:** `docker pull ghcr.io/theroyallab/tabbyapi:latest`, then `docker run --gpus all --shm-size=8g --name tabbyapi -p 5000:5000 -v /path/to/models:/app/models ghcr.io/theroyallab/tabbyapi:latest` (see the Wiki for non-Docker installs)

**Worth knowing:** it needs an NVIDIA GPU with CUDA 12.8 or 13 (paged-attention batching needs Ampere or newer), or the ROCm image for AMD Radeon RX 7900 cards. The README calls it a hobby project for a small number of users, not meant for production servers. It's a rolling release with no tagged versions, and the README warns that only the GitHub repo is official; other sites claiming to be TabbyAPI may be malicious.

### Mobile-Artificial-Intelligence/maid: local and remote LLM chat on Android

**Best for:** chatting with GGUF models on an Android phone, or with your own API keys · **Language:** TypeScript · **License:** MIT · **Latest release:** v3.0.0 (Mar 10, 2026)

Maid is a React Native Android app that runs GGUF models fully on the device through llama.cpp, with no internet needed. It can also connect to remote providers with your own key, including Anthropic, OpenAI, DeepSeek, Mistral, Ollama and a self-hosted LiteLLM proxy. You can download curated Hugging Face models (Qwen, Phi, TinyLlama and others) in the app or load any local GGUF file, and export or import chats as JSON. It gained about 47 stars per 30 days to 2,792.

**Install:** the APK from GitHub Releases or Google Play. To build: `git clone https://github.com/Mobile-Artificial-Intelligence/maid.git && yarn install && yarn build-android`

**Worth knowing:** Android only; the README lists no iOS or desktop builds. Development was quiet in November (about 2 commits per 30 days) and the last release was in March, so it made this list on star growth, not activity. The README says no telemetry and no ads, and it lists a few smaller sponsor-style providers next to the major ones.

## LLM gateways and serving at scale

### maximhq/bifrost: a self-hosted gateway for 23+ LLM providers

**Best for:** teams putting many LLM providers behind one OpenAI-compatible endpoint with budgets and fallbacks · **Language:** Go · **License:** Apache-2.0 · **Latest release:** transports/v2.8.0 (Dec 2, 2026)

Bifrost is an LLM gateway written in Go. It puts 23+ providers, including OpenAI, Anthropic, AWS Bedrock, Google Vertex, Azure, Mistral, Ollama and Groq, behind one OpenAI-compatible API, with automatic failover between providers and models, load balancing across keys, semantic caching and MCP tool support. Governance comes through virtual keys, rate limits and budgets, and a built-in web UI handles configuration and monitoring, with Prometheus metrics and tracing. It was the fastest grower on this list, at about 809 stars and 970 commits per 30 days. It ended its measured window at 9,784 stars and had passed 10,000 by December 6.

**Install:** `npx -y @maximhq/bifrost` (or `docker run -p 8080:8080 maximhq/bifrost`), then open http://localhost:8080

**Worth knowing:** it's open-core: clustering, adaptive load balancing, guardrails, custom plugins and some MCP gateway features are listed as enterprise. It's built by Maxim, an observability company, and includes a Maxim plugin. The latency figures are self-reported and don't agree with each other: the README says about 11 µs of overhead at 5,000 RPS, while the repository description says under 200 µs. GitHub's "latest release" points at an enterprise build; the open gateway releases are tagged `transports/vX`.

### llm-d/llm-d: distributed LLM serving on Kubernetes

**Best for:** platform teams serving open LLMs at scale on Kubernetes across GPU or TPU fleets · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v1.0.0 (Oct 20, 2026)

llm-d is an orchestration layer that sits above model servers like vLLM and SGLang on Kubernetes. It adds prefix-cache-aware and load-aware routing, tiered KV-cache offloading to CPU or disk, prefill/decode disaggregation and wide expert parallelism for very large MoE models. It also covers session-aware routing for agent workloads, multi-tenant flow control, SLO-aware autoscaling and OpenAI-compatible batch APIs. It's a CNCF sandbox project founded by Red Hat, Google Cloud, IBM Research, CoreWeave and NVIDIA, and it gained about 395 stars per 30 days to 5,371.

**Install:** follow the [quickstart](https://llm-d.ai/docs/getting-started/quickstart); deployments use the Helm charts in the "well-lit path" guides.

**Worth knowing:** this is infrastructure for production clusters, not a single-machine tool. You need a Kubernetes cluster with accelerators, and fast interconnects for the disaggregated and wide-EP setups. Performance numbers come from vendor and partner blogs, and 1.0 only shipped in October 2026.

### kvcache-ai/Mooncake: shared KV cache for large inference clusters

**Best for:** infrastructure teams running multi-node inference or RL training with vLLM, SGLang or TensorRT-LLM · **Language:** C++ · **License:** Apache-2.0 · **Latest release:** v0.3.14 (Nov 3, 2026)

Mooncake is the serving infrastructure behind Moonshot AI's Kimi. It separates prefill and decode clusters and pools spare CPU memory, DRAM and SSD across GPU nodes into a shared KV cache. Its Transfer Engine moves data over TCP, RDMA, NVLink, CXL, NVMe-oF, AWS EFA and other transports, and Mooncake Store adds a distributed KV cache and model-weight store with replication. It's integrated into SGLang, vLLM, TensorRT-LLM, LMDeploy and LMCache, and added about 336 commits per 30 days.

**Install:** `pip install mooncake-transfer-engine` (CUDA below 13.0) or `pip install mooncake-transfer-engine-cuda13` (CUDA 13.0 and up)

**Worth knowing:** it's built for Linux GPU clusters, not hobby setups, and the best performance needs RDMA-capable networking. Throughput figures (75% more requests for Kimi, up to 87 or 190 GB/s transfer) are the authors' own. It's still pre-1.0, with over 1,200 open issues and PRs.

## Developer tools

### kenn-io/agentsview: search and cost-track your coding agent sessions

**Best for:** heavy Claude Code, Codex and other coding agent users who want past sessions and token spend in one place · **Language:** Go · **License:** MIT · **Latest release:** v0.50.0 (Dec 5, 2026)

agentsview finds session logs from more than 50 coding agents on your machine, including Claude Code, Codex and Aider, syncs them into a local SQLite database and serves a web UI at 127.0.0.1:8080. You get full-text search, optional semantic search through embeddings, an activity heatmap and stats. `agentsview report usage` produces daily token and cost reports broken down by model across all your agents. It added about 737 commits per 30 days and is the only project on this list created in 2026; it also appears in our [new AI tools of 2026 page](/best/new-open-source-ai-tools/).

**Install:** `curl -fsSL https://agentsview.io/install.sh | bash` (or `brew install --cask agentsview`; there's a PowerShell installer for Windows), then `agentsview serve`

**Worth knowing:** it's pre-1.0 and releases often. The README says data stays local and the update check can be turned off, but telemetry is described in a separate "Usage Reporting" doc, so read that before installing. Amp support is deprecated because Amp now stores threads server-side.

### vitali87/code-graph-rag: query a codebase as a knowledge graph

**Best for:** developers on large or multi-language monorepos who want to ask questions about code structure and make grounded edits · **Language:** Python · **License:** MIT · **Latest release:** v0.7.180 (Dec 1, 2026)

code-graph-rag parses a repository with Tree-sitter, plus compiler front-ends where available, into a graph of functions, classes, modules and their relationships, stored in an embedded SQLite file by default (Memgraph or Neo4j are options). Its `cgr` CLI turns natural-language questions into Cypher queries, retrieves code, and makes AST-based edits with a diff preview. It can also find dead code, run ast-grep rewrites, and run as an MCP server for tools like Claude Code. Full support covers 15 languages, including Python, TypeScript, Rust, Go, Java, C/C++ and C#. It recorded the most commits on this list, about 2,431 per 30 days.

**Install:** `uv tool install "code-graph-rag[treesitter-full,ast-grep,semantic]"`, then `cgr start --repo-path /path/to/repo --update-graph && cgr start --repo-path /path/to/repo`

**Worth knowing:** it needs Python 3.12+, ripgrep and an LLM provider. It's pre-1.0, and git tags run ahead of PyPI, which only ships about every 50th version. `--clean` wipes every project in the shared graph. Paid managed-cloud and on-prem services exist, and the CLI prints a GitHub Sponsors line after commands (set `CGR_SPONSOR_PLEDGE=false` to hide it).

## Documents and RAG

### shcherbak-ai/contextgem: extract typed, source-linked data from documents

**Best for:** developers extracting typed, source-referenced data from contracts and other documents · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v1.7.0 (Dec 1, 2026)

ContextGem is a Python framework where you declare what to extract (aspects and typed concepts), and it writes the prompts, validates the output and maps each item back to the paragraph or sentence it came from, with optional justifications. It works with cloud or local models through LiteLLM, including OpenAI, Anthropic, Google, Azure, Ollama and LM Studio. Since 1.0 it can also use decision models for closed yes/no, label or rating questions, returning probabilities with a threshold you set. An optional Docling extra converts PDF and DOCX files. It added about 104 commits per 30 days.

**Install:** `uv add contextgem` (or `pip install -U contextgem`); with file conversion, `uv add "contextgem[docling]"`

**Worth knowing:** it needs Python 3.11+. 1.0 brought breaking changes from 0.x, with a migration guide. Quality depends on the model, and the README warns that small local LLMs may not follow its detailed prompts well. Decision-model support leans on specific vendor services.

### michaelfeil/infinity: a self-hosted embedding and reranking server

**Best for:** teams self-hosting embedding, reranking or classification models behind a REST API for search and RAG · **Language:** C++ · **License:** Infinity Restricted MIT for the v3 server (GitHub shows MIT) · **Latest release:** v3.0.0 (Oct 26, 2026)

Infinity serves embedding, reranking and classification models over a REST API, including an OpenAI-style `/v1/embeddings` endpoint. The v3 server is written in Rust on top of LibTorch, with packed batches and token-based scheduling. It supports dense text and multimodal embeddings, ColBERT-style token vectors, SPLADE sparse embeddings, reranking and token classification such as NER, and by default puts a full model replica on every visible CUDA GPU. Star growth was flat (about 23 per 30 days), but it added about 212 commits per 30 days around the v3 release.

**Install:** `docker run --rm --gpus all -p 8000:8000 -v infinity-cache:/data ghcr.io/michaelfeil/infinity_v3:nvidia-3.0.0 --model-id sentence-transformers/all-MiniLM-L6-v2 --torch-device cuda --dtype bfloat16 --hostname 0.0.0.0 --port 8000`

**Worth knowing:** read the license before you deploy. The v3 server uses a custom "Infinity Restricted MIT License" that bans use on 25 named cloud providers, Modal and Nebius among them, for any purpose including research and personal use. It isn't an OSI license, even though GitHub labels the repo MIT; the older Python v2 packages remain MIT. The Docker image needs an Ampere-or-newer NVIDIA GPU, each GPU must fit the whole model, and it's largely a one-maintainer project.

## Security

### ASCIT31/Dark-Moon: an AI penetration testing agent suite

**Best for:** security teams and red teamers running authorized, self-hosted pentests, including from CI/CD · **Language:** Python · **License:** AGPL-3.0 · **Latest release:** v1.7.0 (Nov 20, 2026)

Dark-Moon takes a target on the command line and an orchestrator sends out about 50 specialist agents covering web apps, APIs, Active Directory, Kubernetes, cloud, CI/CD, IoT firmware and LLM endpoints. The model doesn't run commands directly: every action goes through a logged MCP layer to more than 140 tools in a Docker toolbox, and each finding comes with the exact command and its raw output. A "Privacy Gateway" swaps real IPs, hosts and credentials for placeholders before the model sees them. It works with cloud models or local ones through Ollama or llama.cpp, and it had the highest percentage growth on this list, about 20.7% at a 30-day pace.

**Install:** `git clone https://github.com/ASCIT31/Dark-Moon.git && cd Dark-Moon && ./install.sh`, then `./darkmoon.sh "TARGET: example.com"`

**Worth knowing:** it's an offensive tool, so only point it at systems you're authorized to test. The license moved from GPL-3.0 to AGPL-3.0 with v1.7.0; v1.6.0 and earlier stay GPL-3.0. It's open-core, with the web dashboard, automated remediation PRs and some integrations in a paid Pro tier. The headline "57 vulnerabilities on Juice Shop" result is self-run with Claude Opus 4.6 and, as the README says, hasn't been independently reproduced.

## Training

### PrimeIntellect-ai/prime-rl: asynchronous RL training for open LLMs

**Best for:** ML teams running RL, SFT or pretraining on open LLMs, from one GPU to multi-node clusters · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.12.0 (Dec 4, 2026)

prime-rl is a framework for fully asynchronous reinforcement learning on language models, aimed at agentic training. It trains with FSDP2 and runs inference with vLLM, with expert and context parallelism, and also covers SFT, pretraining, LoRA and evals. It plugs into the verifiers and prime-envs environment libraries and ships launch-ready recipes for models from Qwen, DeepSeek, GLM, MiniMax, NVIDIA Nemotron, gpt-oss and others. It added about 246 commits per 30 days.

**Install:** `curl -sSL https://raw.githubusercontent.com/PrimeIntellect-ai/prime-rl/main/scripts/install.sh | bash` (or clone, init submodules, install uv and run `uv sync --all-extras`)

**Worth knowing:** it's developed and tested only on NVIDIA GPUs. The SFT test needs one GPU, the full RL stack at least two, and multi-node runs use SLURM. The claim that it scales to 1T+ parameter MoE models on 1,000+ GPUs is Prime Intellect's own. It's pre-1.0, and the quick setup pipes a remote script into bash, so read it first.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and scaled the star and commit changes to a 30-day pace. Windows ran between October 16 and December 5, so every "per 30 days" figure is a pace, not a calendar-month count, and "Stars (end)" is the count at the end of each repository's window.

The pool is the 582 repositories with usable November snapshots on [Awesome Opensource AI](/lists/awesome-opensource-ai/), excluding forks, archived repositories, awesome lists, and repositories already covered in our [AI agent guides](/best/open-source-ai-agents/). We left out cactus-compute/cactus because its star and commit counts jumped when another repository was merged into it mid-month. For this page, a repository had to end the window under 10,000 stars, start with at least 1,000, and either gain at least 40 stars or add at least 50 commits per 30 days; we then picked twelve by hand after reading each README. Project details were read from each repository on December 6, 2026, and benchmark claims are the projects' own. Before adopting a small project, run it through our [repository shortlisting checklist](/blog/how-to-shortlist-github-repositories/). We repeat this every month and update the page in place.

## More open-source AI tool guides

- [Best open-source AI tools on GitHub](/best/open-source-ai-tools/)
- [Best local LLM tools](/best/local-llm-tools/)
- [Best open-source ElevenLabs alternatives and local TTS](/best/open-source-elevenlabs-alternatives/)
- [New open-source AI tools of 2026](/best/new-open-source-ai-tools/)
