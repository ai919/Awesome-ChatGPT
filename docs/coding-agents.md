# 💻 编程智能体横向对比（Coding Agents）

> 返回主指南：[README.md](../README.md) · 相关：[Agents / Skills / MCP 精选](agents-mcp.md)
> 星数与维护状态为 2026-12-16 核验；本页为选型参考，未逐一实测，价格与额度以各官网为准。

编程智能体分三类：**终端型**（在命令行里读写仓库、跑命令）、**IDE 型**（住在编辑器里）、**平台型**（云端/自托管的自治开发环境）。选型先看三件事：你已有的订阅/API Key 能不能复用、要不要多模型切换、代码能不能出本机。

## ⌨️ 终端型（CLI）

| 项目 | 星数（2026-12-16） | 定位与适合谁 |
| :--- | ---: | :--- |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 233,372 | 开源终端编程 Agent，多模型接入；想自由换模型、不用绑定单一厂商的先看它 |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 159,402 | Anthropic 官方终端 Agent，理解整个代码库、多文件改动与跑命令；已有 Claude 订阅的人顺手 |
| [openai/codex](https://github.com/openai/codex) | 138,679 | OpenAI 官方终端 Agent，本地仓库读写与排查 Bug；ChatGPT 订阅用户优先试（`npm install -g @openai/codex`） |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 110,012 | Google 官方开源终端 Agent；Gemini 生态与免费额度用户 |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | 50,479 | 老牌终端结对编程，Git 集成好；注意 2026-05 后未见新提交，维护放缓，新项目慎选 |
| [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) | 31,402 | 通义千问官方终端 Agent，中文场景友好 |

## 🧑‍💻 IDE 型（编辑器内）

| 项目 | 星数（2026-12-16） | 定位与适合谁 |
| :--- | ---: | :--- |
| [cline/cline](https://github.com/cline/cline) | 72,196 | 开源自治编程 Agent，IDE 扩展 + CLI + SDK，自带 API Key 按量付费，模型可换 |
| [continuedev/continue](https://github.com/continuedev/continue) | 36,691 | 开源编程 Agent，可自托管、接本地模型，适合代码不出内网的团队 |
| [RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code) | 24,215 | 编辑器内多角色 Agent 团队；注意 2026-05 后未见新提交，维护放缓 |
| [Cursor](https://cursor.com) | 闭源产品 | AI 原生编辑器，补全与 Agent 一体；订阅制，以官网为准 |
| [Windsurf](https://windsurf.com) | 闭源产品 | AI 原生编辑器，主打流程式协作；订阅制，以官网为准 |

## ☁️ 平台型（自治开发环境）

- **[OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)** `🔓 开源` — 95,625 星（2026-12-16 核验）。AI 驱动开发平台，可自托管，让 Agent 在隔离环境里自主改代码、跑测试；适合想把整活外包给 Agent 又要可控的团队。

## 🐋 编排层（多 Agent 舰队，2026-12-18 新增）

- **[stablyai/orca](https://github.com/stablyai/orca)** `🔓 开源` — 192,186 星（2026-12-18 核验），MIT。不是又一个编程 Agent，而是坐在 Codex / Claude Code 等终端 Agent 之上的编排层：用你自己的订阅并行跑多个 Agent，各自独立 worktree，桌面/手机/远程三端遥控，可从 Slack/Linear/GitHub 派活并回收 PR；适合已经重度用终端 Agent、想把单兵变舰队的人。未实测，接入前先看其权限与遥测说明。

## 🌱 社区新项目观察（星数低、未实测）

- **[Piⁿ（Pi-n）](https://github.com/zhexusun10/Pi-n)** `🔓 开源` — 3 星（2026-12-20 核验），MIT，社区自荐（Issue #19，利益相关已披露）。基于 Pi 的本地优先桌面编程工作台（macOS/Windows 原生，Linux 浏览器包），Direct 单 agent / Compile 多 agent 编排，模型服务需自行连接（支持 Codex OAuth 登录）。作者自测同一仓库首轮 `Hi` 上下文 Piⁿ Direct 1.17k vs Codex 18k tokens——**作者自测、未经独立复现**，不能据此推算完整任务费用；项目极新，先观察维护持续性。
- **[DinGo 助手](https://github.com/Cedar15243/dingo-for-codex)** `Windows` — 项目方自荐已披露（Issue #40）：在微软商店版 Codex 输入框里做「优化/下一步/续写」草稿辅助，草稿可编辑、可还原、发送由你确认，中文界面（0 星，2027-01-02 核验，桌面程序未开源、两个安装包均未签名，未实测；「下一步/续写」会把近期对话交给所选模型并可能产生费用，先用不含隐私的样例体验，安装前核对来源与 SHA-256）

## 怎么选（一句话版）

- 已有 ChatGPT 订阅 → 先 [Codex](https://github.com/openai/codex)；已有 Claude 订阅 → 先 [Claude Code](https://github.com/anthropics/claude-code)，别重复付费。
- 想多模型自由切换、按 API 量付费 → [opencode](https://github.com/anomalyco/opencode)（终端）或 [Cline](https://github.com/cline/cline)（编辑器）。
- 代码不能出内网 → [Continue](https://github.com/continuedev/continue) / [OpenHands](https://github.com/OpenHands/OpenHands) 自托管 + 本地模型。
- 不想折腾配置、要开箱即用 → [Cursor](https://cursor.com) / [Windsurf](https://windsurf.com) 这类 AI 编辑器。
- 避坑：星数高不等于还在维护，先看最近提交日期（如上表 Aider、Roo Code 已放缓）；来路不明的「免费无限版」多为共享账号池，代码与隐私风险自担，不推荐。
