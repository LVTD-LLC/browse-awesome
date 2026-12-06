---
title: "Best local LLM tools (2026): Ollama, Open WebUI and alternatives"
seo_title: Best Local LLM Tools on GitHub (2026) — Updated Monthly
description: >-
  What a local LLM is, what you need to run one, and the open-source local LLM
  tools on GitHub worth knowing: model runners, chat UIs, private document
  assistants, low-VRAM and CPU engines, fine-tuning kits and servers, ranked by
  development activity and refreshed monthly from Browse Awesome snapshots.
meta_description: The best local LLM tools on GitHub, from Ollama to Open WebUI, ranked by commits with install notes. Refreshed monthly from Browse Awesome snapshots.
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
  - Local LLM
  - Self-hosted AI
  - Fine-tuning
  - GitHub development activity
keywords:
  - local llm
  - self hosted llm
  - local ai
  - best local llm
  - run llm locally
  - ollama alternative
  - lm studio alternative
  - open webui
  - llm on cpu
featured_repositories:
  - ollama/ollama
  - unslothai/unsloth
  - jundot/omlx
  - exo-explore/exo
  - open-webui/open-webui
  - Mintplex-Labs/anything-llm
  - MODSetter/SurfSense
  - khoj-ai/khoj
  - lyogavin/airllm
  - FareedKhan-dev/kimi-k3-in-c
  - microsoft/BitNet
  - MakazhanAlpamys/Soup
  - hiyouga/LlamaFactory
  - mostlygeek/llama-swap
  - openvinotoolkit/openvino
  - GeeeekExplorer/nano-vllm
faq:
  - question: What is a local LLM?
    answer: >-
      A local LLM is a large language model whose weights you download and run on your own
      computer or server instead of calling a cloud API. Tools such as Ollama download the
      model and expose it on localhost, so prompts and documents don't have to leave your
      machine. Each model's weights carry their own license, separate from the tool's license.
  - question: What is the best way to run an LLM locally?
    answer: >-
      For most people, start with Ollama: install it, run a command like `ollama run gemma4`,
      and it serves the model through a REST API on localhost:11434. Add Open WebUI if you
      want a ChatGPT-style browser interface on top. On Apple Silicon, oMLX is a Mac-only
      server built on MLX with SSD caching for long coding-agent sessions.
  - question: Can I run an LLM on a CPU or with 4 GB of VRAM?
    answer: >-
      Yes, with trade-offs. AirLLM loads one layer at a time onto the GPU, and its README says
      70B models run on 4 GB of VRAM, but generation is slow and it needs a lot of disk space.
      Microsoft's BitNet runs 1.58-bit models fast on CPUs, but only models trained that way,
      and the official ones top out around 2.4B parameters. kimi-k3-in-c runs a 2.78-trillion-parameter
      model on a CPU in about 8 GB of RAM, at tens of seconds per token.
  - question: What are good Ollama or LM Studio alternatives?
    answer: >-
      Unsloth is a desktop app that runs models like LM Studio and also fine-tunes them.
      On a Mac, oMLX is a menu-bar server with an OpenAI-compatible API. If you run
      llama.cpp or vLLM yourself, llama-swap loads and unloads models on demand behind one
      endpoint, and AnythingLLM ships its own built-in local engine alongside chat-with-docs.
---

