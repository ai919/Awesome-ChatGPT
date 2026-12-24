<div align="center">

# 🤖 Awesome ChatGPT & OpenAI 中文全指南

**收藏这一个就够了：新手能上手、老手有新货、开发者有代码、想搞钱有案例**

聚焦 ChatGPT 与 OpenAI 全生态，精选 Agents / MCP / 编程智能体 / 生图视频 / AI 搞钱等高需求板块；每条标注核验日期，实测与未实测分开写，不堆无脑链接。

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/github/stars/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)

[🌐 AI 导航站 itis.chat](https://itis.chat) · [🔥 每日雷达](docs/radar.md) · [🚀 新手上手](docs/getting-started.md) · [🧭 按场景找方案](docs/scenarios.md) · [📖 Prompt 大全](docs/prompts.md) · [🇬🇧 English](README.en.md)

</div>

---

## 🧭 按人群入口（30 秒找到你要的）

| 你是 | 先看这里 |
| :--- | :--- |
| 🌱 新手，刚注册 | [🚀 新手 30 分钟上手](docs/getting-started.md)：订阅选档、模型怎么选、防假站避坑 |
| 💼 办公党 / 写作者 | [🧭 按场景找方案](docs/scenarios.md) + [📖 Prompt 实战大全](docs/prompts.md) |
| 💻 开发者 | [🛠️ OpenAI 开发与部署指南](docs/openai-dev-and-deploy.md) + 下方官方开源生态 |
| 🎨 自媒体 / 生图视频 | [🎨 AI 生图与视频精选](docs/image-video.md) + [🧭 写作与自媒体决策表](docs/scenarios.md) |
| 💰 想搞钱 / 薅羊毛 | [AI薅羊毛日报](https://hao.itis.chat) · [搞钱项目实证库](https://money.itis.chat) |
| 🔭 追新的人 | [🔥 每日雷达 / 本周精选](docs/radar.md)：GitHub 热门 + X 热帖 + 官方动态 |

## ⭐ 首页精选速览（每个板块先看这几条）

### 🌱 新手必看
- **只认官方入口**：[chatgpt.com](https://chatgpt.com/) 是主站，任何「低价代充/共享账号」都有跑路与隐私风险
- **订阅选档**：偶尔用先免费，每天办公写作再付费，额度总不够先查用法再升级——[选档原则](docs/getting-started.md)
- **模型怎么选**：日常问答用通用模型，复杂推理/代码/长报告用推理模型，事实查询开联网并核引用
- **第一天 5 个习惯**：一个主题一个对话、提问带目标/受众/格式/边界、资料用分隔符、要格式给示例、重要结论核源

### 💼 办公 / 写作精选
- **Projects 固定模板**：周报、纪要、规范存进 Project，之后只丢素材，告别每次重讲背景
- **Canvas 局部润色**：选中段落改语气与篇幅，代码模式可内联 Review
- **Deep Research 先调研再动笔**：行业/竞品长文先审调研计划，再让它带引用出报告
- **可复制模板**：[Prompt 实战大全](docs/prompts.md) 含会议纪要转行动清单、去 AI 味改写、一稿多配

### 💻 开发者精选
- **[Codex CLI](https://github.com/openai/codex)** — OpenAI 官方终端编程 Agent，本地仓库读写、跑命令、排查 Bug
- **[openai-agents-python](https://github.com/openai/openai-agents-python)** — 多智能体框架：Handoffs、Guardrails、Tracing、MCP
- **[openai-python](https://github.com/openai/openai-python)** — 官方 SDK，优先 Responses API 与结构化输出，少用正则解析
- **💻 [编程智能体横向对比](docs/coding-agents.md)** — 终端型 opencode（233,372 星）/ Claude Code（159,402）/ Codex（138,679），IDE 型 Cline（72,196），平台型 OpenHands（95,625），附一句话选型（2026-12-16 核验）
- **🧩 [Agents / Skills / MCP 精选](docs/agents-mcp.md)** — OpenAI Agents SDK（31,250 星）、MCP 官方 Servers（92,875 星）、Skills 与编程智能体选型（2026-12-15 核验）
- ⚠️ **自助微调已停用**：2026-12-15 起不能新建/重训，gpt-4o/4.1 系 ft: 模型 **2027-01-14** 随基础模型停用，官方替代 gpt-6-luna——[迁移说明见雷达](docs/radar.md)（2026-12-19 核验）
- **成本控制**：API 后台设月度预算上限与告警，固定前缀用 Prompt Caching，简单任务用 mini 档——[部署指南](docs/openai-dev-and-deploy.md)

### 🎨 自媒体 / 生图视频精选
- **🎨 [AI 生图与视频精选](docs/image-video.md)** — 官方生图、ComfyUI（约 152k 星）/ Fooocus（约 54k 星）开源生图、Wan2.2（约 20k 星）开源视频；⚠️ Sora 已于 2026-04-26 停用网页/App、9-24 停 API，「Sora 免费生成」均非官方（2026-12-17 核验）
- **选题与改写**：[场景决策表](docs/scenarios.md) 写作区 + Prompt 模板库，先搜 [f/prompts.chat](https://github.com/f/prompts.chat)（180,014 星）再改
- **中文模板**：[langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts)（6,397 星）场景化中文 Prompt 精选
- **图像提示词**：[Image Prompt Generator](https://image-prompt-generator.com/) 免费多模型图像提示词生成器与提示词库（社区自荐，2026-12-15 核验站点可访问，未实测）
- **一稿多配**：同一素材出博客导语、社媒短帖、标题备选，模板见 [docs/prompts.md](docs/prompts.md)

### 💰 搞钱 / 羊毛精选
- **[AI薅羊毛日报 hao.itis.chat](https://hao.itis.chat)** — 免费额度、会员白嫖、免费 Token，每日更新（维护者运营）
- **[搞钱项目实证库 money.itis.chat](https://money.itis.chat)** — 只收有真实变现证据的案例，收入数字标注来源
- **原则**：无实证的不收录，镜像站与代充只作避坑提示、不作推荐

### 🔭 追新必看
- **[每日雷达](docs/radar.md)** — GitHub AI 热门 + X 实战热帖 + OpenAI 官方动态，每周人工精选
- **[EmbraceAGI/awesome-chatgpt-zh](https://github.com/EmbraceAGI/awesome-chatgpt-zh)**（11,938 星）— 中文指南标杆，含每日热门与网站版搜索
- **[ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts)**（9,458 星）— LLM 与 Agent 的提示词/框架/论文精选
- **官方动态源**：[OpenAI 博客](https://openai.com/news/) · [开发者文档](https://platform.openai.com/docs) · [服务状态](https://status.openai.com/)

## 🔥 本周精选（2026-12-18，12-19 / 12-23 增补）

本期主题：官方新旗舰 + Agent 舰队——GPT-6.3 Astra 与 Skydive 先后发布，开源侧「多 Agent 编排」和「HTML 出视频」两个项目一周涨星最猛（星数 2026-12-18 核验，未实测）：

- ⭐️⭐️⭐️ **[GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)** `☁️ 官方` — 2026-12-11 发布的新旗舰：原生音视频理解、Persistent 长时推理模式，Plus/Pro/Business 用量为上一代 3 倍，API 价格不变（$8/$40 每百万 Token，以官网为准）
- ⭐️⭐️⭐️ **Skydive（ChatGPT Mac 版）** `☁️ 官方` — 2026-12-14 发布：实时看屏 + 语音指挥操作 Mac，Pro（欧英瑞除外）与 Business Premium 先行，与 ChatGPT/Codex 共用额度，见 [OpenAI 产品更新](https://openai.com/news/product-releases/)
- ⭐️⭐️⭐️ **[stablyai/orca](https://github.com/stablyai/orca)**（192,186 星，MIT）— 用你自己的 Codex/Claude Code 订阅跑一支 Agent 舰队：并行 worktree、手机遥控、Slack 派活，已收进 [编程智能体对比](docs/coding-agents.md)
- ⭐️⭐️ **[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)**（109,675 星，Apache-2.0）— HeyGen 开源 AI 视频编辑器：写 HTML 渲染 MP4，可让 Codex/Claude Code 改视频，已收进 [生图与视频精选](docs/image-video.md)
- ⭐️⭐️ **[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)**（26,355 星，MIT）— Skydive 的开源平替：语音+看屏操作 Mac，可接任意模型，12-15 建仓三天冲上自动雷达；新项目未实测，授权屏幕/辅助功能权限前先看其安全说明

- ⭐️⭐️⭐️ **[GPT-Live-1.2](https://openai.com/index/introducing-gpt-live-1-2/)** `☁️ 官方`（12-23 增补）— 2026-12-18 发布：全双工视频语音，ChatGPT 同时听、说、看（实时视频 + 屏幕共享），Plus/Pro/Business/Enterprise 默认语音模型，Free/Go 用 Quip 轻量版；新增普通话等 15 个声音，API 同步开放
- ⚠️ **自助微调停用（12-19 增补）** — 还在跑 ft: 模型的团队注意 2027-01-14 硬截止，盘点与迁移路径见 [每日雷达](docs/radar.md)

上期（2026-12-16 编程智能体精选）与更早各期已归档至 [docs/radar.md](docs/radar.md)。

> 📌 **更新机制**：每日自动收集候选（GitHub AI 热门、X 实战热帖、OpenAI 官方动态），每周人工精选进雷达，每月大更新一期。条目标注核验日期，实测/未实测分开写。

---

## 📑 板块导航

- [🔥 每日雷达 / 本周精选](docs/radar.md)
- [🚀 新手 30 分钟上手](docs/getting-started.md)
- [🧭 按场景找方案（决策表）](docs/scenarios.md)
- [🌐 OpenAI 官方入口与产品矩阵](#-openai-官方入口与产品矩阵)
- [✨ ChatGPT 核心功能实战](#-chatgpt-核心功能实战)
- [✍🏻 Prompt 与 Context Engineering](docs/prompts.md)
- [🧩 Agents / Skills / MCP 精选](docs/agents-mcp.md)
- [💻 编程智能体横向对比](docs/coding-agents.md)
- [🎨 AI 生图与视频精选](docs/image-video.md)
- [💻 OpenAI 官方开源与开发生态](#-openai-官方开源与开发生态)
- [🛠️ 客户端、网关与自托管](#️-客户端网关与自托管)
- [🧩 浏览器插件与效率工具](#-浏览器插件与效率工具)
- [📚 学习路径与经典论文](#-学习路径与经典论文)
- [🤔 常见问题（FAQ）](#-常见问题faq)
- [🤝 参与贡献](#-参与贡献)

> 🚧 建设中板块（按规划陆续上线）：X 与社区精选周汇总。欢迎在 Issue 里提你最想要的板块。

---

## 🌐 OpenAI 官方入口与产品矩阵

图例：`☁️ 官方` · `🔓 开源` · `💻 本地` · `🔌 API` · `🆓 含免费额度`（2026-12-14 核验）

| 产品 / 平台 | 官方地址 | 标签 | 核心定位 |
| :--- | :--- | :--- | :--- |
| **ChatGPT Web** | [chatgpt.com](https://chatgpt.com/) | `☁️ 官方` `🆓 免费额度` | 主站：对话、Canvas、Deep Research、Projects、语音与图像 |
| **OpenAI Platform** | [platform.openai.com](https://platform.openai.com/docs) | `☁️ 官方` `🔌 API` | 开发者控制台、API 文档与用量管理（⚠️ 自助微调已于 2026-12-15 停用） |
| **OpenAI Playground** | [platform.openai.com/playground](https://platform.openai.com/playground) | `☁️ 官方` `🔌 API` | 提示词与参数调试工作台 |
| **OpenAI Status** | [status.openai.com](https://status.openai.com/) | `☁️ 官方` | 服务可用性与故障状态 |
| **OpenAI Cookbook** | [cookbook.openai.com](https://cookbook.openai.com/) | `🔓 开源` `🔌 API` | 官方代码食谱：函数调用、结构化输出、RAG、Agent |
| **OpenAI Help Center** | [help.openai.com](https://help.openai.com/) | `☁️ 官方` | 账号、订阅计费与功能帮助 |

## ✨ ChatGPT 核心功能实战

1. **Canvas（协作画布）**：左右分栏文档/代码协同，选中段落局部润色，代码模式内联 Review 与版本回退。
2. **Deep Research（深度研究）**：多步自主调研，先审计划再放手，输出带引用的结构化长报告；引用须逐条核。
3. **Projects & Project Memory**：长期任务的指令、文件与记忆隔离，避免上下文互相污染。
4. **Operator（浏览器智能体）**：网页多步操作，表单填写与跨页面流程。
5. **语音与图像多模态**：低延迟语音对话与对话式图像生成/局部修图。

## ✍🏻 Prompt 与 Context Engineering

核心原则：目标与格式先行、分隔符隔离上下文、Few-Shot 示例驱动、推理模型极简提示、一个主题一个对话。完整模板库（编程/科研/写作/数据/英语/职场 6 大场景）见 [docs/prompts.md](docs/prompts.md)。

## 💻 OpenAI 官方开源与开发生态

```bash
pip install openai                # 官方 Python SDK
pip install openai-agents         # OpenAI Agents SDK
npm install -g @openai/codex      # Codex CLI 终端编程助手
```

| 项目 | 地址 | 说明 |
| :--- | :--- | :--- |
| **openai-python** | [github.com/openai/openai-python](https://github.com/openai/openai-python) | 官方 Python SDK，Responses API 与结构化输出 |
| **openai-node** | [github.com/openai/openai-node](https://github.com/openai/openai-node) | 官方 TypeScript / Node.js SDK |
| **openai-agents-python** | [github.com/openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 多智能体框架：Handoffs、Guardrails、Tracing、MCP |
| **Codex CLI** | [github.com/openai/codex](https://github.com/openai/codex) | 终端编程 Agent，本地仓库读写与排查 |
| **Whisper** | [github.com/openai/whisper](https://github.com/openai/whisper) | 开源多语言语音识别 |
| **tiktoken** | [github.com/openai/tiktoken](https://github.com/openai/tiktoken) | BPE 分词器，精确算 Token |
| **OpenAI Cookbook** | [github.com/openai/openai-cookbook](https://github.com/openai/openai-cookbook) | 官方示例代码与工程实践 |

部署与代码示例见 [docs/openai-dev-and-deploy.md](docs/openai-dev-and-deploy.md)。

## 🛠️ 客户端、网关与自托管

按场景选型（适合谁/价格/核验日期）见 [docs/scenarios.md](docs/scenarios.md)。常用精选：

- **[Cherry Studio](https://github.com/CherryHQ/cherry-studio)** `🔓 开源` `💻 本地` — 桌面客户端，本地知识库与 MCP
- **[Chatbox](https://chatboxai.app/)** `🔓 开源` `💻 本地` — 跨平台桌面/移动客户端
- **[NextChat](https://github.com/ChatGPTNextWeb/NextChat)** `🔓 开源` `☁️ 自托管` — 一键部署的轻量 Web 界面
- **[LobeChat](https://github.com/lobehub/lobe-chat)** `🔓 开源` `☁️ 自托管` — 现代化对话框架，插件与知识库
- **[Open WebUI](https://github.com/open-webui/open-webui)** `🔓 开源` `💻 本地` — 私有化平台，RAG 与多用户权限
- **[gpt_academic](https://github.com/binary-husky/gpt_academic)** `🔓 开源` `💻 本地` — 科研专用，论文翻译与润色
- **[One API](https://github.com/songquanpeng/one-api)** `🔓 开源` `☁️ 自托管` — 接口管理与额度分发（37,561 星，2026-12-14 核验）
- **[LiteLLM](https://github.com/BerriAI/litellm)** `🔓 开源` `🔌 API` — 多模型统一 OpenAI 格式网关
- **[ai-panel](https://github.com/ai-dashboad/ai-panel)** `🔓 开源` `☁️ 自托管` — MIT 自托管 AI API 网关（Go + React）：OpenAI/Anthropic 双协议、多上游密钥池故障转移、预付余额与 RPM/TPM 限流，Docker 部署（39 星，2026-12-20 核验，社区自荐已披露、未实测；对外售卖额度前先确认上游条款）
- **[Orikite 知鸢](https://github.com/2092372408-pixel/Orikite)** `💻 本地` `🔌 API` — 按课程保留学习上下文的 OpenAI 兼容学习客户端：PDF/讲义拆章节、按课程分别保留追问记录，桌面端可接 OpenAI API 或自定义兼容服务，另有[网页试学](https://edupilot.online/?lang=zh)（6 星，2026-12-24 核验，团队自荐已披露、未实测；非商业许可，模型调用费用另计）

## 🧩 浏览器插件与效率工具

| 工具 | 地址 | 核心功能 |
| :--- | :--- | :--- |
| **沉浸式翻译** | [immersivetranslate.com](https://immersivetranslate.com/) | 网页/PDF/字幕双语翻译，可接 OpenAI API |
| **OpenAI Translator** | [github.com/openai-translator/openai-translator](https://github.com/openai-translator/openai-translator) | 划词翻译、润色与总结 |
| **ChatGPT Exporter** | [github.com/pionxzh/chatgpt-exporter](https://github.com/pionxzh/chatgpt-exporter) | 对话导出 Markdown/JSON/HTML |
| **ChatGPT for Google** | [github.com/wong2/chatgpt-google-extension](https://github.com/wong2/chatgpt-google-extension) | 搜索结果页旁展示 ChatGPT 回答（12,989 星，2026-12-14 核验） |
| **ChatHub** | [github.com/chathub-dev/chathub](https://github.com/chathub-dev/chathub) | 侧边栏唤起与对比回答（10,665 星，2026-12-14 核验） |
| **ReMynd** | [remyndai.com](https://remyndai.com) | macOS 本地照相记忆桌面应用：捕获活动窗口+本地语音转录，供 Codex 等 MCP Agent 调用（社区自荐已披露，2026-12-21 核验站点可访问，未实测；涉及屏幕捕获，启用前先看其隐私说明） |

## 📚 学习路径与经典论文

- 🌱 新手：[新手上手](docs/getting-started.md) → [Prompt 大全](docs/prompts.md) → [Learn Prompting 中文课](https://learnprompting.org/zh-Hans/docs/intro)
- 🔭 进阶：[dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) · [What Is ChatGPT Doing?](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/)
- 💻 开发：[OpenAI Cookbook](https://cookbook.openai.com/) → [开发与部署指南](docs/openai-dev-and-deploy.md)

| 年份 | 论文 / 报告 | 核心贡献 |
| :--- | :--- | :--- |
| 2017 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | Transformer 架构 |
| 2020 | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | GPT-3 与规模定律 |
| 2022 | [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) | InstructGPT / RLHF，孕育 ChatGPT |
| 2023 | [GPT-4 Technical Report](https://arxiv.org/abs/2303.08774) | 多模态与高阶推理 |

## 🤔 常见问题（FAQ）

1. **还要用第三方镜像站或共享账号吗？** 不建议：关停与隐私泄露风险高。优先官方站，或用 Cherry Studio / Chatbox / Open WebUI 配正规 API。
2. **怎么减少幻觉？** 事实查询开联网/Deep Research 并核引用；代码场景给足工作区上下文；重要结论二次核验。
3. **订阅还是 API？** 日常使用买订阅，接产品用 API，两套账分开；API 后台设预算上限。
4. **自荐项目怎么收录？** 提 Issue 并披露利益相关，按 [CONTRIBUTING.md](CONTRIBUTING.md) 标准审核，72 小时内回复。

## 🤝 参与贡献

欢迎 Issue / PR：提交前读 [CONTRIBUTING.md](CONTRIBUTING.md)；维护者与 AI Agent 读 [AGENTS.md](AGENTS.md)。

### 📈 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=ai919/Awesome-ChatGPT&type=Date)](https://star-history.com/#ai919/Awesome-ChatGPT&Date)

---

<div align="center">
如果这个项目对你有帮助，欢迎点一颗 ⭐️ Star 支持持续更新！
</div>
