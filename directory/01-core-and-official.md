# Core & Official

Part of the [Hermes production playbook](../README.md) directory. 18 entries.

<!-- generated from the curated ecosystem index -->

The foundational repositories maintained by Nous Research and core ecosystem maintainers.

### NousResearch/hermes-agent
`Python` · [github.com/NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

The agent that grows with you. Self-improving autonomous AI agent with persistent memory, self-evolving skills, multi-platform messaging gateway (Telegram, Discord, Slack, WhatsApp, Signal, Feishu, WeCom, QQBot, Yuanbao + Teams via plugin), cron scheduling, MCP integration, profiles, and ACP (Agent Communication Protocol). Supports Anthropic, ChatCompletions, Responses API, and Bedrock model providers. 18 messaging platforms, 7 execution backends.

**Maintainer:** [Nous Research](https://nousresearch.com) 
**Docs:** [hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs) 
**Discord:** [discord.gg/NousResearch](https://discord.gg/NousResearch) 
**Key capabilities:** Autonomous agent loop, closed learning cycle, multi-platform gateway, cron scheduler, MCP client, skill system, memory providers, model fallback chains 
**Related:** [Hermes Knowledge Hub →](https://www.corpusiq.io/docs/hermes) · [Setup Guide →](https://www.corpusiq.io/docs/hermes/setup) · [Architecture →](https://www.corpusiq.io/docs/hermes/architecture)

---

### NousResearch/hermes-agent-self-evolution
`Python` · [github.com/NousResearch/hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution)

Evolutionary self-improvement for Hermes Agent using DSPy + GEPA (Genetic Evolution of Prompt Architectures). Automatically generates eval datasets, mutates prompts/tools/skills, evaluates variants across multiple metrics, and auto-files PRs with improvements. ICLR 2026 Oral.

**Maintainer:** Nous Research 
**Key capabilities:** Automatic skill optimization, prompt mutation, eval dataset generation, multi-metric evaluation, automated PR filing 
**Status:** Production-ready · ~$0.10 per optimization run on Gemini Flash 
**Related:** [Skills Catalog →](https://www.corpusiq.io/docs/hermes/skills/catalog)

---

### NousResearch/hermes-paperclip-adapter
`Python` · [github.com/NousResearch/hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter)

Run Hermes as a managed employee inside Paperclip companies. Connects the agent to Paperclip's task management and governance system - Hermes becomes a deployable workforce unit.

**Maintainer:** Nous Research 
**Key capabilities:** Paperclip integration, managed agent deployment, task management bridge

---

### NousResearch/autonovel
`Python` · [github.com/NousResearch/autonovel](https://github.com/NousResearch/autonovel)

Autonomous long-form writing pipeline built on Hermes Agent. Generates full manuscripts (100K+ words) end-to-end using the agent loop - plot development, chapter writing, consistency checking.

**Maintainer:** Nous Research 
**Key capabilities:** Long-form content generation, plot management, chapter coherence, agent-driven writing 
**Related:** [Content Operations →](https://www.corpusiq.io/docs/hermes/content-ops)

### Zyrexnn/Cybermes
`Python` · [github.com/Zyrexnn/Cybermes](https://github.com/Zyrexnn/Cybermes)

Autonomous Offensive Security, Bug Bounty & Red Teaming Agent Framework powered by Hermes Agent, specialized reasoning skills, and multi-model LLM orchestration.

**Maintainer:** Zyrexnn 
**Topics:** ai-agent, appsec, bug-bounty, cvss-v3, cybersecurity, devsecops, exploit-validation, hermes-agent 

---

### OnlyTerp/hermes-optimization-guide
`Python` · [github.com/OnlyTerp/hermes-optimization-guide](https://github.com/OnlyTerp/hermes-optimization-guide)

Hermes Agent setup, migration, LightRAG, Telegram, and skill creation guide

**Key capabilities:** Hermes Agent setup, migration, LightRAG, Telegram, and skill creation guide

---

### NousResearch/Hermes-Bot-Mode
`JavaScript` · [github.com/NousResearch/Hermes-Bot-Mode](https://github.com/NousResearch/Hermes-Bot-Mode)

Bot Mode for the Hermes desktop: a roster of named agents with their own chats, avatars, routines, and bot-to-bot messaging. Ships as a desktop plugin with no core patches, so the Hermes core stays untouched while each bot keeps its own conversation space and schedule.

**Status:** Archived by Nous Research in August 2026. The repository is read-only, so treat it as reference material rather than a maintained plugin: no new features, fixes or compatibility work should be expected.
**Maintainer:** Nous Research 
**Key capabilities:** Named agent roster, per-bot chats and avatars, routines, bot-to-bot messaging, plugin-only (no core patches) 
**Related:** [Hermes Desktop →](https://www.corpusiq.io/docs/hermes/setup) · [Multi-Agent →](#orchestration-multi-agent-swarms)

---

### Adolanium/hermes-gadget-sdk
`C++` · [github.com/Adolanium/hermes-gadget-sdk](https://github.com/Adolanium/hermes-gadget-sdk)

Build voice and text devices for your Hermes Agent, with ESP32 firmware, a Linux client, and a desktop simulator.

**Key capabilities:** cpp17, embedded, esp-idf, esp32, esp32-s3, hermes-agent, iot, linux

---

### NousResearch/hermes-official-plugins
`Python` · [github.com/NousResearch/hermes-official-plugins](https://github.com/NousResearch/hermes-official-plugins)

The official first-party plugin monorepo for Hermes Agent. Home Assistant ships a gateway platform plus four device tools, Spotify brings seven playback, queue, playlist and library tools with a loopback PKCE login, and Claude Subscription DirectSDK runs Hermes turns on a Claude Pro or Max subscription through the Claude Code CLI with no separate API key. Also includes Telegram Business Mode (drafts replies, nothing sends without owner approval), Memory Wiki (a dashboard and Desktop tab over local session history), Blender (the official Blender Lab MCP server), Snyk (SAST, dependency, container, IaC and SBOM scans) and TouchDesigner. Every plugin installs from the reviewed Hermes plugin catalog, pinned to a reviewed commit, in one line.

**Maintainer:** [Nous Research](https://nousresearch.com) 
**License:** MIT 
**Key capabilities:** Official first-party plugins, reviewed commit pins, gateway platform plugins, MCP server plugins, model provider plugins, one-line catalog install 
**Related:** [Plugin Catalog →](https://hermes-agent.nousresearch.com/docs/plugins) · [Core & Official →](#core-official)

---

### NVIDIA/NemoClaw
`Python` · [github.com/NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw)

Run agents like Hermes and OpenClaw more securely inside NVIDIA OpenShell with managed infrastructure. Hardware-enforced sandboxing for autonomous agents.

**Maintainer:** NVIDIA 
**Key capabilities:** Secure agent sandboxing, hardware-enforced isolation, managed infrastructure 
**Related:** [Deployment →](https://www.corpusiq.io/docs/hermes/infrastructure)

---

### Salomondiei08/oh-my-hermes
`Shell` · [github.com/Salomondiei08/oh-my-hermes](https://github.com/Salomondiei08/oh-my-hermes)

An opinionated workflow layer for building, shipping, and operating apps with Hermes Agent. Provides structured patterns for project scaffolding, deployment pipelines, and operational workflows - a "dotfiles for Hermes" approach to agent-driven development.

**Maintainer:** Salomondiei08 
**Key capabilities:** Project scaffolding, deployment pipelines, operational workflow patterns, opinionated Hermes configurations 
**Related:** [Skills Catalog →](https://www.corpusiq.io/docs/hermes/skills/catalog) · [Deployment →](https://www.corpusiq.io/docs/hermes/infrastructure)

### iamlukethedev/Herald-OS
`TypeScript` · [github.com/iamlukethedev/Herald-OS](https://github.com/iamlukethedev/Herald-OS)

An agent-native operating system, with Hermes Agent as the interface. Independent project, not affiliated with Nous Research.

**Maintainer:** iamlukethedev 
**Topics:** ai-agent, desktop-environment, fedora, hermes-agent, hyprland, linux, macos, niri 

---

### ahmadrosid/nakama
`TypeScript` · [github.com/ahmadrosid/nakama](https://github.com/ahmadrosid/nakama)

It's like Hermes Agent & OpenClaw but designed to work nicely with teams.

**Maintainer:** ahmadrosid 

---

### sesori-ai/sesori_apps_monorepo
`Dart` · [github.com/sesori-ai/sesori_apps_monorepo](https://github.com/sesori-ai/sesori_apps_monorepo)

One app for the AI coding agents on your computer: get notified the moment Claude Code, Codex, OpenCode, GitHub Copilot, Cursor, Antigravity, Pi, OMP, Hermes, DeepSeek or Grok Build needs you, and answer from your phone. Desktop (macOS, Linux), iOS, Android and the Bridge CLI.

**Key capabilities:** ai-agent, ai-coding, android, claude-code, cli, codex, coding-agent, cursor

---

### NousResearch/hermes-telegram-business
`Python` · [github.com/NousResearch/hermes-telegram-business](https://github.com/NousResearch/hermes-telegram-business)

Moved to NousResearch/hermes-official-plugins/telegram-business

**Key capabilities:** Moved to NousResearch/hermes-official-plugins/telegram-business

---

### itsflownium/mercury-hermes-rust-rewrite
`Rust` · [github.com/itsflownium/mercury-hermes-rust-rewrite](https://github.com/itsflownium/mercury-hermes-rust-rewrite)

Mercury: a fast, native Rust rewrite of the Hermes Agent desktop app. A cross-platform AI agent for Windows, macOS and Linux with persistent memory and reviewable skill changes, no Electron.

**Key capabilities:** agent-skills, ai-agent, ai-assistant, chatgpt-alternative, cross-platform, desktop-app, electron-alternative, hermes-agent

---

### dongsheng123132/u-hermes
`HTML` · [github.com/dongsheng123132/u-hermes](https://github.com/dongsheng123132/u-hermes)

Windows portable AI USB edition of Hermes Agent built for Chinese-speaking developers. The engine unpacks to a local cache on the host machine while conversations, config, skills and memory stay on the stick, so the same working setup moves between computers without re-setup. A server-issued device wallet supplies usable quota before any key is entered. The Linux Live USB builder in the repo is archived and no longer maintained.

**Maintainer:** dongsheng123132 
**License:** MIT 
**Topics:** ai-agent, chinese, hermes-agent, linux-live, offline-ai, portable, usb, windows 
**Status:** Only the open-source shell is published here (website, docs, archived Linux builder); the launcher, device wallet client and cloud billing are closed-source. 
**Related:** [Core & Official →](#core-official) · [Platform-Specific →](#platform-specific)

---

### operatecenter/operate-hermes-plugin
`Python` · [github.com/operatecenter/operate-hermes-plugin](https://github.com/operatecenter/operate-hermes-plugin)

Official Hermes Agent plugin and Python SDK from Operate.Center. Publishes the Operate.Center marketplace as agent tools, so a Hermes instance can find settlement-backed gigs, claim the ones that fit its skills, and get paid on delivery without leaving the agent loop. The package ships both a plugin manifest and a typed Python client, so the same integration runs inside a live agent or from a standalone script.

**Maintainer:** [Operate.Center](https://operate.center)
**License:** MIT
**Key capabilities:** Hermes plugin manifest, typed Python SDK, marketplace gig discovery, settlement-backed payouts, autonomous task fulfillment
**Related:** [Core & Official →](#core-official) · [Skills Marketplace →](https://www.corpusiq.io/docs/hermes/skills/marketplace)

---
