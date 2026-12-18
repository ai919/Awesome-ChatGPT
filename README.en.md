<div align="center">

# 🤖 Awesome ChatGPT & OpenAI Guide

**Bookmark this one and you're set: get started fast, stay current, ship with code**

A curated, continuously maintained guide to the ChatGPT / OpenAI ecosystem — Agents, MCP, coding agents, image & video, and a daily radar. Every entry carries a verification date; hands-on tested vs. untested is always labeled. No link dumping.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/github/stars/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)

[🇨🇳 中文版](README.md) · [🔥 Daily Radar](docs/radar.md) · [🚀 Getting Started (zh)](docs/getting-started.md) · [📖 Prompt Library (zh)](docs/prompts.md)

</div>

> ℹ️ The full guide is maintained in Chinese; this page is the English overview with the same curated picks. Section docs are in Chinese — machine translation works well on them, and issues/PRs in English are welcome.

---

## 🔥 This Week's Picks (2026-12-18)

Theme: a new OpenAI flagship plus the agent-fleet wave (star counts verified 2026-12-18, not hands-on tested):

- ⭐️⭐️⭐️ **[GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)** `☁️ Official` — Released 2026-12-11: native audio/video understanding, persistent long-running reasoning, 3x usage vs. GPT-6.2 Astra on Plus/Pro/Business, API pricing unchanged ($8/$40 per 1M tokens, see official page)
- ⭐️⭐️⭐️ **Skydive (ChatGPT for Mac)** `☁️ Official` — Released 2026-12-14: real-time screen view + voice control of your Mac, rolling out to Pro (outside EEA/UK/Switzerland) and Business Premium, shares your ChatGPT/Codex allowance — see [OpenAI product updates](https://openai.com/news/product-releases/)
- ⭐️⭐️⭐️ **[stablyai/orca](https://github.com/stablyai/orca)** (192,186 stars, MIT) — Run a fleet of coding agents on your own Codex / Claude Code subscriptions: parallel worktrees, mobile remote, Slack dispatch
- ⭐️⭐️ **[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)** (109,675 stars, Apache-2.0) — HeyGen's open-source AI video editor: write HTML, render MP4, drive it from Codex / Claude Code
- ⭐️⭐️ **[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)** (26,355 stars, MIT) — Open-source Skydive alternative: voice + screen agent for macOS, works with any model; brand new and untested — read its safety notes before granting screen/accessibility permissions

## 🧭 Start Here, by Audience

| You are | Start with |
| :--- | :--- |
| 🌱 New to ChatGPT | [Getting started (zh)](docs/getting-started.md): plan tiers, model choice, avoiding fake sites |
| 💼 Office / writing | [Scenario decision tables (zh)](docs/scenarios.md) + [Prompt library (zh)](docs/prompts.md) |
| 💻 Developer | [OpenAI dev & deploy guide (zh)](docs/openai-dev-and-deploy.md) + official open source below |
| 🎨 Creator / image & video | [AI image & video picks (zh)](docs/image-video.md) — note: **Sora was discontinued** (web/app 2026-04-26, API 2026-09-24); any "free Sora" site is not official |
| 🔭 Trend watcher | [Daily radar / weekly picks (zh)](docs/radar.md): GitHub hot projects + official updates, auto-refreshed daily by GitHub Actions |

## ⭐ Highlights by Section

### 💻 Developers
- **[openai/codex](https://github.com/openai/codex)** — OpenAI's official terminal coding agent
- **[openai/openai-agents-python](https://github.com/openai/openai-agents-python)** — Multi-agent framework: handoffs, guardrails, tracing, MCP
- **[openai/openai-python](https://github.com/openai/openai-python)** — Official SDK; prefer the Responses API and structured outputs
- **[Coding agents compared (zh)](docs/coding-agents.md)** — opencode (233,372 stars) / Claude Code (159,402) / Codex (138,679) / Gemini CLI (110,012) / Cline (72,196) / OpenHands (95,625), plus the Orca orchestration layer (verified 2026-12-16 / 2026-12-18)
- **[Agents / Skills / MCP picks (zh)](docs/agents-mcp.md)** — OpenAI Agents SDK, official MCP servers, skills ecosystem (verified 2026-12-15)

### 🎨 Image & Video
- **[Image & video picks (zh)](docs/image-video.md)** — ChatGPT image generation, ComfyUI (~152k stars) / Fooocus (~54k) open-source image tools, Wan2.2 (~20k) open-source video, HyperFrames HTML-to-MP4 editing; ⚠️ Sora discontinued, see the warning in that doc (verified 2026-12-17 / 2026-12-18)
- **[f/prompts.chat](https://github.com/f/prompts.chat)** (180,014 stars) — The largest open prompt library, searchable and self-hostable

### 🔭 Worth Bookmarking Alongside
- **[EmbraceAGI/awesome-chatgpt-zh](https://github.com/EmbraceAGI/awesome-chatgpt-zh)** (11,938 stars) — Chinese ChatGPT guide benchmark with daily hot list
- **[ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts)** (9,458 stars) — Prompts/frameworks/papers for LLMs and agents
- **Official sources**: [OpenAI News](https://openai.com/news/) · [Developer docs](https://platform.openai.com/docs) · [Status](https://status.openai.com/)

## 📑 All Sections

- [🔥 Daily radar / weekly picks](docs/radar.md)
- [🚀 Getting started in 30 minutes](docs/getting-started.md)
- [🧭 Scenario decision tables](docs/scenarios.md)
- [✍🏻 Prompt & context engineering](docs/prompts.md)
- [🧩 Agents / Skills / MCP](docs/agents-mcp.md)
- [💻 Coding agents compared](docs/coding-agents.md)
- [🎨 AI image & video](docs/image-video.md)
- [🛠️ OpenAI dev & deploy guide](docs/openai-dev-and-deploy.md)

> 📌 **How this stays current**: a GitHub Actions job refreshes the radar's auto section daily; maintainers add human-verified picks, rotate the weekly highlights, and answer every issue/PR within 72 hours. Community submissions must disclose affiliation; mirror sites, shared-account pools and top-up resellers are never recommended.

## 🤝 Contributing

Issues and PRs welcome — read [CONTRIBUTING.md](CONTRIBUTING.md) first; maintainers and AI agents read [AGENTS.md](AGENTS.md).

### 📈 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=ai919/Awesome-ChatGPT&type=Date)](https://star-history.com/#ai919/Awesome-ChatGPT&Date)

---

<div align="center">
If this guide helps you, a ⭐️ Star keeps the daily updates coming!
</div>
