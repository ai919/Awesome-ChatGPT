# 🧩 Agents / Skills / MCP 精选

> 返回主指南：[README.md](../README.md)
> 一句话选型：想快速搭多智能体先看 OpenAI Agents SDK；要长流程/可恢复状态看 LangGraph；要给助手接工具看 MCP；要复用现成技能看 Agent Skills。星数为 2026-12-15 核验，实测与未实测分开标注。

## 先分清四个概念

| 概念 | 解决什么 | 典型入口 |
| :--- | :--- | :--- |
| **Agent 框架** | 让模型自己规划、调工具、多步执行 | OpenAI Agents SDK、LangGraph |
| **MCP** | 给 AI 助手接外部工具/数据的标准协议 | modelcontextprotocol/servers |
| **Skills** | 把可复用的做事方法打包成技能文件 | anthropics/skills |
| **编程智能体** | 在终端/IDE 里读写仓库、跑命令改代码 | openai/codex |

## 🤖 Agent 框架精选（未实测，星数 2026-12-15 核验）

- **[openai/openai-agents-python](https://github.com/openai/openai-agents-python)** `🔓 开源` — 31,250 星。OpenAI 官方轻量多智能体框架：Handoffs、Guardrails、Tracing、MCP，ChatGPT 生态用户首选起点。
- **[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)** `🔓 开源` — 46,329 星。图式编排、状态可恢复，适合长流程与需要人工介入的生产级 Agent。
- **[microsoft/autogen](https://github.com/microsoft/autogen)** `🔓 开源` — 62,002 星。微软多智能体编程框架，适合研究多 Agent 协作与对话式编排。
- **[crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)** `🔓 开源` — 61,881 星。角色扮演式多 Agent 协作，上手快，适合内容/调研类流水线原型。

## 🔌 MCP 精选（未实测，星数 2026-12-15 核验）

- **[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)** `🔓 开源` — 92,875 星。MCP 官方参考服务器合集，先从这里挑文件、Git、数据库等现成 Server。
- **[punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)** `🔓 开源` — 99,184 星。社区 MCP Server 大全，找小众工具先搜这里，再核维护状态与权限范围。

> ⚠️ 安全提醒：MCP Server 能读写你的文件/账号，安装前看源码与权限，密钥只放本地环境变量，不要把生产密钥交给来路不明的 Server。

## 🛠️ Skills 与编程智能体（未实测，星数 2026-12-15 核验）

- **[anthropics/skills](https://github.com/anthropics/skills)** `🔓 开源` — 208,133 星。Agent Skills 公开仓库，学技能文件怎么写、怎么复用先看它。
- **[openai/codex](https://github.com/openai/codex)** `🔓 开源` — 138,510 星。OpenAI 官方终端编程 Agent，本地仓库读写、跑命令、排查 Bug。
- **[gnawbit/tabretake](https://github.com/gnawbit/tabretake)** `🔓 开源` `Codex Skill` — 195 星、MIT（2026-12-31 核验，作者自荐 Issue #34 已披露）：把 Web 应用操作录一次，页面改版后让 Codex 复用仓库里的步骤、用本地 CLI 重拍 README 动图（也可出 9:16 视频），再对照关键帧与运行报告检查；[2048 示例](https://gnawbit.github.io/tabretake/retake-readme-gif/)可对比两次录制。未实测重拍流程

## 📚 行业实战（社区贡献，已核验站点可访问）

- **[律师 AI 实务手册](https://lttxzmj.github.io/lawpulse-site/blog/index.html)** `🆓 免费` — 9 篇按「认知→上手→实务→风控→进阶」编排：合同审查工作流、AI 编造法条三步核查、提示词模板、给律师的 MCP 入门。维护团队法脉 LawPulse 自荐并已披露利益相关（PR #14），2026-12-15 核验站点可访问，未实测其付费产品。

- **[给网页 AI 的直接工具 SOP](https://github.com/Anagnoraxis/mcpx-web-local-guide/blob/main/prompts/direct-tools-sop.zh.md)** `🆓 免费` — 作者 Anagnoraxis 自荐并已披露利益相关（Issue #16）：ChatGPT 经 MCPX 连接本人 Windows 后，用单文件 marker 练习「先读版本、冲突停写、回读核对」的验收流程，模板 MIT。2026-12-16 核验链接可访问，未实测全流程；提示词本身不能授予权限，需先备好账号与本地连接器。

- **[Health Vietnam](https://github.com/healthvietnam/healthvietnam.com)** `🆓 免费` `MCP` — 作者自荐并已披露利益相关（Issue #17）：免鉴权 Remote MCP（`https://healthvietnam.com/mcp`）与 5 个可安装 `SKILL.md` 临床/检验/营养技能包，配套多语言医学科普目录与临床计算器（BMI/TDEE 用 WHO 亚太标准、eGFR 用 CKD-EPI 2021）。仓库 2 星、CC BY 4.0，2026-12-17 核验站点可访问，未实测 MCP 调用；内容仅供健康科普与信息查询，不替代医疗诊断或处方。

- **[Offhand AI](https://offhandapp.com/mcp)** `MCP` — Offhand AI 团队自荐并已披露利益相关（PR #24）：免费 Remote MCP 团队协作平台，可在 ChatGPT、Claude、Codex、Gemini、Muse 之间交接任务，支持状态跟踪、交付物回传与文件附件；官方说明为三件套任务工具（list_todos / add_task / update_task）加 OAuth 授权。2026-12-23 核验页面可访问，未实测交接流程；接入前先确认每个智能体的授权范围，断开即撤销访问。

- **[Sofia MCP](https://docs.sofia-post.com/en/developers/mcp-clients)** `MCP` — 产品方自荐并已披露利益相关（Issue #30）：托管式 Remote MCP（`https://mcp.sofia-post.com`，OAuth 授权），支持 MCP 的 ChatGPT 等客户端可查询已连接社交账号、为确认过的文案排期发布并看表现；公开配置仓 [badjilounes/sofia-mcp](https://github.com/badjilounes/sofia-mcp) 仅含注册清单与客户端配置（0 星，MIT 只覆盖仓内文件，托管服务受其条款约束）。2026-12-28 核验文档/定价/配置仓可访问，未实测发布流程；投稿方称免费版每平台每月 4 条（以[定价页](https://www.sofia-post.com/en/pricing)为准），大陆可用性未验证。授权前核对权限范围，发布/删除类操作先人工确认。

- **[WareRushAI](https://warerushai.com)** `MCP` — WareRushAI 团队自荐并已披露利益相关（PR #38）：面向多平台跨境电商卖家的库存、订单与履约中台，提供 Remote MCP 接入，支持 ChatGPT/Claude 等客户端查询库存、同步多市场订单与生成快递面单。2027-01-01 核验官网可访问，未实测 MCP 调用；商业托管服务、需注册企业账号使用，套餐与功能以官网为准（原 PR 的「0% GMV 抽成」说法未在官网核到、未予收录，链接已改指官网首页而非竞品对比页）。授权前核对权限范围，涉及订单/面单的操作先人工确认。

- **[Verpeak](https://verpeak.com/mcp)** `MCP` — Verpeak 团队自荐并已披露利益相关（PR #47）：面向品牌、电商与代理商的 AI 搜索可见度（GEO/AEO）平台，提供 Remote MCP（`https://verpeak.com/api/mcp`），可在 ChatGPT/Claude 等客户端里检测 AI 爬虫的 robots.txt 放行状态、验证 `/llms.txt` 与 `/pricing.md`、查询跨引擎引用表现，另有免费在线检测工具 [AI Bots Checker](https://verpeak.com/tools/ai-bots-checker)。2027-01-02 核验 MCP 页/定价页/检测工具可访问，未实测 MCP 调用；有免费档，付费 Starter 年付 $82/月（原 PR 的「$79/月」未在定价页核到、已按定价页修正），以[官网定价页](https://verpeak.com/pricing)为准

- **[TallyDiff Lite · Shopify 对账技能](https://github.com/whm8016/tallydiff-lite/blob/main/skills/shopify-payout-reconciliation/SKILL.md)** `Agent Skill` — 作者自荐并披露商业利益（Issue #41）：给 Codex 等助手的 Shopify 结算与银行入账核对技能，按银行参考号在本地匹配两份 CSV，区分「总额相等」与「逐笔相符」（0 星，2027-01-02 核验，技能免费运行但作者保留版权、无开源再分发授权，未实测；同项目另售付费 Excel/PDF 工具、用此技能无需购买。财务数据先脱敏，宿主助手可能传输参数或输出）

## 选型避坑

1. 先用单 Agent + 工具跑通，再上多 Agent；多 Agent 的调试成本通常被低估。
2. 框架星数高不等于适合你：看最近提交、Issue 响应与文档是否跟得上模型迭代。
3. 涉及账号/文件权限的 MCP 与 Skills，先在沙箱/测试目录试，别直接给生产环境。
