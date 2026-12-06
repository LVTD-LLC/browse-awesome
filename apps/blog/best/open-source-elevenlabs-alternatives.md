---
title: "Best open-source ElevenLabs alternatives (2026): local TTS and voice cloning"
seo_title: Best Open-Source ElevenLabs Alternatives (2026) — Updated Monthly
description: >-
  Open-source ElevenLabs alternatives you can run locally: voice studios,
  text-to-speech and voice-cloning models, speech-to-text, voice agents and music
  generation, with GitHub growth data and honest license and maintenance checks.
  Refreshed monthly from Browse Awesome snapshots.
meta_description: Open-source ElevenLabs alternatives for local TTS, voice cloning and speech to text, with licenses and retired projects. Refreshed monthly.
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
  - Text to speech
  - Voice cloning
  - Speech to text
  - Voice agents
keywords:
  - elevenlabs alternative
  - open source elevenlabs alternative
  - open source tts
  - local tts
  - voice cloning open source
  - open source speech to text
featured_repositories:
  - debpalash/VoiceStudio
  - jamiepine/voicebox
  - OpenBMB/VoxCPM
  - QwenLM/Qwen3-TTS
  - fishaudio/fish-speech
  - SYSTRAN/faster-whisper
  - Zackriya-Solutions/meetily
  - livekit/agents
  - Open-LLM-VTuber/Open-LLM-VTuber
  - ace-step/ACE-Step-1.5
  - resemble-ai/chatterbox
  - microsoft/VibeVoice
faq:
  - question: What is the best open-source alternative to ElevenLabs?
    answer: >-
      For a full app with voice cloning, voice design, dubbing and dictation, VoiceStudio
      (AGPL-3.0) and Voicebox (MIT source) both run on your own machine. If you want a model
      to build on, VoxCPM and Qwen3-TTS are Apache-2.0 and both do voice cloning and voice
      design from a text description. Check model weights separately: the default OmniVoice
      engine in both apps is non-commercial (CC-BY-NC).
  - question: Can I run text-to-speech locally?
    answer: >-
      Yes. VoiceStudio and Voicebox run on macOS, Windows and Linux and work on CPU, though
      more slowly than with a GPU. VoxCPM2 needs about 8 GB of VRAM, and its web demo also
      runs on CPU or Apple Silicon. Qwen3-TTS installs with pip and its examples use a CUDA GPU.
  - question: Is Chatterbox still maintained?
    answer: >-
      No. Resemble AI's README says Chatterbox has been retired research and no longer
      maintained since August 2026, even though the GitHub repository isn't marked archived.
      The models still install with pip and remain MIT-licensed, but expect no fixes.
  - question: What is the best open-source speech-to-text?
    answer: >-
      For a Python library, faster-whisper runs Whisper on CPU or NVIDIA GPU and its README
      says it's up to 4x faster than openai/whisper at the same accuracy. For long recordings
      with speaker labels, Microsoft's VibeVoice-ASR transcribes up to 60 minutes in one pass
      on an NVIDIA GPU. For a ready-made app, Meetily transcribes meetings on your device.
---

**Short answer:** the open-source ElevenLabs alternative most people are installing right now is **VoiceStudio**, a fully local voice cloning, dubbing and dictation app that gained about 24,000 GitHub stars in the latest edition (November 2026 data). **Voicebox** has a similar feature set, with MIT-licensed source (its packaged apps ship under GPL-3.0). If you want a model rather than an app, **VoxCPM** and **Qwen3-TTS** are Apache-2.0 and both clone voices. Two projects still recommended in many lists need a warning: **Chatterbox is retired**, and **Microsoft removed the VibeVoice TTS code**.

Most "ElevenLabs alternative" lists repeat the same names without checking whether the projects are still maintained or what their licenses allow. We tracked GitHub growth for every voice project on [Awesome Opensource AI](/lists/awesome-opensource-ai/) for the latest edition (November 2026 data), then read each README, license and release page on December 6. Below are 12 projects for local TTS, voice cloning, speech to text, voice agents and music, grouped by job, with the caveats you'd want before shipping anything built on them.

