<div align="center">

# 🤖 Awesome ChatGPT & OpenAI 中文全指南

**聚焦 ChatGPT 与 OpenAI 全生态的高密度中文实战知识库：官方产品、Prompt 工程、Agents SDK、Codex CLI、开源工具链与经典论文**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/github/stars/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)

[🌐 个人 AI 导航站 itis.chat](https://itis.chat) · [📖 Prompt 实战大全](docs/prompts.md) · [🛠️ OpenAI 开发与部署指南](docs/openai-dev-and-deploy.md) · [🤖 维护指南 AGENTS.md](AGENTS.md)

</div>

---

> [!NOTE]
> **📌 仓库定位与收录原则**：本仓库**专注 ChatGPT 与 OpenAI 生态**（官方产品与 API、OpenAI 开源项目、OpenAI API 兼容客户端/网关、ChatGPT 效率插件、Prompt 与 Context Engineering 工程以及 OpenAI 学术脉络），保持垂直、纯粹、高信噪比。

### 🔥 本期重点更新（2026-12）
- ✅ **全面清理与核验**：清理 2023–2024 年全部死链、失效镜像站及过时教程（如早期的 Slack/Bard/New Bing 迁移内容），统一修正 `chatgpt.com` 与 `platform.openai.com` 官方入口。
- ✅ **补全 OpenAI 最新生态**：新增 **Canvas、Deep Research、Projects、Operator、OpenAI Agents SDK、Codex CLI** 与 **MCP 兼容实践**。
- ✅ **模块化专题沉淀**：新增 [`docs/prompts.md`](docs/prompts.md)、[`docs/openai-dev-and-deploy.md`](docs/openai-dev-and-deploy.md) 与面向人类/AI Agent 的 [`AGENTS.md`](AGENTS.md) 维护指南。

---

## 📑 目录

- [🌐 OpenAI 官方入口与产品矩阵](#-openai-官方入口与产品矩阵)
- [✨ ChatGPT 核心功能实战指南](#-chatgpt-核心功能实战指南)
- [✍🏻 Prompt 与 Context Engineering 指南](#-prompt-与-context-engineering-指南)
- [💻 OpenAI 官方开源项目与开发生态](#-openai-官方开源项目与开发生态)
- [🛠️ OpenAI API 兼容客户端、网关与自托管](#️-openai-api-兼容客户端网关与自托管)
- [🧩 ChatGPT 浏览器插件与效率工具](#-chatgpt-浏览器插件与效率工具)
- [🗃️ 精选社区知识库与学习资源](#️-精选社区知识库与学习资源)
- [📚 OpenAI 经典论文与技术演进](#-openai-经典论文与技术演进)
- [🤔 常见问题（FAQ）](#-常见问题faq)
- [🤝 参与贡献与维护](#-参与贡献与维护)

---

## 🌐 OpenAI 官方入口与产品矩阵

图例说明：`☁️ 官方服务` · `🔓 开源项目` · `💻 本地运行` · `🔌 API` · `🆓 含免费额度`

| 产品 / 平台 | 官方地址 | 标签 | 核心定位 |
| :--- | :--- | :--- | :--- |
| **ChatGPT Web** | [chatgpt.com](https://chatgpt.com/) | `☁️ 官方` `🆓 免费额度` | ChatGPT 主站，集成对话、Canvas、Deep Research、Projects、语音与图像生成 |
| **OpenAI Platform** | [platform.openai.com](https://platform.openai.com/docs) | `☁️ 官方` `🔌 API` | 开发者控制台、API 文档、模型列表、Usage 监控与微调管理 |
| **OpenAI Playground** | [platform.openai.com/playground](https://platform.openai.com/playground) | `☁️ 官方` `🔌 API` | 官方交互式提示词与参数调试工作台（支持 System Prompt、Structured Outputs 与工具测试） |
| **OpenAI Status** | [status.openai.com](https://status.openai.com/) | `☁️ 官方` | 实时查看 ChatGPT、API 与各模型服务的可用性与故障状态 |
| **OpenAI Research** | [openai.com/research](https://openai.com/research) | `☁️ 官方` | OpenAI 官方研究论文、技术报告与安全对齐研究成果索引 |
| **OpenAI Cookbook** | [cookbook.openai.com](https://cookbook.openai.com/) | `🔓 开源` `🔌 API` | 官方代码实战食谱，涵盖函数调用、结构化输出、RAG、评估与 Agent 最佳实践 |
| **OpenAI Help Center** | [help.openai.com](https://help.openai.com/) | `☁️ 官方` | 账号、订阅计费、团队版与功能使用官方帮助中心 |

---

## ✨ ChatGPT 核心功能实战指南

除了基础对话，熟练运用以下原生功能可以成倍提升生产力：

1. **Canvas（协作画布）**
   - **定位**：左右分栏的文档与代码协同编辑工作区，告别在聊天框里反复复制粘贴整段内容。
   - **高阶用法**：选中特定段落局部润色、调整篇幅/语气；在代码模式下执行内联 Review、加注释、跨语言重构，并支持版本回退对比。
2. **Deep Research（深度研究）**
   - **定位**：多步自主调研 Agent，适合行业分析、竞品调研、技术选型与文献综述。
   - **高阶用法**：通过 `/deepresearch` 或工具菜单触发；先审阅并修正它生成的调研计划，再放手让其检索数十至上百个来源并输出带引用的结构化长报告。
3. **Projects & Project Memory（项目工作区）**
   - **定位**：将长期任务所需的系统指令、参考文件与专属记忆隔离在独立项目中，避免不同项目的上下文互相污染。
   - **高阶用法**：为“周报撰写”“代码审查”“英语学习”分别建立 Project，上传规范文档与模板，实现开箱即用。
4. **Operator（浏览器自动化智能体）**
   - **定位**：面向网页操作的多步执行能力，可协助完成表单填写、信息比对与跨页面流程操作。
5. **语音与图像多模态**
   - **定位**：支持低延迟实时语音对话（适合口语陪练与头脑风暴）以及原生对话式图像生成与局部修图。

---

## ✍🏻 Prompt 与 Context Engineering 指南

随着前沿模型与推理模型（Reasoning Models）的成熟，提示工程已从早期的“玄学咒语”转向**意图清晰 + 上下文精准供给（Context Engineering）**。完整版 6 大场景模板见 👉 **[`docs/prompts.md`](docs/prompts.md)**。

### 核心编写原则

| 原则 | 做法说明 | 避坑提醒 |
| :--- | :--- | :--- |
| **目标与格式先行** | 开门见山说明任务、受众、字数与输出格式（JSON / Markdown 表格 / 分点） | 避免含糊表达，少用“不要太长”，改用“控制在 200 字以内” |
| **分隔符隔离上下文** | 用 `"""`、`---` 或 `<document>...</document>` 包裹待处理文本 | 防止模型把参考资料中的文字误认为指令 |
| **Few-Shot 示例驱动** | 对风格或结构有严格要求时，给 1~3 组输入输出示例 | 纯靠形容词很难描述清楚固定排版和语气 |
| **推理模型极简原则** | 使用推理模型时，直接给清问题边界、约束与验收标准 | **不要**强行加“请一步步思考”等冗余微操指令 |
| **上下文隔离** | 一个独立主题/任务开一个新对话，善用 Projects 固定规范 | 避免超长无关历史记录稀释当前注意力 |

<details>
<summary>📋 点击展开 4 个高频即用 Prompt 模板（更多见 docs/prompts.md）</summary>

1. **技术方案评审**
   ```text
   你是一位资深后端架构师。请评审 <proposal> 中的技术方案：
   1. 指出高并发/边界条件下的潜在风险（按严重程度排序）
   2. 给出可落地的简化或替代方案
   3. 列出上线前必须验证的 3 个关键指标

   <proposal>
   {粘贴方案内容}
   </proposal>
   ```
2. **结构化 JSON 抽取**
   ```text
   请从 <content> 中提取：产品名称、版本号、发布时间、核心特性（数组）。
   严格输出合法 JSON，缺失字段填 null，不要输出任何解释或 Markdown 之外的多余文字。

   <content>
   {粘贴文本}
   </content>
   ```
3. **代码精准重构**
   ```text
   请重构以下函数，要求：
   - 保持对外接口和原有行为 100% 一致
   - 消除深层嵌套，提取单一职责辅助函数
   - 补充边界空值校验与简明 docstring
   ```
4. **长文深度提炼**
   ```text
   请阅读以下资料，按三段结构输出：
   - 一句话核心结论（不超过 30 字）
   - 3~5 条关键论据（每条附原文依据）
   - 可立即执行的 2 条行动建议
   ```

</details>

---

## 💻 OpenAI 官方开源项目与开发生态

> ⚡ **快速上手（Python / 终端 Agent）**：
> ```bash
> pip install openai                # 官方 Python SDK
> pip install openai-agents         # OpenAI Agents SDK
> npm install -g @openai/codex      # OpenAI Codex CLI 终端编程助手
> ```

| 项目 | 仓库地址 | 标签 | 说明 |
| :--- | :--- | :--- | :--- |
| **openai-python** | [github.com/openai/openai-python](https://github.com/openai/openai-python) | `🔓 开源` `🔌 API` | OpenAI 官方 Python SDK，支持同步/异步调用、流式输出、Structured Outputs 与 Responses API |
| **openai-node** | [github.com/openai/openai-node](https://github.com/openai/openai-node) | `🔓 开源` `🔌 API` | OpenAI 官方 TypeScript / Node.js SDK |
| **openai-agents-python** | [github.com/openai/openai-agents-python](https://github.com/openai/openai-agents-python) | `🔓 开源` `🔌 API` | OpenAI 官方轻量级多智能体框架（Handoffs、Guardrails、Tracing 与 MCP 支持） |
| **openai-agents-js** | [github.com/openai/openai-agents-js](https://github.com/openai/openai-agents-js) | `🔓 开源` `🔌 API` | OpenAI Agents SDK 的 TypeScript / JavaScript 官方实现 |
| **Codex CLI** | [github.com/openai/codex](https://github.com/openai/codex) | `🔓 开源` `💻 本地` | OpenAI 开源的终端编程 Agent，直接在本地仓库读写文件、执行命令与排查 Bug |
| **Whisper** | [github.com/openai/whisper](https://github.com/openai/whisper) | `🔓 开源` `💻 本地` | 经典开源多语言语音识别与翻译模型 |
| **tiktoken** | [github.com/openai/tiktoken](https://github.com/openai/tiktoken) | `🔓 开源` `💻 本地` | 高性能 BPE 分词器，用于精确计算 OpenAI 模型 Token 消耗与上下文切分 |
| **OpenAI Cookbook (Repo)** | [github.com/openai/openai-cookbook](https://github.com/openai/openai-cookbook) | `🔓 开源` | 官方示例代码库与工程实践集合 |
| **simple-evals** | [github.com/openai/simple-evals](https://github.com/openai/simple-evals) | `🔓 开源` | OpenAI 开源的轻量级模型基准评测框架 |

---

## 🛠️ OpenAI API 兼容客户端、网关与自托管

如果你通过 **OpenAI API Key** 或 **OpenAI 兼容接口（`/v1/chat/completions`、`/v1/responses`）** 构建个人或团队工作流，以下工具最为实用（完整部署与配置示例见 👉 **[`docs/openai-dev-and-deploy.md`](docs/openai-dev-and-deploy.md)**）：

### 桌面端 / Web 客户端（BYOK）
- **[Cherry Studio](https://github.com/CherryHQ/cherry-studio)** `🔓 开源` `💻 本地` — 高颜值开源桌面客户端，原生支持 OpenAI API、本地知识库、Prompt 管理与 MCP 工具调用。
- **[Chatbox](https://chatboxai.app/)** `🔓 开源` `💻 本地` — 老牌跨平台桌面/移动端客户端（Win / Mac / Linux / iOS / Android），开箱即用。
- **[NextChat](https://github.com/ChatGPTNextWeb/NextChat)** `🔓 开源` `☁️ 自托管` — 原 ChatGPT-Next-Web，支持一键部署到 Vercel 或 Docker 的轻量 ChatGPT Web 界面。
- **[LobeChat](https://github.com/lobehub/lobe-chat)** `🔓 开源` `☁️ 自托管` — 现代化开源对话框架，支持语音合成、插件市场与知识库管理。
- **[TypingMind](https://www.typingmind.com/)** `☁️ 云端` `🆓 免费额度` — 注重本地数据隐私、Prompt 库与团队共享的商业化 ChatGPT 前端增强界面。

### 自托管平台与科研专用
- **[Open WebUI](https://github.com/open-webui/open-webui)** `🔓 开源` `💻 本地` — 功能最全的私有化 ChatGPT 平替 Web 平台，支持 OpenAI API、RAG 文档问答与多用户权限管控。
- **[gpt_academic](https://github.com/binary-husky/gpt_academic)** `🔓 开源` `💻 本地` — 专为科研场景打造，内置 PDF/LaTeX 论文翻译、学术润色与代码工程剖析插件。
- **[ChuanhuChatGPT](https://github.com/GaiZhenbiao/ChuanhuChatGPT)** `🔓 开源` `💻 本地` — 轻量易用的图形化对话 Web UI，支持知识库与快捷微调工具。

### OpenAI API 网关、路由与代理层
- **[One API](https://github.com/songquanpeng/one-api)** `🔓 开源` `☁️ 自托管` — 经典的 OpenAI 接口管理与分发系统，支持额度分配、令牌管理与多渠道负载均衡。
- **[LiteLLM](https://github.com/BerriAI/litellm)** `🔓 开源` `🔌 API` — 将各类模型统一封装为标准 OpenAI SDK 格式的 Python 网关与代理层。

---

## 🧩 ChatGPT 浏览器插件与效率工具

| 工具 | 地址 | 标签 | 核心功能 |
| :--- | :--- | :--- | :--- |
| **沉浸式翻译** | [immersivetranslate.com](https://immersivetranslate.com/) | `🆓 免费额度` `🔌 API` | 支持接入 OpenAI API 的网页双语对照、PDF 与视频字幕翻译神器 |
| **OpenAI Translator** | [github.com/openai-translator/openai-translator](https://github.com/openai-translator/openai-translator) | `🔓 开源` `🔌 API` | 基于 OpenAI API 的跨平台划词翻译、语法润色与文本总结工具 |
| **ChatGPT Exporter** | [github.com/pionxzh/chatgpt-exporter](https://github.com/pionxzh/chatgpt-exporter) | `🔓 开源` | 一键将 ChatGPT 对话记录导出为 Markdown、JSON、HTML 或整页长图 |
| **ChatGPT for Google** | [github.com/wong2/chatgpt-google-extension](https://github.com/wong2/chatgpt-google-extension) | `🔓 开源` | 在搜索引擎结果页旁同步展示 ChatGPT 回答 |
| **ChatHub** | [github.com/chathub-dev/chathub](https://github.com/chathub-dev/chathub) | `🔓 开源` `🆓 免费额度` | 在浏览器侧边栏快捷唤起与对比 ChatGPT 回答 |
| **DocsGPT** | [github.com/arc53/docsgpt](https://github.com/arc53/docsgpt) | `🔓 开源` `🔌 API` | 基于 OpenAI API 快速搭建项目文档问答助手 |

---

## 🗃️ 精选社区知识库与学习资源

- ⭐️⭐️⭐️ **[dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)** — 最权威的开源提示词工程指南（含论文解读与多语言版本）
- ⭐️⭐️⭐️ **[f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts)** — 全球 Star 数最高的场景化角色提示词集合
- ⭐️⭐️ **[humanloop/awesome-chatgpt](https://github.com/humanloop/awesome-chatgpt)** — 英文 ChatGPT 经典资源列表
- ⭐️⭐️ **[yzfly/awesome-chatgpt-zh](https://github.com/yzfly/awesome-chatgpt-zh)** — 中文 ChatGPT 与开发实践精选指南
- ⭐️⭐️ **[OpenMindClub/awesome-chatgpt](https://github.com/OpenMindClub/awesome-chatgpt/blob/main/README.zh-cn.md)** — 中文 ChatGPT 入门与资源索引
- ⭐️ **[Learn Prompting](https://learnprompting.org/zh-Hans/docs/intro)** — 系统化的中文提示词工程免费互动课程
- ⭐️ **[What Is ChatGPT Doing?](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/)** — Stephen Wolfram 撰写的理解 GPT 工作原理的经典科普长文
- ⭐️ **[Ben’s Bites](https://www.bensbites.co/)** — 高质量的 AI 行业新闻与产品动态 Newsletter

---

## 📚 OpenAI 经典论文与技术演进

按时间顺序梳理理解 OpenAI 技术路线的关键里程碑：

| 年份 | 论文 / 报告 | 地址 | 核心贡献 |
| :--- | :--- | :--- | :--- |
| **2017** | *Attention Is All You Need* | [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) | 提出 Transformer 架构，奠定整个 GPT 系列的底层基石 |
| **2018** | *Improving Language Understanding by Generative Pre-Training (GPT-1)* | [OpenAI PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) | 验证“无监督预训练 + 有监督微调”的生成式预训练范式 |
| **2019** | *Language Models are Unsupervised Multitask Learners (GPT-2)* | [OpenAI PDF](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) | 展示大规模语言模型在零样本（Zero-Shot）多任务上的涌现能力 |
| **2020** | *Language Models are Few-Shot Learners (GPT-3)* | [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) | 揭示规模定律（Scaling Laws）与上下文学习（In-Context Learning）潜力 |
| **2022** | *Training language models to follow instructions with human feedback (InstructGPT)* | [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) | 提出 RLHF 对齐范式，直接孕育了 ChatGPT 的对话交互能力 |
| **2022** | *Chain-of-Thought Prompting Elicits Reasoning* | [arXiv:2201.11903](https://arxiv.org/abs/2201.11903) | 证明思维链（CoT）能显著激活大模型的复杂推理能力 |
| **2023** | *GPT-4 Technical Report* | [arXiv:2303.08774](https://arxiv.org/abs/2303.08774) | 迈向大规模多模态输入与高阶推理能力的重要里程碑 |
| **2024+** | *OpenAI Reasoning & Agentic Era (o-series / GPT-5+ / Agents)* | [OpenAI News & Index](https://openai.com/news/) | 测试时计算（Test-Time Compute）、原生工具调用与自主研究/编程智能体时代 |

---

## 🤔 常见问题（FAQ）

1. **为什么之前指南里的 Custom GPTs、GPT Plugins、Sora 独立入口、New Bing/Bard 教程被移除了？**
   - 随着生态演进，OpenAI 已将早期插件与 Custom GPTs 逐步整合进更强大的 **Projects、原生工具调用与开放协议**；Sora 也已停止作为独立产品提供服务；而早期的新必应、Bard 与 Slack 挂载 Claude 教程属于 2023 年历史方案，目前已全面过时。
2. **还有必要使用第三方“镜像站”或共享账号吗？**
   - 不建议。2023 年大量镜像站已关停，且存在对话隐私与 Prompt 泄露风险。如需在国内或本地稳定调用，建议通过官方平台，或使用 **Cherry Studio / Chatbox / Open WebUI** 配合正规 API 网关使用。
3. **如何减少 API 调用或日常对话中的“模型幻觉”？**
   - 事实查询优先开启 ChatGPT 联网搜索或使用 **Deep Research**；代码开发场景使用 **Codex CLI** 或带工作区上下文的工具，并将最新官方文档注入上下文（Context Engineering），不要仅依赖模型静态训练记忆。

---

## 🤝 参与贡献与维护

欢迎提交 Issue 或 Pull Request 共同完善这份 ChatGPT & OpenAI 中文指南！

- 提交前请先阅读 **[贡献指南 CONTRIBUTING.md](CONTRIBUTING.md)**
- 如果你是仓库维护者或 AI Coding Agent，请先阅读 **[维护指南 AGENTS.md](AGENTS.md)**

### 📈 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=ai919/Awesome-ChatGPT&type=Date)](https://star-history.com/#ai919/Awesome-ChatGPT&Date)

---

<div align="center">
如果这个项目对你有帮助，欢迎点一颗 ⭐️ Star 支持持续更新！
</div>