**Short answer:** a **local LLM** is a language model you download and run on your own machine instead of calling a cloud API, so your prompts and files stay with you. What you need is mostly memory: the bigger the model, the more RAM or GPU VRAM it takes, though some tools below trade speed for running large models on small hardware. **Start with [Ollama](#ollamaollama-the-default-way-to-run-open-models-locally)** to run models, and add **[Open WebUI](#open-webuiopen-webui-a-self-hosted-chatgpt-style-interface)** if you want a ChatGPT-style chat page in your browser.

After that, the right tool depends on your hardware and your job. Below are 16 open-source local LLM projects from the [Awesome Opensource AI](/lists/awesome-opensource-ai/) list that were growing or actively developed in the latest edition (November 2026 data), grouped by job. It's part of our [best open-source AI tools](/best/open-source-ai-tools/) guides.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI tools report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Three projects recorded no commits in the window:** microsoft/BitNet, khoj-ai/khoj and GeeeekExplorer/nano-vllm. Khoj's team now promotes a new project called Pipali, so check activity before you adopt it.
- **cactus-compute/cactus was left out** because its star and commit counts jumped when another repository was merged into it mid-month.

## Which local LLM tool should you use?

- **You're a beginner and want a model running in minutes:** [ollama/ollama](#ollamaollama-the-default-way-to-run-open-models-locally)
- **You want a desktop app that runs and fine-tunes models:** [unslothai/unsloth](#unslothaiunsloth-a-desktop-app-to-run-and-train-models)
- **You're on Apple Silicon:** [jundot/omlx](#jundotomlx-a-menu-bar-model-server-for-apple-silicon), or [exo-explore/exo](#exo-exploreexo-pool-several-macs-into-one-cluster) if you have several Macs
- **You have low VRAM or only a CPU:** [lyogavin/airllm](#lyogavinairllm-large-models-on-a-4-gb-gpu), [microsoft/BitNet](#microsoftbitnet-fast-cpu-inference-for-1-bit-models) or, for a demonstration, [FareedKhan-dev/kimi-k3-in-c](#fareedkhan-devkimi-k3-in-c-a-trillion-parameter-model-on-one-cpu)
- **You switch between several models:** [mostlygeek/llama-swap](#mostlygeekllama-swap-load-models-on-demand-behind-one-endpoint)
- **You need a chat UI for a team:** [open-webui/open-webui](#open-webuiopen-webui-a-self-hosted-chatgpt-style-interface)
- **You want to chat with private documents (RAG):** [Mintplex-Labs/anything-llm](#mintplex-labsanything-llm-private-chat-with-your-documents), [MODSetter/SurfSense](#modsettersurfsense-an-offline-notebooklm-alternative) or [khoj-ai/khoj](#khoj-aikhoj-a-self-hosted-second-brain)
- **You want to fine-tune a model locally:** [MakazhanAlpamys/Soup](#makazhanalpamyssoup-fine-tuning-from-one-yaml-file), [hiyouga/LlamaFactory](#hiyougallamafactory-fine-tuning-with-a-cli-or-web-ui) or Unsloth
- **You deploy on Intel CPUs, GPUs or NPUs:** [openvinotoolkit/openvino](#openvinotoolkitopenvino-optimized-inference-on-intel-hardware)

## The most actively developed local LLM tools

Commits show a project is moving, not that it's better. Three projects recorded no commits in the window.

| Repository | What it does | Stars (end) | Commits per 30 days |
| --- | --- | --- | --- |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | Run and fine-tune models | 80,567 | +3,596 |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | Self-hosted chat interface | 159,828 | +1,295 |
| [MakazhanAlpamys/Soup](https://github.com/MakazhanAlpamys/Soup) | Fine-tuning from one YAML | 10,770 | +1,154 |
| [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense) | Offline document assistant | 17,041 | +911 |
| [jundot/omlx](https://github.com/jundot/omlx) | Apple Silicon model server | 23,886 | +456 |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | Intel inference toolkit | 13,180 | +442 |
| [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | Chat with docs and agents | 68,740 | +158 |
| [ollama/ollama](https://github.com/ollama/ollama) | Run open models locally | 188,662 | +64 |
| [exo-explore/exo](https://github.com/exo-explore/exo) | Cluster devices for big models | 48,647 | +62 |
| [mostlygeek/llama-swap](https://github.com/mostlygeek/llama-swap) | On-demand model swapping | 6,331 | +58 |
| [lyogavin/airllm](https://github.com/lyogavin/airllm) | Big models on small GPUs | 43,894 | +46 |
| [FareedKhan-dev/kimi-k3-in-c](https://github.com/FareedKhan-dev/kimi-k3-in-c) | Kimi K3 on one CPU | 12,548 | +37 |
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | Fine-tune 100+ models | 76,319 | +25 |
| [microsoft/BitNet](https://github.com/microsoft/BitNet) | 1-bit model inference | 42,526 | 0 |
| [khoj-ai/khoj](https://github.com/khoj-ai/khoj) | Self-hosted second brain | 38,287 | 0 |
| [GeeeekExplorer/nano-vllm](https://github.com/GeeeekExplorer/nano-vllm) | Minimal vLLM rewrite | 16,593 | 0 |

## Run models

### ollama/ollama: the default way to run open models locally

**Best for:** anyone who wants to download and run open models locally, or plug them into coding agents and apps · **Language:** Go · **License:** MIT · **Latest release:** v0.40.21 (Dec 4, 2026)

Ollama downloads and runs open models such as Gemma, Qwen, DeepSeek, gpt-oss, Kimi, GLM and MiniMax with commands like `ollama run gemma4`. It serves them through a REST API on localhost:11434, with official Python and JavaScript libraries, and `ollama launch` connects local models to tools such as Claude Code, Codex, Copilot CLI and OpenClaw. It runs on macOS, Windows, Linux and Docker, with llama.cpp as its backend. It gained 3,165 stars at a 30-day pace (1.7%), the most of any tool on this page.

**Install:** `curl -fsSL https://ollama.com/install.sh | sh` on macOS or Linux, `irm https://ollama.com/install.ps1 | iex` on Windows, or the `ollama/ollama` Docker image

**Worth knowing:** Ollama also offers cloud-hosted models, so not every model you run through it is local. Hardware needs depend on the model size, and each model's weights carry their own license.

### unslothai/unsloth: a desktop app to run and train models

**Best for:** fine-tuning open models on limited VRAM, or running local models with a GUI and agent integrations · **Language:** Python · **License:** Apache-2.0 (core) and AGPL-3.0 (Studio UI) · **Latest release:** v0.1.929-beta (Dec 4, 2026)

Unsloth started as a fine-tuning library and now ships a desktop app, a web UI called Studio and a code library. It runs and trains LLMs, MLX, GGUF, diffusion, TTS and embedding models with LoRA, QLoRA, full fine-tuning, pretraining and RL methods such as GRPO and DPO, then exports to GGUF, FP8, NVFP4 and other formats. It also serves models through an OpenAI-compatible API, connects them to Claude Code and Codex with `unsloth start` on Windows, Linux, WSL and macOS. It led this group on development with about 3,600 commits per 30 days and gained 1,679 stars (2.1%), which makes it the closest thing here to an LM Studio alternative that also trains.

**Install:** `curl -fsSL https://unsloth.ai/install.sh | sh` (Windows: `irm https://unsloth.ai/install.ps1 | iex`; or `brew install --cask unsloth`; code library: `uv pip install unsloth --torch-backend=auto`)

**Worth knowing:** the Studio UI is AGPL-3.0, which matters if you modify it and offer it as a network service. The "2x faster, 70% less VRAM" claim is self-reported. Releases are still tagged beta, and the default install pipes a script to your shell.

### jundot/omlx: a menu-bar model server for Apple Silicon

**Best for:** Apple Silicon users running local models for coding agents like Claude Code, Codex or OpenCode · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.8.5 (Dec 4, 2026)

oMLX is an MLX-based inference server you manage from the macOS menu bar. It uses continuous batching and a two-tier KV cache in RAM and on SSD, so earlier context stays reusable across requests, which helps long coding-agent sessions. It serves LLMs, vision models, embeddings and rerankers through an OpenAI-compatible API on localhost:8000. Created in February 2026, it reached 23,886 stars after gaining 807 at a 30-day pace (3.5%); it's also in our [new open-source AI tools of 2026](/best/new-open-source-ai-tools/) roundup.

**Install:** download the `.dmg` from Releases, or `brew tap jundot/omlx https://github.com/jundot/omlx && brew install jundot/omlx/omlx && omlx start`

**Worth knowing:** Mac only, with macOS 15+ and an M1 to M5 chip. Without its native kernels, some models silently fall back to slow paths. It's pre-1.0, mostly a single-maintainer project, and the multi-Mac features are experimental.

### exo-explore/exo: pool several Macs into one cluster

**Best for:** Mac owners who want to pool several machines to run models too large for one device · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v1.0.71 (Apr 23, 2026)

exo links devices on the same network into one cluster and splits a model across them. Devices find each other automatically, and exo shards the model based on each device's resources and link speed, with RDMA over Thunderbolt 5 on recent macOS. Each node serves a dashboard and an API compatible with OpenAI Chat Completions, OpenAI Responses, Claude Messages and Ollama. It gained 514 stars at a 30-day pace (1.1%).

**Install:** `brew install --cask exo` on macOS, or download the `.dmg`

**Worth knowing:** on Linux exo currently runs on CPU only. The Thunderbolt setup changes macOS network settings that a Homebrew uninstall doesn't fully revert, and all devices must run the same exo version. The showcased benchmarks use four 512 GB M3 Ultra Mac Studios.

## Chat UIs and private document assistants

### open-webui/open-webui: a self-hosted ChatGPT-style interface

**Best for:** individuals and teams who want a self-hosted, ChatGPT-style web UI over Ollama or OpenAI-compatible models · **Language:** Svelte · **License:** Open WebUI License (custom; GitHub shows NOASSERTION) · **Latest release:** v0.13.5 (Nov 25, 2026)

Open WebUI is a self-hosted chat interface that can run fully offline. It talks to local models through Ollama, to local or cloud models through OpenAI-compatible APIs, and to agents through the Agent Client Protocol. It runs with pip, uv or Docker, and there's a desktop app for macOS, Windows and Linux. It recorded about 1,300 commits per 30 days, second only to Unsloth here, and gained 2,648 stars (1.7%).

**Install:** `DATA_DIR=~/.open-webui uvx --python 3.12 open-webui@latest serve`, or `pip install open-webui && open-webui serve`, or the `ghcr.io/open-webui/open-webui:main` Docker image (full `docker run` command in the README)

**Worth knowing:** the license isn't a standard open-source one. The Open WebUI License requires keeping its branding, which limits white-labeling, and GitHub labels it NOASSERTION rather than naming it. There's a paid Enterprise offering, and it's still pre-1.0 with frequent releases.

### Mintplex-Labs/anything-llm: private chat with your documents

**Best for:** individuals or teams who want a private ChatGPT-style app over their own documents, with local or cloud models · **Language:** JavaScript · **License:** MIT · **Latest release:** v1.20.0 (Nov 17, 2026)

AnythingLLM is a desktop and Docker app for chatting with documents and running agents. It ingests PDFs, TXT, DOCX and more into a vector database (LanceDB by default, others supported) and answers with source citations. It connects to dozens of providers, including Ollama, LM Studio and llama.cpp models, and also has a built-in local engine that runs on CPU, NVIDIA via CUDA, or AMD and Intel via Vulkan. It gained 1,054 stars at a 30-day pace (1.6%).

**Install:** download the desktop app for Mac, Windows or Linux from anythingllm.com, or self-host with Docker (see `docker/HOW_TO_USE_DOCKER.md` in the repo)

**Worth knowing:** anonymous telemetry is on by default; turn it off with `DISABLE_TELEMETRY=true` or in Settings > Privacy. Multi-user permissions, white-labeling and the embed widget are Docker-only, and a paid hosted instance exists.

### MODSetter/SurfSense: an offline NotebookLM alternative

**Best for:** cited research and editing over confidential documents without sending them to a cloud service · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v2.4.0 (Nov 24, 2026)

SurfSense calls itself an open-source NotebookLM alternative that runs on your computer. You drop files or folders into Sources and an agent searches, extracts from, creates and edits them, with citations in its answers. It handles PDFs with OCR, Office files, images and audio transcribed locally, and can make tracked-change edits to Word files. With about 900 commits per 30 days it was one of the busiest projects in this group, and it gained 403 stars (2.4%).

**Install:** installers for Windows, macOS (Apple Silicon) and Linux from surfsense.com, or Docker: `curl -fsSL https://raw.githubusercontent.com/MODSetter/SurfSense/main/docker/scripts/install.sh | bash`

**Worth knowing:** your documents stay local only if you choose a local model; a remote model API means data leaves your machine. The README links a pricing page, so some plans appear to be paid. OCR covers Latin, Chinese and Japanese scripts only.

### khoj-ai/khoj: a self-hosted second brain

**Best for:** a private assistant that searches and chats over your notes and the web · **Language:** Python · **License:** AGPL-3.0 · **Latest release:** 2.0.0-beta.28 (Mar 26, 2026)

Khoj answers questions from the web and your own documents, including PDF, Markdown, org-mode, Word, Notion and images, using local or online models such as Llama, Qwen, Gemma, Mistral, GPT, Claude and DeepSeek. You can reach it from a browser, Obsidian, Emacs, desktop, phone or WhatsApp. It gained 389 stars at a 30-day pace (1.0%).

**Worth knowing:** it recorded no commits in our window, the latest release is a 2.0 beta from March, and the team now promotes a new project called Pipali, so check activity before you adopt it. There's a paid cloud and Enterprise offering.

## Squeeze big models onto small hardware

### lyogavin/airllm: large models on a 4 GB GPU

**Best for:** running or fine-tuning very large open models on a single small GPU when slow generation is acceptable · **Language:** Jupyter Notebook · **License:** Apache-2.0 · **Latest release:** v4.0.1 (Nov 23, 2026)

AirLLM splits a model into its layers, saves them to disk, and loads one layer at a time onto the GPU during inference, so large models run without quantization, distillation or pruning. The README says 70B models run on 4 GB of VRAM, DeepSeek-V3 (671B) on about 12 GB and Kimi K3 on under 4 GB, with optional 4-bit and 8-bit compression to speed up loading. It gained 2,491 stars at a 30-day pace (6.2%), the fourth-largest gain on this page.

**Install:** `pip install airllm`

**Worth knowing:** generation is slow because every new token streams all layers from disk. It needs a lot of disk space (the README mentions about 360 GB for one model), and on macOS only Llama-style models are supported. The VRAM figures are the author's own measurements, and the README carries unrelated ad links.

### FareedKhan-dev/kimi-k3-in-c: a trillion-parameter model on one CPU

**Best for:** tinkerers and researchers who want to run a 2.78T-parameter model on ordinary hardware and accept very slow output · **Language:** C · **License:** Apache-2.0 · **Latest release:** v2.0.0 (Nov 15, 2026)

This is a portable C99 inference engine for Moonshot AI's Kimi K3 with no BLAS, no framework and no GPU. It keeps a dense trunk in RAM and streams 1.45 TB of 4-bit routed experts from disk on each step, so it runs in about 8 GB of RAM; more RAM only makes it faster, and the README says the output is identical at every memory size. It was the fastest-growing project on this page by percentage, from 9,076 to 12,548 stars (+2,893 at a 30-day pace, 31.9%), and it's also in our [new open-source AI tools of 2026](/best/new-open-source-ai-tools/) roundup.

**Install:** `git clone https://github.com/FareedKhan-dev/kimi-k3-in-c.git && cd kimi-k3-in-c && make -j && make test`, then `./scripts/k3-doctor.sh` and `HF_TOKEN=... ./scripts/download-model.sh ~/k3model`

**Worth knowing:** the author reports about 26.5 seconds per token with 8 GB of RAM and 5.6 seconds per token on a 124-core machine with 128 GB+, so it's a demonstration more than an assistant. You need about 1.7 TB of free disk, ideally fast NVMe, and the download takes hours. The Kimi K3 weights are under Moonshot AI's own license and aren't included.

### microsoft/BitNet: fast CPU inference for 1-bit models

**Best for:** running ternary (1.58-bit) models fast on CPUs and edge devices · **Language:** C++ · **License:** MIT

bitnet.cpp is Microsoft's inference framework for 1-bit LLMs such as BitNet b1.58, built on llama.cpp. It provides optimized CPU kernels for x86 and ARM plus a separate GPU kernel, and supports Microsoft's BitNet-b1.58-2B-4T model and some community 1.58-bit models. The README reports 1.37x to 5.07x speedups on ARM, larger gains on x86, and 55% to 82% lower energy use compared with full precision. It gained 1,006 stars at a 30-day pace (2.4%).

**Install:** `git clone --recursive https://github.com/microsoft/BitNet.git`, then follow the README's conda, model download and `setup_env.py` steps

**Worth knowing:** it only works with models trained as 1.58-bit; it doesn't shrink ordinary models, and the official models are small (2.4B at most). It has no tagged releases, recorded no commits in our window, and its speed and energy figures come from Microsoft's own papers.

## Fine-tune locally

Unsloth, covered [above](#unslothaiunsloth-a-desktop-app-to-run-and-train-models), is the most active fine-tuning project here. These two are the other options.

### MakazhanAlpamys/Soup: fine-tuning from one YAML file

**Best for:** fine-tuning or post-training open LLMs locally with a CLI instead of hand-written training scripts · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.78.1 (Nov 25, 2026)

Soup fine-tunes LLMs from a single `soup.yaml` file and handles LoRA or QLoRA, quantization, batch size and GPU detection for you. It has templates for chat, code, tool calling, reasoning and preference methods, and exports to GGUF, ONNX or TensorRT. An opt-in beta "layer streaming" mode feeds the frozen base model to the GPU one layer at a time, which the README says trained Llama-3.1-8B in about 3.3 GB on a 4 GB laptop GPU. Created in February 2026, it gained 1,145 stars at a 30-day pace (12.2%) and about 1,150 commits.

**Install:** `pipx install "soup-cli[train]"`, then `soup init --template chat` and `soup train`

**Worth knowing:** it's pre-1.0 and moving fast, with breaking config changes between releases. Layer streaming is beta and its benchmark numbers are self-reported. An NVIDIA GPU is recommended; Apple Silicon works and CPU is experimental and very slow. Telemetry is opt-in and off by default.

### hiyouga/LlamaFactory: fine-tuning with a CLI or web UI

**Best for:** fine-tuning open LLMs with LoRA, QLoRA, DPO or full tuning through a CLI or web UI · **Language:** Python · **License:** Apache-2.0 · **Latest release:** v0.9.5 (May 30, 2026)

LlamaFactory fine-tunes and serves open models such as Llama, Qwen3, DeepSeek, Gemma, GLM, Mistral and Phi, including vision and audio models. It supports supervised fine-tuning, PPO, DPO, KTO and ORPO with full, LoRA or 2-to-8-bit QLoRA tuning, driven by YAML configs through `llamafactory-cli` or a Gradio web UI. Its README estimates about 6 GB of VRAM to tune a 7B model with 4-bit QLoRA and about 16 GB with LoRA. It gained 548 stars at a 30-day pace (0.7%).

**Install:** `git clone --depth 1 https://github.com/hiyouga/LlamaFactory.git && cd LlamaFactory && pip install -e . && pip install -r requirements/metrics.txt`, or `docker run -it --rm --gpus=all --ipc=host hiyouga/llamafactory:latest`, then `llamafactory-cli webui`

**Worth knowing:** the last release was in May despite ongoing commits. The README warns that third-party sites impersonate the project. Base model weights carry their own licenses.

## Serve and optimize

### mostlygeek/llama-swap: load models on demand behind one endpoint

**Best for:** home-lab and local AI users who run several models and want one OpenAI- or Anthropic-compatible endpoint that loads them on demand · **Language:** Go · **License:** MIT · **Latest release:** v279 (Dec 4, 2026)

llama-swap is a single Go binary that sits in front of local inference servers such as llama.cpp, vLLM or stable-diffusion.cpp and starts or stops them based on the model named in each request. It exposes OpenAI-compatible endpoints and the Anthropic messages API. It can auto-unload idle models, run several at once, and show requests and logs in a web UI. It gained 248 stars at a 30-day pace (4.1%); our [underrated open-source AI tools](/best/underrated-open-source-ai-tools/) page covers it too.

**Install:** `brew tap mostlygeek/llama-swap && brew install llama-swap && llama-swap --config path/to/config.yaml --listen localhost:8080` (also Docker images, WinGet, MacPorts and release binaries)

**Worth knowing:** it doesn't run models itself; you supply the backend servers and write the YAML config. The WinGet and MacPorts packages are community-maintained.

### openvinotoolkit/openvino: optimized inference on Intel hardware

**Best for:** deploying vision, speech and LLM models on Intel CPUs, GPUs and NPUs · **Language:** C++ · **License:** Apache-2.0 · **Latest release:** 2026.5.0 (Nov 30, 2026)

OpenVINO converts and optimizes models from PyTorch, TensorFlow, ONNX, PaddlePaddle, Keras and JAX, then runs them on x86 and ARM CPUs, Intel integrated and discrete GPUs, and Intel NPUs. It has Python, C++ and Node.js APIs and integrations with Hugging Face Optimum Intel, vLLM and ONNX Runtime. It had the second-highest percentage growth on this page, from 11,031 to 13,180 stars (+1,612 at a 30-day pace, 14.6%), and about 440 commits per 30 days.

**Install:** `pip install -U openvino`

**Worth knowing:** it collects usage telemetry, including through Google Analytics 4; opt out with `opt_in_out --opt_out`. Hardware acceleration is mostly Intel-specific, and LLM features live in the separate openvino.genai repository.

### GeeeekExplorer/nano-vllm: a minimal vLLM you can read

**Best for:** learning how an LLM inference engine works, or a small hackable offline inference engine · **Language:** Python · **License:** MIT

Nano-vLLM is a from-scratch reimplementation of the vLLM inference engine in about 1,200 lines of Python. It does offline batch inference with an API that mirrors vLLM's `LLM.generate` and `SamplingParams`,, with prefix caching, tensor parallelism and CUDA graphs. It gained 467 stars at a 30-day pace (2.9%).

**Install:** `pip install git+https://github.com/GeeeekExplorer/nano-vllm.git`

**Worth knowing:** it needs an NVIDIA GPU with CUDA. There are no releases, it recorded no commits in our window, and the last commit was in April 2026. The "slightly faster than vLLM" claim is one self-reported benchmark on a small model and a laptop GPU, and it isn't a full serving stack like vLLM's API server.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and scaled star and commit changes to a 30-day pace; windows ran between October 16 and December 5. The pool is the 582 repositories with usable November snapshots on [Awesome Opensource AI](/lists/awesome-opensource-ai/), excluding forks, archived repositories, awesome lists, and repositories already covered in our [AI agent guides](/best/open-source-ai-agents/). We left out cactus-compute/cactus because its star and commit counts jumped when another repository was merged into it mid-month.

Project details were read from each repository on December 6, 2026; benchmark and hardware claims are the projects' own. Before adopting any of these tools, run it through our [repository shortlisting checklist](/blog/how-to-shortlist-github-repositories/). We repeat this every month and update the page in place.

## More open-source AI tool guides

- [Best open-source AI tools on GitHub](/best/open-source-ai-tools/)
- [Best open-source ElevenLabs alternatives and local TTS](/best/open-source-elevenlabs-alternatives/)
- [Underrated open-source AI tools under 10,000 stars](/best/underrated-open-source-ai-tools/)
- [New open-source AI tools of 2026](/best/new-open-source-ai-tools/)
