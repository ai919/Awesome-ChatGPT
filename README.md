# 🤖 Awesome ChatGPT & AI 中文全指南（2026 版）🤖

> 一个持续更新的 **AI 大模型、Prompt 工程、AI 编程、Agent / MCP 生态与实用工具** 中文知识库。  
> 本指南汇集了经过筛选的高价值官方入口、开源项目、工程实践与经典论文，帮助初学者快速上手，也帮助开发者构建现代化的 AI 工作流。

- 🌐 个人维护的 AI 导航网站：[itis.chat](https://itis.chat)
- 📅 最近全面重构更新：**2026 年 12 月**

---

## 📑 目录

- [🌐 主流大模型与官方入口](#-主流大模型与官方入口)
- [🗃️ 精选外部知识库与资讯源](#-精选外部知识库与资讯源)
- [✍🏻 Prompt 与 Context Engineering 指南](#-prompt-与-context-engineering-指南)
  - [核心原则（通用）](#核心原则通用)
  - [推理模型与 Context Engineering 新范式](#推理模型与-context-engineering-新范式)
  - [高频实用 Prompt 模式](#高频实用-prompt-模式)
- [💻 AI 编程与 Agent 开发生态](#-ai-编程与-agent-开发生态)
  - [AI IDE 与终端编程助手](#ai-ide-与终端编程助手)
  - [MCP（Model Context Protocol）生态](#mcpmodel-context-protocol生态)
- [🛠️ 客户端、本地部署与工作流平台](#-客户端本地部署与工作流平台)
  - [多模型桌面 / Web 客户端](#多模型桌面--web-客户端)
  - [本地模型运行与自托管](#本地模型运行与自托管)
  - [Agent 与工作流编排平台](#agent-与工作流编排平台)
  - [实用浏览器插件与效率项目](#实用浏览器插件与效率项目)
- [🎨 多模态创作与垂直应用](#-多模态创作与垂直应用)
- [📚 经典论文与技术演进脉络](#-经典论文与技术演进脉络)
- [🤔 常见问题与使用建议](#-常见问题与使用建议)

---

## 🌐 主流大模型与官方入口

> 2024–2026 年间，大模型已从单纯的文本聊天演进为支持**深度推理、实时联网搜索、原生多模态与自主工具调用（Agent）**的通用智能体。

| 平台 / 产品 | 官方网页端 | 开发者平台 / API | 核心定位与代表模型 |
| :--- | :--- | :--- | :--- |
| **ChatGPT (OpenAI)** | [chatgpt.com](https://chatgpt.com/) | [platform.openai.com](https://platform.openai.com/docs) | 综合能力与生态标杆，支持 GPT 系列、推理模型、Deep Research 与语音多模态 |
| **Claude (Anthropic)** | [claude.ai](https://claude.ai/) | [platform.claude.com](https://platform.claude.com/) | 长上下文、高质量写作与代码能力突出（Claude 5.5 系列 / Claude Code） |
| **Gemini (Google)** | [gemini.google.com](https://gemini.google.com/) | [ai.google.dev](https://ai.google.dev/) | 原生多模态与超长上下文，深度集成 Google Workspace（原 Bard 已全面升级为 Gemini） |
| **DeepSeek** | [chat.deepseek.com](https://chat.deepseek.com/) | [platform.deepseek.com](https://platform.deepseek.com/) | 国产开源与高性价比代表，推理与代码能力优异（DeepSeek-V4 / R1 系列） |
| **Qwen (阿里通义千问)** | [qwen.ai](https://qwen.ai/) | [huggingface.co/Qwen](https://huggingface.co/Qwen) | 开源生态极其丰富，覆盖全尺寸文本、视觉与代码模型（Qwen4-Max / Qwen3） |
| **Perplexity** | [perplexity.ai](https://www.perplexity.ai/) | [docs.perplexity.ai](https://docs.perplexity.ai/) | 专注实时检索与引用溯源的 AI 搜索引擎 |
| **Microsoft Copilot** | [copilot.microsoft.com](https://copilot.microsoft.com/) | — | 微软生态 AI 助手（原 New Bing 已整合升级为 Copilot） |

---

## 🗃️ 精选外部知识库与资讯源

以下精选自原指南并核验活跃的高质量社区仓库与学习站点（已清理失效与重复链接）：

### 开源资源列表
- ⭐️⭐️⭐️ [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) — 最权威的开源提示词工程指南，含论文、技巧与多语言版本
- ⭐️⭐️⭐️ [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) — 经典的场景化角色提示词集合
- ⭐️⭐️ [humanloop/awesome-chatgpt](https://github.com/humanloop/awesome-chatgpt) — 英文 ChatGPT 工具与资源列表
- ⭐️⭐️ [OpenMindClub/awesome-chatgpt (中文)](https://github.com/OpenMindClub/awesome-chatgpt/blob/main/README.zh-cn.md) — 中文教程与生态索引
- ⭐️⭐️ [yzfly/awesome-chatgpt-zh](https://github.com/yzfly/awesome-chatgpt-zh) — 中文 ChatGPT 精选指南
- ⭐️⭐️ [taishi-i/awesome-ChatGPT-repositories](https://github.com/taishi-i/awesome-ChatGPT-repositories) — GitHub 相关开源项目聚合

### 教程与行业 Newsletter
- [Learn Prompting](https://learnprompting.org/zh-Hans/docs/intro) — 系统化的中文提示词互动教程
- [Ben’s Bites](https://www.bensbites.co/) — 高质量 AI 行业资讯与新产品动态邮件订阅
- [OpenAI Research Index](https://openai.com/research) — OpenAI 官方研究论文与技术报告索引
- [Stephen Wolfram: What Is ChatGPT Doing?](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/) — 通俗而深入理解大语言模型原理的经典长文

---

## ✍🏻 Prompt 与 Context Engineering 指南

随着模型本身理解和推理能力的飞跃，提问方式也从早期的“魔法咒语（Prompt Trick）”演进为**清晰表达意图 + 提供精准上下文（Context Engineering）**。

### 核心原则（通用）

1. **清晰、具体与目标明确**
   - 直接说明任务目标、受众、输出格式与约束条件。
   - 正向表达通常比单纯禁止更有效（例如用“请控制在 200 字以内、分 3 点输出”替代“不要写太长”）。
2. **用分隔符隔离指令与待处理文本**
   - 当输入包含大量待总结、翻译或改写的资料时，使用 `"""`、`---` 或 XML 标签（如 `<document>...</document>`）明确边界，避免模型混淆指令和内容。
   ```text
   请将 <text> 标签内的会议纪要提炼为 3 条可执行待办事项（JSON 格式返回）：

   <text>
   {在此粘贴会议纪要}
   </text>
   ```
3. **提供高质量示例（Few-Shot）**
   - 当你对输出格式、语气或分类标准有严格要求时，给出 1~3 个完整输入/输出示例，效果远胜长篇大论的文字规则。
4. **一个独立任务一个新对话**
   - 避免在同一窗口无限叠加无关话题，防止历史上下文污染当前推理质量。
5. **复杂任务拆解与迭代**
   - 先让模型列出大纲或执行计划，确认无误后再分步生成正文或代码。

### 推理模型与 Context Engineering 新范式

- **针对推理模型（Reasoning Models）**：使用具备内置思考链的推理模型（如 o 系列、DeepSeek-R1、Claude 思考模式等）时，**不要强迫它“一步步思考”或给过于琐碎的微操步骤**，直接给出清晰的问题背景、约束边界与验收标准，模型自身会完成多步推理规划。
- **从 Prompt 走向 Context Engineering**：在代码开发、知识库问答或 Agent 场景下，决定输出上限的往往不是“一句话怎么写”，而是你是否向模型提供了**准确的文件片段、接口文档、报错日志、项目规范（如 `AGENTS.md` / `.cursorrules`）**以及工具访问权限。

### 高频实用 Prompt 模式

<details>
<summary>点击展开 5 个高频通用模板（角色设定 / 结构化抽取 / 深度总结 / 代码审查 / 风格改写）</summary>

1. **角色与视角设定**
   ```text
   你是一位拥有 10 年经验的后端架构师。请评估以下数据库分库分表方案的潜在瓶颈，重点指出跨库事务与热点数据风险，并给出可落地的改进建议。
   ```
2. **结构化信息抽取**
   ```text
   请从下文提取所有提到的公司名称、融资金额与时间，严格按 JSON 数组输出，缺失字段填 null，不要输出额外解释：
   """
   {待分析文本}
   """
   ```
3. **长文深度总结（要点 + 行动项）**
   ```text
   请阅读以下文章并按以下结构输出：
   1. 一句话核心结论
   2. 3~5 个关键论据（每点不超过 40 字）
   3. 对普通开发者/从业者的直接启发
   ```
4. **代码审查与重构**
   ```text
   请审查以下函数，指出：
   - 潜在的边界条件 Bug 或安全隐患
   - 性能可优化点
   - 给出保持原有行为不变的精简重构版本
   ```
5. **去 AI 味风格改写**
   ```text
   请将以下初稿改写为自然、克制的中文技术博客风格：删去“总而言之”“不言而喻”等套话，用短句表达，保留所有技术细节与数据。
   ```

</details>

---

## 💻 AI 编程与 Agent 开发生态

2024 年以来，AI 编程从早期的代码补全（Autocomplete）全面进入 **AI 原生 IDE 与终端自主 Agent** 时代。

### AI IDE 与终端编程助手

| 工具 | 官网 / 仓库 | 类型 | 核心特点 |
| :--- | :--- | :--- | :--- |
| **Cursor** | [cursor.com](https://www.cursor.com/) | AI IDE | 行业标杆级 AI 代码编辑器，支持全库索引、Composer 多文件编辑与 MCP |
| **Claude Code** | [anthropic.com](https://www.anthropic.com/) | 终端 Agent | Anthropic 官方命令行 Agent，直接读写文件、执行命令与测试闭环 |
| **Windsurf** | [windsurf.com](https://windsurf.com/) | AI IDE | 原 Codeium 团队打造的 Agentic IDE，强调 Cascade 上下文联动 |
| **Cline** | [github.com/cline/cline](https://github.com/cline/cline) | VS Code 插件 | 开源自主编程 Agent，支持自带 API Key、本地模型与 MCP 扩展 |
| **OpenAI Codex CLI** | [github.com/openai/codex](https://github.com/openai/codex) | 终端 Agent | OpenAI 开源的轻量级终端编程 Agent |

### MCP（Model Context Protocol）生态

**MCP** 是由 Anthropic 发起并捐赠给开源社区的开放标准协议，被称为“AI 应用的 USB-C 接口”，让不同模型和客户端能以统一方式连接本地文件、数据库、浏览器与各类 SaaS 工具。

- 📖 **官方协议文档**：[modelcontextprotocol.io](https://modelcontextprotocol.io/)
- 🧩 **官方与社区 Servers 仓库**：[github.com/modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- 🔍 **常见高实用 MCP 能力**：
  - **GitHub / Git**：直接读取 Issue、PR、Commit 历史并协助提交变更
  - **Playwright / Chrome DevTools**：让 Agent 自动化操作浏览器、调试前端性能与页面状态
  - **Postgres / Supabase / SQLite**：安全查询与分析数据库结构及数据
  - **Context7 / 文档检索**：实时注入最新开源库文档，减少模型 API 幻觉

---

## 🛠️ 客户端、本地部署与工作流平台

### 多模型桌面 / Web 客户端

适合自带 API Key（BYOK）、统一管理 OpenAI / Claude / Gemini / DeepSeek 及本地模型的全能客户端：

| 项目 | 官网 / GitHub | 支持平台 | 特点 |
| :--- | :--- | :--- | :--- |
| **Cherry Studio** | [github.com/CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio) | Win / Mac / Linux | 极受欢迎的开源多模型桌面客户端，内置知识库、MCP 支持与丰富的中文生态适配 |
| **Chatbox** | [chatboxai.app](https://chatboxai.app/) | Win / Mac / Linux / 移动端 | 老牌跨平台开源客户端，界面简洁，支持云端 API 与本地模型 |
| **LobeChat** | [github.com/lobehub/lobe-chat](https://github.com/lobehub/lobe-chat) | Web / Docker | 设计现代的开源 AI 会话框架，支持多模态、插件系统与知识库 |
| **NextChat** | [github.com/ChatGPTNextWeb/NextChat](https://github.com/ChatGPTNextWeb/NextChat) | Web / 桌面端 | 原 ChatGPT-Next-Web，一键部署到 Vercel/Docker 的经典轻量 Web UI |
| **TypingMind** | [typingmind.com](https://www.typingmind.com/) | Web / Mac | 注重本地隐私、Prompt 库与团队协作的商业化前端界面 |

### 本地模型运行与自托管

| 项目 | 官网 / GitHub | 定位 | 说明 |
| :--- | :--- | :--- | :--- |
| **Ollama** | [ollama.com](https://ollama.com/) | 本地模型引擎 | 一条命令在本地运行 Llama、Qwen、DeepSeek、Gemma 等开源模型 |
| **LM Studio** | [lmstudio.ai](https://lmstudio.ai/) | 本地桌面运行时 | 图形化搜索、下载并运行 GGUF/MLX 本地模型，提供兼容 OpenAI 的本地 API |
| **Open WebUI** | [github.com/open-webui/open-webui](https://github.com/open-webui/open-webui) | 自托管 Web 平台 | 功能最全的私有化 ChatGPT 平替界面，原生适配 Ollama、RAG 与多用户权限 |
| **vLLM** | [github.com/vllm-project/vllm](https://github.com/vllm-project/vllm) | 高性能推理引擎 | 面向生产环境与 GPU 集群的高吞吐 LLM 推理服务框架 |
| **gpt_academic** | [github.com/binary-husky/gpt_academic](https://github.com/binary-husky/gpt_academic) | 科研专用工具 | 专为论文阅读、LaTeX 翻译、学术润色与代码剖析优化的经典开源项目 |
| **ChuanhuChatGPT** | [github.com/GaiZhenbiao/ChuanhuChatGPT](https://github.com/GaiZhenbiao/ChuanhuChatGPT) | 轻量 Web UI | 为多种 LLM 提供轻快易用的图形化对话界面 |

### Agent 与工作流编排平台

- **[Dify](https://github.com/langgenius/dify)**（[dify.ai](https://dify.ai/)）：开源 LLM 应用开发平台，提供可视化工作流编排、RAG 知识库与 API 发布能力。
- **[n8n](https://n8n.io/)**：支持自托管的自动化工作流引擎，内置丰富的 AI Agent 与大模型节点。
- **[Coze（扣子）](https://www.coze.cn/)** / [coze.com](https://www.coze.com/)：零代码快速搭建并发布多平台 AI Bot 与工作流。

### 实用浏览器插件与效率项目

- **[ChatHub](https://github.com/chathub-dev/chathub)**：在浏览器侧边栏同时对比多个大模型回答。
- **[沉浸式翻译](https://immersivetranslate.com/)**：支持接入多种大模型 API 的双语网页与 PDF/视频字幕翻译插件。
- **[OpenAI Translator](https://github.com/openai-translator/openai-translator)**：基于大模型 API 的开源划词翻译、润色与总结桌面/浏览器工具。
- **[ChatGPT Exporter](https://github.com/pionxzh/chatgpt-exporter)**：将 ChatGPT 对话记录导出为 Markdown、JSON、PNG 或 HTML。
- **[DocsGPT](https://github.com/arc53/docsgpt)**：开源项目文档问答助手。

---

## 🎨 多模态创作与垂直应用

| 领域 | 工具名称 | 官方地址 | 简介 |
| :--- | :--- | :--- | :--- |
| **图像生成** | **Flux (Black Forest Labs)** | [blackforestlabs.ai](https://blackforestlabs.ai/) | 开源与商业兼具的高水准图像生成模型家族 |
| **图像生成** | **Midjourney** | [midjourney.com](https://www.midjourney.com/) | 艺术质感与审美表现极强的图像创作平台（已支持网页版） |
| **图像生成** | **Adobe Firefly** | [firefly.adobe.com](https://firefly.adobe.com/) | 面向设计工作流的商用安全图像生成与编辑套件 |
| **图像处理** | **Remove.bg / Cleanup.pictures** | [remove.bg/zh](https://www.remove.bg/zh) / [cleanup.pictures](https://cleanup.pictures/) | 极速抠图去背景与局部物体擦除工具 |
| **视频生成** | **Sora (OpenAI)** | [sora.com](https://sora.com/) | OpenAI 文生视频与多模态视频编辑平台 |
| **视频生成** | **可灵 Kling AI** | [klingai.com](https://www.klingai.com/) | 表现出色的文生视频 / 图生视频创作平台 |
| **视频生成** | **Runway** | [runwayml.com](https://www.runwayml.com/) | 专业影视级 AI 视频生成与后期工具集 |
| **音频音乐** | **Suno** | [suno.com](https://suno.com/) | 输入文本即可生成带完整人声与编曲的歌曲 |
| **音频音乐** | **Udio** | [udio.com](https://www.udio.com/) | 高音质 AI 音乐创作与编曲平台 |
| **文档/研究** | **NotebookLM (Google)** | [notebooklm.google.com](https://notebooklm.google.com/) | 上传文献、网页或音视频，基于来源生成笔记与播客式音频摘要 |
| **PDF 交互** | **ChatPDF / ChatDOC** | [chatpdf.com](https://www.chatpdf.com/) / [chatdoc.com](https://chatdoc.com/) | 专注 PDF 论文与文档的快速问答与引用定位 |

---

## 📚 经典论文与技术演进脉络

理解大模型从“语言补全”走向“指令遵循、多模态与深度推理”的关键节点：

- **2017 · Transformer**：[Attention Is All You Need](https://arxiv.org/abs/1706.03762) — 现代大语言模型的基石架构
- **2020 · GPT-3**：[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — 揭示上下文学习（In-Context Learning）与规模定律潜力
- **2022 · InstructGPT / RLHF**：[Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — 奠定 ChatGPT 对话对齐的核心范式
- **2022 · CoT 思维链**：[Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) — 证明逐步推理可显著提升复杂任务准确率
- **2023 · GPT-4**：[GPT-4 Technical Report](https://arxiv.org/abs/2303.08774) — 迈向大规模多模态与强推理能力的重要里程碑
- **2025 · 开源推理范式**：[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) — 展示纯强化学习驱动推理能力与开源生态的突破

---

## 🤔 常见问题与使用建议

1. **为什么之前文档里的 New Bing、Bard、Slack 版 Claude 都找不到了？**
   - New Bing 已全面整合为 **Microsoft Copilot**；Google Bard 已更名并升级为 **Gemini**；Claude 已全面转向独立网页端（`claude.ai`）、桌面端与 **Claude Code**，不再依赖早期的 Slack 挂载曲线救国方案。
2. **还有必要使用第三方“镜像站集群”吗？**
   - 2023 年大量镜像站与共享账号已关停，且存在隐私泄露风险。如今国内已有 **DeepSeek、通义千问（Qwen）** 等免费且高性能的官方选择；如有跨模型需求，更推荐使用 **Cherry Studio、Chatbox、Open WebUI** 搭配官方或正规 API 使用。
3. **如何避免在开发或日常使用中遇到“模型幻觉”？**
   - 事实性检索优先使用带联网引用溯源的工具（如 **Perplexity** 或开启联网搜索的模型）；编程与文档查询尽量通过 **MCP** 或本地 RAG 注入真实上下文（Context Engineering），不要仅凭模型训练记忆回答最新 API 问题。

---

## 📄 License

本项目采用 [MIT License](LICENSE) 开源。欢迎提交 Issue 或 Pull Request 共同维护这份中文 AI 指南！