## What changed in this edition

- **First edition (November 2026 data).** This page replaces our monthly open-source AI tools report and is now refreshed every month at this URL. From the next update, this section lists new entries, repositories that dropped out and the biggest movers.
- **Chatterbox is retired.** Resemble AI's README says it has been no longer maintained since August 2026, though GitHub doesn't mark it archived.
- **VibeVoice's TTS code is gone.** Microsoft removed it in September 2025 after misuse; speech recognition is what remains active. ACE-Step 1.5 also moved to the ACE-Music organization.

**Quick picks by job**

- **A local, all-in-one ElevenLabs-style app:** [debpalash/VoiceStudio](#debpalashvoicestudio-a-fully-local-voice-studio) or [jamiepine/voicebox](#jamiepinevoicebox-voice-cloning-and-dictation-in-one-app)
- **A permissively licensed TTS model with voice cloning:** [OpenBMB/VoxCPM](#openbmbvoxcpm-apache-licensed-tts-with-voice-design) or [QwenLM/Qwen3-TTS](#qwenlmqwen3-tts-3-second-voice-cloning-in-10-languages)
- **Expressive multi-character dialogue:** [fishaudio/fish-speech](#fishaudiofish-speech-expressive-dialogue-under-a-custom-license) (read the license first)
- **Open-source speech to text in Python:** [SYSTRAN/faster-whisper](#systranfaster-whisper-the-local-transcription-engine)
- **Private meeting transcription:** [Zackriya-Solutions/meetily](#zackriya-solutionsmeetily-meeting-notes-without-a-bot)
- **Phone and realtime voice agents:** [livekit/agents](#livekitagents-realtime-voice-agents-you-can-self-host)
- **Local song generation:** [ace-step/ACE-Step-1.5](#ace-stepace-step-15-full-songs-on-your-own-gpu)

## Comparison table

| Repository | Type | License | Runs locally? | Stars (end) |
| --- | --- | --- | --- | --- |
| [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | Voice studio app | AGPL-3.0 (app code) | Yes, GPU optional | 120,990 |
| [jamiepine/voicebox](https://github.com/jamiepine/voicebox) | Voice studio app | MIT source, GPL-3.0 binaries | Yes, GPU optional | 61,619 |
| [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM) | TTS and voice cloning model | Apache-2.0 | Yes, about 8 GB VRAM | 43,020 |
| [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | TTS and voice cloning model | Apache-2.0 | Yes, CUDA GPU in examples | 14,665 |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | TTS and voice cloning model | Fish Audio Community License | Yes, needs a GPU | 33,885 |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Speech-to-text library | MIT | Yes, CPU or NVIDIA GPU | 27,099 |
| [Zackriya-Solutions/meetily](https://github.com/Zackriya-Solutions/meetily) | Meeting transcription app | MIT (paid PRO tier) | Yes | 33,166 |
| [livekit/agents](https://github.com/livekit/agents) | Voice agent framework | Apache-2.0 | Self-hosted LiveKit server or cloud | 15,416 |
| [Open-LLM-VTuber/Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) | Voice companion app | MIT code, Live2D models separate | Yes, GPU optional | 15,087 |
| [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5) | Music generation model | MIT | Yes, 6 GB VRAM minimum tier | 15,113 |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | TTS model (retired) | MIT | Yes, CUDA, CPU or MPS | 28,187 |
| [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) | ASR and TTS models (TTS code removed) | MIT | Yes, NVIDIA GPU (one ASR variant on CPU) | 57,574 |

Stars (end) is the count at the end of each repository's measurement window, around December 1, 2026.

## Full voice studios (ElevenLabs-style apps)

These are desktop apps that bundle several open models behind one interface, the closest thing to the ElevenLabs experience without sending audio to a cloud service.

### debpalash/VoiceStudio: a fully local voice studio

**Best for:** creators who want voice cloning, dubbing, narration and dictation on their own hardware · **Language:** Python · **License:** AGPL-3.0 · **Latest release:** v0.5.8 (Nov 12, 2026)

VoiceStudio's repo description calls it "the open-source, fully-local ElevenLabs alternative," and it grew from 96,980 to 120,990 stars in November, the biggest gain of any voice project we tracked. It clones a voice from a reference recording, designs a new voice from a text description, translates and dubs video, and handles dictation, transcription and audiobook or story narration. The default engine is k2-fsa/OmniVoice, and a Model Manager lets you download other engines only when you need them. It also exposes a local API, an MCP server, reusable recipes and watch folders, and runs on macOS (Apple Silicon), Windows, Linux, Docker, Android and iOS (preview). It also appears in our [best open-source AI tools](/best/open-source-ai-tools/) guide.

**Install:** `curl -fsSL https://voicestudio.sh/install | sh` on macOS or Linux, `irm https://voicestudio.sh/install.ps1 | iex` on Windows, or `brew tap debpalash/tap && brew install --cask debpalash/tap/voicestudio`

**Worth knowing:** the AGPL covers the app code only. The default OmniVoice weights are non-commercial (CC-BY-NC), so check each model's license before paid work. There's a closed-source paid "Pro" build and a planned paid Cloud API. Issues are kept tidy: 12 open and about 1,580 closed on December 6. The README embeds a view-tracking pixel, and contributors must sign a CLA.

### jamiepine/voicebox: voice cloning and dictation in one app

**Best for:** local TTS with voice cloning plus system-wide dictation, and giving AI agents a voice · **Language:** Python · **License:** MIT · **Latest release:** v0.7.2 (Dec 4, 2026)

Voicebox pitches itself as an open-source alternative to ElevenLabs and WisprFlow. It offers nine switchable TTS engines, including Qwen3-TTS, Chatterbox, Kokoro, LuxTTS, HumeAI TADA and OmniVoice, covering up to 23 languages, plus audio effects, a multi-track Stories editor and audiobook export. Whisper powers transcription and a global dictation hotkey, and a bundled local Qwen3 model cleans up dictated text. Developers get a REST API, an OpenAI-compatible `/v1/audio/speech` endpoint and an MCP server, so agents such as Claude Code or Cursor can speak. It added 2,458 stars at a 30-day pace, ending at 61,619.

**Install:** download the DMG (macOS), MSI (Windows) or AppImage/deb (Linux) from voicebox.sh or GitHub releases; or `docker compose up`

**Worth knowing:** the source is MIT, but the distributed binaries bundle GPL-3.0 components and ship under GPL-3.0. Model weights carry their own licenses, and OmniVoice is non-commercial. It's pre-1.0 with 500+ open issues; v0.7 changed local API security, so read the changelog if you expose it on a LAN or behind a reverse proxy. v0.7 is the last Intel Mac build.

## TTS and voice-cloning models

If you're building your own product, you'll want a model and a Python API rather than an app. All three here clone voices; their licenses are very different.

### OpenBMB/VoxCPM: Apache-licensed TTS with voice design

**Best for:** self-hosted, commercially usable TTS, voice design or voice cloning · **Language:** Python · **License:** Apache-2.0 · **Latest release:** 2.0.3 (May 11, 2026)

VoxCPM is a tokenizer-free TTS model that generates continuous speech representations instead of discrete audio tokens. VoxCPM2 is a 2B model built on MiniCPM-4, trained on over 2 million hours of speech, with 30 languages plus several Chinese dialects and 48kHz output. It can design a voice from a text description, clone one from a short clip with optional style control, or do "ultimate cloning" from reference audio plus its transcript. It ships a Python API, CLI, Gradio demo, streaming output and SFT/LoRA fine-tuning, and serves an OpenAI-compatible `/v1/audio/speech` endpoint through Nano-vLLM-VoxCPM or vLLM-Omni. It gained 2,701 stars at a 30-day pace (+6.8%), the most of any model on this page.

**Install:** `pip install voxcpm`

**Worth knowing:** it needs Python 3.10 to 3.12, PyTorch 2.5+, CUDA 12+ and about 8 GB of VRAM for VoxCPM2 (about 6 GB for VoxCPM1.5); the web demo also runs on CPU or Apple Silicon. Results from voice design and controllable cloning vary between runs, and the comparison tables against ElevenLabs and Minimax are self-reported.

### QwenLM/Qwen3-TTS: 3-second voice cloning in 10 languages

**Best for:** multilingual TTS with voice cloning, voice design from prompts, or streaming output · **Language:** Python · **License:** Apache-2.0

Qwen3-TTS is a family of 0.6B and 1.7B text-to-speech models from Alibaba's Qwen team. CustomVoice gives you nine built-in voices with instruction-based style control, VoiceDesign creates a voice from a natural-language description, and Base clones a voice from 3 seconds of reference audio. It covers Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish and Italian, plus some Chinese dialect voices. It added 620 stars at a 30-day pace, ending at 14,665.

**Install:** `pip install -U qwen-tts`, then for example `qwen-tts-demo Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice --ip 0.0.0.0 --port 8000`

**Worth knowing:** there are no tagged GitHub releases (the models were published on Hugging Face and ModelScope on January 22, 2026) and the last commit was in March 2026. vLLM support is offline-only for now. Python 3.12 and FlashAttention 2 are recommended, and quality claims come from Qwen's own paper and blog.

### fishaudio/fish-speech: expressive dialogue under a custom license

**Best for:** expressive narration, dialogue scenes or audiobooks with cloned voices · **Language:** Python · **License:** Fish Audio Community License (custom) · **Latest release:** v1.5.1 (May 31, 2025)

Fish Speech is the codebase behind Fish Audio's open-weight TTS models. The current flagship, Drama 3 (35B MoE, 3B active), handles multi-character scenes, long-form speech, word-level editing and multi-turn "director" revisions. The earlier S2-Pro (4B) supports about a hundred languages, inline emotion tags like `[whisper]` or `[excited]`, multi-speaker output and voice cloning from 10 to 30 seconds of reference audio. It has a command line, an API server and a WebUI; growth was slower than its peers at 463 stars per 30 days.

**Worth knowing:** this isn't OSI open source, and GitHub shows the license as NOASSERTION. The Fish Audio Community License allows research and non-commercial use, allows commercial use only under USD 500k annual revenue, and bars any hosted TTS or voice-cloning service without a paid deal. S2-Pro weights use a separate Fish Audio Research License. GitHub releases haven't kept up with the models, benchmarks are self-reported, and you'll need a GPU. Installation lives in the [docs](https://speech.fish.audio/install/).

## Speech to text

### SYSTRAN/faster-whisper: the local transcription engine

**Best for:** fast, low-memory local transcription in Python on CPU or NVIDIA GPU · **Language:** Python · **License:** MIT · **Latest release:** v1.2.1 (Oct 31, 2025)

faster-whisper re-implements OpenAI's Whisper on CTranslate2, a fast inference engine for Transformers. The README says it's up to 4x faster than openai/whisper at the same accuracy while using less memory, and 8-bit quantization makes it lighter still. It supports batched transcription, word-level timestamps, Silero VAD silence filtering and Distil-Whisper checkpoints, and decodes audio with PyAV so you don't need FFmpeg installed. It's the engine behind many local transcription apps, including Open-LLM-VTuber below, and added 845 stars at a 30-day pace.

**Install:** `pip install faster-whisper`

**Worth knowing:** the latest release is more than a year old. The benchmarks are the project's own and were run on v1.1.0. GPU use needs cuBLAS and cuDNN 9 for CUDA 12, and mismatched CUDA versions are a common source of trouble.

### Zackriya-Solutions/meetily: meeting notes without a bot

**Best for:** meeting transcripts and summaries without sending audio to a cloud service · **Language:** Rust · **License:** MIT · **Latest release:** v0.5.0 (Nov 14, 2026)

Meetily is a desktop app that records your microphone and system audio, transcribes meetings live on your device with Whisper or Parakeet models, and writes summaries. Summaries use Ollama locally by default, or Claude, Groq, OpenRouter, OpenAI or any OpenAI-compatible endpoint; with a cloud provider only the transcript text is sent. It can also import existing audio files. It's a Tauri app with installers for Windows, macOS (Apple Silicon) and Linux, and added 818 stars at a 30-day pace.

**Install:** download the installer from GitHub Releases on Windows or macOS; on Linux, `curl -fsSL https://raw.githubusercontent.com/Zackriya-Solutions/meetily/main/scripts/install-linux.sh | sh`

**Worth knowing:** it's open-core. Meetily PRO ($10/user/month, billed annually) adds speaker identification, custom summary templates, PDF/DOCX export and MCP, CLI and webhook integrations, even though the repo description mentions speaker diarization. Windows builds need an AVX2 CPU. Recording a meeting may require participants' consent depending on where you are.

## Voice agents and apps

### livekit/agents: realtime voice agents you can self-host

**Best for:** voice or video AI agents on servers, including phone-call agents · **Language:** Python · **License:** Apache-2.0 · **Latest release:** livekit-agents@1.9.1 (Dec 2, 2026)

LiveKit Agents is a framework for realtime voice and multimodal agents that join LiveKit WebRTC rooms as participants. You combine any speech-to-text, LLM, text-to-speech or realtime speech API through plugins (OpenAI, Deepgram, Cartesia and many others). It includes job dispatch, telephony through LiveKit SIP, semantic turn detection, multi-agent handoff, MCP tools and a built-in test framework. With 228 commits at a 30-day pace, it was the most actively developed project here after VoiceStudio.

**Install:** `pip install "livekit-agents[openai,deepgram,cartesia]"`, then `python myagent.py console`

**Worth knowing:** the README examples default to LiveKit Inference, a paid LiveKit Cloud service; to use your own provider keys or self-host, change the config. You also need a LiveKit server, self-hosted or in LiveKit Cloud.

### Open-LLM-VTuber/Open-LLM-VTuber: a talking avatar companion

**Best for:** hobbyists who want a talking, animated AI companion that can run fully offline · **Language:** Python · **License:** MIT (project code; GitHub shows NOASSERTION) · **Latest release:** v1.2.1 (Aug 26, 2025)

Open-LLM-VTuber is a hands-free voice chat companion with a Live2D avatar, available as a web app and a desktop client with a transparent "desktop pet" mode. You can interrupt it mid-sentence, and it can see your camera and screen. It plugs into many LLM backends (Ollama, LM Studio, vLLM, OpenAI-compatible APIs, Claude, Gemini, DeepSeek), speech recognition engines (sherpa-onnx, FunASR, Faster-Whisper, whisper.cpp) and TTS engines (MeloTTS, CosyVoice, GPT-SoVITS, Edge TTS). It added 586 stars at a 30-day pace.

**Worth knowing:** the team is planning a full v2.0 rewrite and asks for no new v1 feature requests; long-term memory is temporarily removed. The bundled Live2D sample models aren't MIT and may need a separate license for commercial use. Remote access needs HTTPS because browsers only allow the microphone in a secure context. Setup is in the [quick start docs](https://open-llm-vtuber.github.io/docs/quick-start), with a Windows installer on the v1.2.1 release.

## Music generation

### ace-step/ACE-Step-1.5: full songs on your own GPU

**Best for:** generating full songs with lyrics on your own GPU or Mac · **Language:** Python · **License:** MIT · **Latest release:** v0.1.8 (May 18, 2026)

The repository has moved from the ace-step organization to [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5), so use the new address. ACE-Step 1.5 pairs a language model "planner" that writes structure, lyrics and captions with a diffusion transformer that renders the audio. It makes songs from 10 seconds to 10 minutes in 50+ lyric languages, with controls for BPM, key and style, plus covers, section repainting, stem separation and LoRA training. It runs on CUDA, ROCm, Intel XPU, Apple MLX/MPS and CPU, and grew 8.2% in November (+1,121 stars at a 30-day pace), the fastest percentage growth of any model on this page.

**Install:** `git clone https://github.com/ACE-Music/ACE-Step-1.5.git && cd ACE-Step-1.5 && uv sync && uv run acestep` (portable packages for Windows and macOS also offered)

**Worth knowing:** the minimum tier needs 6 GB of VRAM, and the XL models need 20 to 24 GB without offloading. Comparisons with Suno are self-reported. The README warns about copyright risk from style similarity and doesn't discuss training data licensing.

## Retired or restricted

Both of these still show up in "best open-source TTS" lists. Read this before you build on them.

### resemble-ai/chatterbox: retired but still widely recommended

**Best for:** a small MIT-licensed TTS with zero-shot voice cloning, if you can live without maintenance · **Language:** Python · **License:** MIT · **Latest release:** v0.1.2 (Jun 13, 2025)

Chatterbox's README says the project has been **retired research and no longer maintained since August 2026**. GitHub doesn't show it as archived, and it still gained 820 stars at a 30-day pace, so many people installing it may not know. The family includes Chatterbox-Turbo (350M, English, with tags like `[laugh]`), Chatterbox-Nano (110M, runs on CPU) and Multilingual V3 (500M, 23+ languages). All models clone voices zero-shot from a reference clip.

**Install:** `pip install chatterbox-tts`

**Worth knowing:** every output carries Resemble's imperceptible Perth watermark. The README still has an outdated line pointing to a paid TTS service that it elsewhere says no longer exists. For a maintained model with a permissive license, look at VoxCPM or Qwen3-TTS above.

### microsoft/VibeVoice: speech recognition stays, TTS code is gone

**Best for:** long-form transcription with speaker labels, or research on long multi-speaker TTS · **Language:** Python · **License:** MIT

**Microsoft removed the VibeVoice-TTS code from the repository in September 2025 after misuse.** The 1.5B TTS weights are still listed, but its demo is disabled. What remains active is mostly speech recognition: VibeVoice-ASR (7B) transcribes up to 60 minutes of audio in one pass with who spoke, when and what, custom hotwords and 50+ languages, with streaming, vLLM and CPU-only BitNet variants. VibeVoice-Realtime-0.5B, a streaming TTS model with about 300 ms to first audio, is also listed. The repo gained 2,128 stars at a 30-day pace with no new commits in the window.

**Install:** `git clone https://github.com/microsoft/VibeVoice.git && cd VibeVoice && pip install -e .` (the docs recommend an NVIDIA PyTorch Docker container)

**Worth knowing:** Microsoft says the models are for research and doesn't recommend commercial or real-world use without more testing. The main models need an NVIDIA GPU with CUDA; the ASR-BitNet variant runs on CPU through VibeASR.cpp. The README flags deepfake and voice-impersonation risk explicitly.

## Using voice cloning responsibly

Only clone a voice when you have the speaker's permission, and keep a record of it; VoxCPM's README explicitly forbids impersonation, fraud and disinformation. Tell listeners when audio is synthetic, especially for anything that could pass as a real person speaking. Check each model's license separately from the app's: OmniVoice is non-commercial, Fish Speech caps commercial use, and VibeVoice is research-only. Chatterbox's built-in watermark is one way to make generated audio traceable later.

## How we measured this

Browse Awesome stores periodic snapshots of every repository it indexes. For each repository we took the snapshot closest to November 1, 2026 and the one closest to December 1, 2026, kept pairs at least 18 days apart, and scaled star and commit changes to a 30-day pace. Windows ran between October 16 and December 5, so "per 30 days" figures aren't raw monthly counts.

The pool is the 582 repositories with usable November snapshots on [Awesome Opensource AI](/lists/awesome-opensource-ai/), excluding forks, archived repositories, awesome lists, and repositories already covered in our [AI agent guides](/best/open-source-ai-agents/). We left out cactus-compute/cactus because its star and commit counts jumped when another repository was merged into it mid-month. Project details were read from each repository on December 6, 2026; benchmark and quality claims are the projects' own. Before adopting any of these, run through our [repository shortlisting checklist](/blog/how-to-shortlist-github-repositories/). We repeat this every month and update the page in place.

## More open-source AI tool guides

- [Best open-source AI tools on GitHub](/best/open-source-ai-tools/)
- [Best local LLM tools](/best/local-llm-tools/)
- [Underrated open-source AI tools under 10,000 stars](/best/underrated-open-source-ai-tools/)
- [New open-source AI tools of 2026](/best/new-open-source-ai-tools/)
