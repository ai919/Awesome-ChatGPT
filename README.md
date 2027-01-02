<div align="center">

# 🤖 Awesome ChatGPT & OpenAI 中文全指南

![Awesome ChatGPT 中文全指南](assets/social-preview.png)

**ChatGPT 用不好、跟不上新模型、找不到靠谱工具？这一份就够了。**

新手 30 分钟上手 · 可直接复制的 Prompt 模板 · 最新模型实战案例 · 编程智能体选型 · 每日更新不落伍

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/github/stars/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai919/Awesome-ChatGPT?style=flat-square)](https://github.com/ai919/Awesome-ChatGPT/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)

[🌐 AI 导航站 itis.chat](https://itis.chat) · [🗞️ 新闻动态](#️-openai--chatgpt-新闻动态) · [🧪 最新模型案例](#-chatgpt-最新模型实战案例) · [📖 Prompt 大全](#-prompt-与-context-engineering-实战大全) · [🔥 每日雷达](docs/radar.md) · [🇬🇧 English](README.en.md)

</div>

> **这份指南解决三个问题**：① 新手不知道从哪下手、怕踩假站代充的坑；② 老手跟不上 GPT-6.3 Astra、GPT-Live 这类新模型，不知道怎么用才不烧额度；③ 开发者与创作者在 Agents、MCP、编程智能体、生图视频里选型无从下手。每条标注核验日期，实测与未实测分开写，不堆无脑链接。
>
> 🆕 **最近更新（2027-01-02）**：社区投稿 8 件处置——收录 DinGo 助手（Issue #40）、TallyDiff Lite 对账技能（Issue #41）、轻画 AI 提示词库（Issue #42）、OrkasVideoStudio（PR #43）、AibotOps 社区版（Issue #45）、Verpeak Remote MCP（PR #47，价格按定价页修正），拒绝来啦API 与 Teapot Router 两个商业 API 中转（Issue #44/#46）；自动雷达新晋 mirabase（Agent 记忆/上下文，Apache-2.0）人工核验入候选。每日自动巡查官方动态、GitHub 热门与社区投稿，达标自动收录。
>
> ⭐ 如果这份指南帮你省了时间，点一颗 Star 就是最好的支持，也能让你在 GitHub 收藏里随时找回它。

## 📑 目录

**先用起来**
- [🧭 按你的问题找](#-按你的问题找30-秒定位) · [⭐ 先看这 10 条](#-先看这-10-条编辑精选) · [🚀 新手 30 分钟上手](#-新手-30-分钟上手) · [🧭 按场景找方案](#-按场景找方案决策表) · [📖 Prompt 实战大全](#-prompt-与-context-engineering-实战大全)

**跟上最新**
- [🔥 本周精选](#-本周精选2026-12-1812-19--12-23--12-25--12-26--12-30-增补) · [🗞️ OpenAI / ChatGPT 新闻动态](#️-openai--chatgpt-新闻动态) · [🧪 最新模型实战案例](#-chatgpt-最新模型实战案例) · [🔥 每日雷达精选与同类宝库](#-每日雷达精选与同类宝库)

**进阶与开发**
- [💻 编程智能体横向对比](#-编程智能体横向对比coding-agents) · [🧩 Agents / Skills / MCP](#-agents--skills--mcp-精选) · [🎨 AI 生图与视频](#-ai-生图与视频精选) · [🛠️ 官方开源与开发部署](#️-openai-官方开源与开发部署) · [🛠️ 客户端、网关与自托管](#️-客户端网关与自托管) · [🧩 浏览器插件与效率工具](#-浏览器插件与效率工具)

**其他**
- [🌐 OpenAI 官方入口与产品矩阵](#-openai-官方入口与产品矩阵) · [✨ ChatGPT 核心功能实战](#-chatgpt-核心功能实战) · [💰 AI 搞钱与羊毛](#-ai-搞钱与羊毛) · [📚 学习路径与经典论文](#-学习路径与经典论文) · [🤔 常见问题](#-常见问题faq) · [🤝 参与贡献](#-参与贡献)

## 🧭 按你的问题找（30 秒定位）

| 你现在的问题 | 直接看 |
| :--- | :--- |
| 🌱 刚注册，不知道订阅选哪档、模型怎么选、怕假站 | [新手 30 分钟上手](#-新手-30-分钟上手) |
| 💼 每天写周报、纪要、文案，想提速 | [按场景找方案](#-按场景找方案决策表) + [Prompt 大全](#-prompt-与-context-engineering-实战大全) |
| 🔭 新模型出了，不知道值不值得用、怎么用不烧额度 | [最新模型实战案例](#-chatgpt-最新模型实战案例) + [新闻动态](#️-openai--chatgpt-新闻动态) |
| 💻 写代码，想选编程 Agent 或接 OpenAI API | [编程智能体对比](#-编程智能体横向对比coding-agents) + [开发部署](#️-openai-官方开源与开发部署) |
| 🤖 想搭 Agent、接 MCP 工具、复用 Skills | [Agents / Skills / MCP 精选](#-agents--skills--mcp-精选) |
| 🎨 做自媒体配图、短视频 | [AI 生图与视频精选](#-ai-生图与视频精选)（先看 Sora 停用避坑） |
| 💰 想找免费额度、看真实搞钱案例 | [AI 搞钱与羊毛](#-ai-搞钱与羊毛) |
| 🛠️ 想自托管客户端、统一多模型网关 | [客户端、网关与自托管](#️-客户端网关与自托管) |

## ⭐ 先看这 10 条（编辑精选）

1. **只认官方入口** [chatgpt.com](https://chatgpt.com/)，低价代充/共享账号都有跑路与隐私风险——[避坑清单](#-新手-30-分钟上手)
2. **GPT-6.3 Astra 别用旧打法**：旧 AGENTS.md 规则会让它变谨慎，Persistent 没验收标准就是烧额度——[Codez 提示词全课程](https://x.com/0xCodez/status/2131667061084446925)
3. **生产环境省额度手册**：三档路由、272K 悬崖、video_read 看录屏——[Kira 实战长文](https://x.com/Kiiiiira777/status/2134635726532731090)
4. **GPT-Live-1.2 全双工视频语音**已成付费档默认语音模型，新增普通话声音——[新闻动态](#️-openai--chatgpt-新闻动态)
5. **GPT-Ada 暂时用不上**：Voyager 邀请制伙伴计划，普通订阅不含，别被「Ada 账号」骗——[官方公告](https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596)
6. ⚠️ **Sora 已停用**（网页/App 2026-04-26、API 2026-09-24），市面「Sora 免费生成」均非官方——[生图视频避坑](#-ai-生图与视频精选)
7. ⚠️ **自助微调已停用**，ft: 模型 2027-01-14 硬截止——[迁移提醒](docs/radar.md)
8. **编程 Agent 先用已有订阅**：有 ChatGPT 订阅先 Codex，有 Claude 订阅先 Claude Code，别重复付费——[横向对比](#-编程智能体横向对比coding-agents)
9. **会议纪要、去 AI 味、一稿多配**模板直接复制——[Prompt 大全](#-prompt-与-context-engineering-实战大全)
10. **免费额度与搞钱实证**每日更新、无实证不收——[AI薅羊毛日报](https://hao.itis.chat) · [搞钱项目实证库](https://money.itis.chat)

---

## 🔥 本周精选（2026-12-18，12-19 / 12-23 / 12-25 / 12-26 / 12-30 增补）

> 每周人工精选一期，旧期归档 [docs/radar.md](docs/radar.md)。

本期主题：官方新旗舰 + Agent 舰队——GPT-6.3 Astra 与 Skydive 先后发布，开源侧「多 Agent 编排」和「HTML 出视频」两个项目一周涨星最猛（星数 2026-12-18 核验，未实测）：

- ⭐️⭐️⭐️ **[GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)** `☁️ 官方` — 2026-12-11 发布的新旗舰：原生音视频理解、Persistent 长时推理模式，Plus/Pro/Business 用量为上一代 3 倍，API 价格不变（$8/$40 每百万 Token，以官网为准）
- ⭐️⭐️⭐️ **Skydive（ChatGPT Mac 版）** `☁️ 官方` — 2026-12-14 发布：实时看屏 + 语音指挥操作 Mac，Pro（欧英瑞除外）与 Business Premium 先行，与 ChatGPT/Codex 共用额度，见 [OpenAI 产品更新](https://openai.com/news/product-releases/)
- ⭐️⭐️⭐️ **[stablyai/orca](https://github.com/stablyai/orca)**（192,186 星，MIT）— 用你自己的 Codex/Claude Code 订阅跑一支 Agent 舰队：并行 worktree、手机遥控、Slack 派活，已收进 [编程智能体对比](docs/coding-agents.md)
- ⭐️⭐️ **[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)**（109,675 星，Apache-2.0）— HeyGen 开源 AI 视频编辑器：写 HTML 渲染 MP4，可让 Codex/Claude Code 改视频，已收进 [生图与视频精选](docs/image-video.md)
- ⭐️⭐️ **[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)**（26,355 星，MIT）— Skydive 的开源平替：语音+看屏操作 Mac，可接任意模型，12-15 建仓三天冲上自动雷达；新项目未实测，授权屏幕/辅助功能权限前先看其安全说明

- ⭐️⭐️⭐️ **[GPT-Live-1.2](https://openai.com/index/introducing-gpt-live-1-2/)** `☁️ 官方`（12-23 增补）— 2026-12-18 发布：全双工视频语音，ChatGPT 同时听、说、看（实时视频 + 屏幕共享），Plus/Pro/Business/Enterprise 默认语音模型，Free/Go 用 Quip 轻量版；新增普通话等 15 个声音，API 同步开放
- ⚠️ **自助微调停用（12-19 增补）** — 还在跑 ft: 模型的团队注意 2027-01-14 硬截止，盘点与迁移路径见 [每日雷达](docs/radar.md)
- ⭐️⭐️⭐️ **[ChatGPT / Codex 声音生成](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex)** `☁️ 官方`（12-25 增补）— 12-23/24 上线：用文字生成并分层叠加立体声音效、环境音、纯音乐与脚本语音，给视频/动画/游戏配声；所有付费档（Go 起）网页与桌面端可用，ChatGPT 需用 Work 高推理、Instant 不可用，API 暂未开放；不支持克隆声音、不支持编辑已有录音，输出带 SynthID 水印（2026-12-25 核验官方帮助中心，未实测）
- ⭐️⭐️ **[Animating worlds：GPT-Ada 做可编辑动画](https://openai.com/index/animating-worlds/)** `☁️ 官方`（12-25 增补）— 2026-12-23 官方研究预览：GPT-Ada 写代码调用专业 3D 工具做角色、环境、运镜与音效，每个元素可独立编辑复用；仍仅限 Voyager 邀请制企业/科研机构，普通订阅用不上，别信「Ada 账号」售卖
- ⭐️⭐️ **[NVIDIA/NOCA](https://github.com/NVIDIA/NOCA)**（12,387 星，Apache-2.0，2026-12-25 核验）— NVIDIA 开源的隔离式 computer-use Agent 实验工具：在独立目标机/VM 上跑桌面、浏览器与终端任务，沙箱、凭据分离与工具审批可审计；定位研究实验、未实测，适合想安全研究「AI 操作电脑」的人，日常办公先看 Skydive/Freefall 一类
- ⭐️⭐️⭐️ **[ChatGPT 与 Codex 共享额度池](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits)** `☁️ 官方`（12-26 增补）— 12 月起 Plus/Pro/Business 的用量额度在 ChatGPT 与 Codex 之间**共用一池、按 Token 计**：高推理/高级模型、Voice、生图都占额度，**Instant 文字聊天不限量、不占额度**（联网搜索、问附件、跑 Python 也算 Instant）；Plus 与 Business Standard 是「5 小时 + 每周」双限、Pro 与 Business Premium 只有每周限，额度在 设置 → Usage 查。实操含义：Codex 长任务烧掉的额度，ChatGPT Work 同样没得用，日常问答尽量切 Instant（2026-12-26 核验官方帮助中心）
- ⭐️⭐️ **[NVlabs/nanolize](https://github.com/NVlabs/nanolize)**（3,078 星，Apache-2.0，2026-12-26 核验）— NVIDIA 开源的「纳米化」工具集：nano-skill 教 Agent 一开始就写精简代码，nanolize 把存量仓库重写成精简版并冻结行为校验（作者自报 23 个仓库平均省 45%–59% Token，未独立复现），另有 Nano Code2Video 多 Agent 做 Blender 动画片；支持 Codex/Claude Code 等，未实测，先入候选观察
- ⭐️⭐️ **[Codex Cloud 浏览器预览 iPhone / iPad 应用](https://help.openai.com/en/articles/20001545-using-codex-cloud)** `☁️ 官方`（12-30 增补）— 12-28 宣布：有 Codex Cloud 权限的 Plus/Pro/Business 用户可在云任务里描述想做的 iOS 应用、直接在浏览器里试玩预览并指挥修改，无需先装 Xcode，手机上用同一账号打开私有链接也能试；预览不等于安装，真机安装仍需 Mac + Xcode 签名，Android / Apple Watch 预览暂不支持（2026-12-30 核验官方帮助中心，未实测）
- ⚠️ **Intel Mac 支持终止（12-25 增补）** — 2027-01-15 起 ChatGPT 桌面端、Codex CLI 与 IDE 扩展不再官方支持 Intel Mac（现有安装不远程禁用、网页版可用）；ChatGPT Classic 计划 2027-01-30 退役，见 [官方帮助中心](https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex)

上期（2026-12-16 编程智能体精选）与更早各期已归档至 [docs/radar.md](docs/radar.md)。

> 📌 **更新机制**：每日自动收集候选（GitHub AI 热门、X 实战热帖、OpenAI 官方动态），每周人工精选进雷达，每月大更新一期。条目标注核验日期，实测/未实测分开写。

---

## 🗞️ OpenAI / ChatGPT 新闻动态

> 每日维护巡查官方渠道更新本表，只收官方发布与重要政策变化，链官方出处、标注日期；传闻与二手转述不进本表（完整归档：[docs/news.md](docs/news.md)）。

| 日期 | 动态 | 一句话 | 出处 |
| :--- | :--- | :--- | :--- |
| 2026-12-28 | **Codex Cloud 预览 iPhone / iPad 应用** | Plus/Pro/Business 云任务里描述应用即可在浏览器试玩预览、无需 Xcode；预览不安装，真机安装仍需 Mac + Xcode，Android/Watch 不支持 | [官方帮助中心](https://help.openai.com/en/articles/20001545-using-codex-cloud) |
| 2026-12-26 核验 | **ChatGPT / Codex 共享额度池** | 12 月起 Plus/Pro/Business 两边共用一池、按 Token 计；Instant 文字聊天不限量不占额度，设置 → Usage 查剩余额度 | [官方帮助中心](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits) |
| 2026-12-24 | **ChatGPT / Codex 声音生成** | 文字生成立体声音效/环境音/纯音乐/脚本语音，付费档（Go 起）网页与桌面端，API 暂未开放，带 SynthID 水印 | [官方帮助中心](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) |
| 2026-12-23 | **Animating worlds（GPT-Ada）** | GPT-Ada 写代码操控 3D 工具做可逐项编辑的动画，Voyager 邀请制预览，普通订阅不含 | [官方发布](https://openai.com/index/animating-worlds/) |
| 2026-12-25 核验 | ⚠️ Intel Mac 支持终止 | 2027-01-15 起桌面端/Codex CLI/IDE 扩展不再官方支持 Intel Mac，Classic 2027-01-30 退役 | [官方帮助中心](https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex) |
| 2026-12-22 | ChatGPT for Financial Services | 面向金融服务行业的 ChatGPT 产品发布 | [OpenAI 产品更新](https://openai.com/news/product-releases/) |
| 2026-12-21 | **OpenAI Voyager + GPT-Ada** | 前沿模型伙伴计划：少数企业/科研机构邀请制提前用最强模型 GPT-Ada，普通订阅不含 | [官方公告](https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596) · [申请说明](https://help.openai.com/en/articles/20001760-requesting-access-to-voyager-for-your-organization) |
| 2026-12-21 | GPT-6.2 Cyber | 面向网络安全场景的模型发布 | [OpenAI 产品更新](https://openai.com/news/product-releases/) |
| 2026-12-18 | **GPT-Live-1.2** | 全双工视频语音：同时听、说、看，Plus/Pro/Business/Enterprise 默认语音模型，新增普通话等 15 个声音 | [官方发布](https://openai.com/index/introducing-gpt-live-1-2/) |
| 2026-12-15 | ⚠️ 自助微调停用 | 不能新建/重训微调，gpt-4o/4.1 系 ft: 模型 2027-01-14 随基础模型停用，替代 gpt-6-luna | [每日雷达](docs/radar.md) |
| 2026-12-14 | **Skydive（ChatGPT Mac 版）** | 实时看屏 + 语音指挥操作 Mac，Pro 与 Business Premium 先行，与 ChatGPT/Codex 共用额度 | [OpenAI 产品更新](https://openai.com/news/product-releases/) |
| 2026-12-11 | **GPT-6.3 Astra** | 新旗舰：原生音视频理解、Persistent 长时推理，Plus/Pro/Business 用量为上一代 3 倍，API $8/$40 每百万 Token | [官方发布](https://openai.com/index/introducing-gpt-6-3-astra/) |

官方动态源：[OpenAI News](https://openai.com/news/) · [产品更新](https://openai.com/news/product-releases/) · [开发者文档](https://platform.openai.com/docs) · [服务状态](https://status.openai.com/)

---

## 🧪 ChatGPT 最新模型实战案例

> 收集 GitHub、X 与社区对**最新模型**（当前：GPT-6.3 Astra / GPT-Live-1.2 / GPT-Ada）的使用教程与实战案例，精选不堆量：每条标注来源、日期与核验状态，未实测的明确写未实测；X 只摘录要点+原帖链接。完整归档与收录标准：[docs/model-cases.md](docs/model-cases.md)。欢迎 Issue 投稿你自己的实战案例（自荐请披露）。

### 🚀 GPT-6.3 Astra 实战（2026-12-11 发布）

- **[Codez：GPT-6.3 Astra 提示词全课程（X 长文）](https://x.com/0xCodez/status/2131667061084446925)** — 发布次日即爆：8977 赞、约 900 万浏览（2026-12-25 核验原帖）。核心观点：旧 AGENTS.md 的 400 行规则会让 6.3 变「谨慎」，Persistent 模式没有可量化验收标准就是烧额度；提示词要写「目标+验证」而不是步骤清单。
- **[Kira：生产环境跑 GPT-6.3 不烧额度的完整手册（X 长文）](https://x.com/Kiiiiira777/status/2134635726532731090)** — 2026-12-20 发布（2026-12-25 核验原帖）：三档模型路由（Terra/Sol/Astra）、272K 上下文悬崖、video_read 看录屏出规格、Persistent 防作弊验收、response.steer 实时纠偏，附真实成本拆解。中文译文：[yinguoju 译文版](https://x.yinguoju.com/articles/2134752652106055680/)。
- **[Code With Nishant：GPT-6.3 Astra 上手与众人实作汇总](https://codewithnishant.dev/free/gpt-6-3-astra-guide/)** — 英文图文教程（2026-12-25 核验可访问，未实测）：Work 模式选模型、视频附件上限、Persistent 开法，及发布头两天社区实作（3D 游戏等，作者已标注争议项）。
- **[7WEB：OpenAI 12 月新模型总整理（中文）](https://www.7web.com.tw/blog/openai-gpt-6-3-astra-gpt-live-1-2-skydive-guide)** — GPT-6.3 Astra / GPT-Live-1.2 / Skydive 三件套中文规格与实测亮点一次看懂（2026-12-25 核验可访问）。
- **[X 热点洞察：用 bug 录屏测原生视频理解](https://notes.leaf.pp.ua/claw_notes/x-insights/2026-12-12)** — 开发者实测案例摘录：12 秒录屏里错误提示只闪 400 毫秒，模型自主连续调四次视频读取、放大到 5.03–5.37 秒定位答对，约花 10 美分（第三方整理，未独立复现）。

### 🎙️ GPT-Live-1.2 实战（2026-12-18 发布）

- **[Project-N-E-K-O/N.E.K.O](https://github.com/Project-N-E-K-O/N.E.K.O)** `🔓 开源` — 3,372 星、Apache-2.0（2026-12-25 核验）：为 Live 类模型（GPT-Live / Gemini Live）打造的开源数字生命框架，想把全双工语音做成长期陪伴/桌宠的先看它。未实测。
- 中文实测看上方 7WEB 总整理中的 GPT-Live-1.2 部分（全双工视讯、普通话声音）。

### 🔭 GPT-Ada / Voyager 案例（2026-12-21 发布，邀请制）

- **[官方：用 GPT-Ada 两周做两款游戏](https://openai.com/index/next-generation-game-development/)** — 把电影 CRITTERZ 做成可玩 3D 世界、从零在 Unreal 里做 Bite Size Town，展示前沿模型生成可编辑 3D 世界的能力（官方案例）。
- **[爱范儿：GPT-Ada 与 Voyager 解读](https://www.ifanr.com/1703327)** — 中文解读：从零设计 RISC-V CPU（估算吞吐为参考设计 5 倍，官方数据转述）、OECI 指数对比、普通用户为何暂时用不上（2026-12-25 核验可访问）。

### 💻 Codex 与最新模型工作流（GitHub 精选）

- **[stormzhang/ai-coding-guide](https://github.com/stormzhang/ai-coding-guide)** `🔓 开源` — 2,148 星、MIT（2026-12-25 核验）：面向小白的 AI 编程 CLI 中文教程，Claude Code + Codex 共 92 篇精修；非 6.3 专属，适合先补 Codex 基础。未实测。
- **[Codex 实战教程（中文三卷）](https://bosenc96-max.github.io/bosen-morning-briefing/tutorial-codex.html)** — 入门跟做 / 派活进阶 / 全手册查阅，产品事实附官方来源（2026-12-19 核验可访问，未逐章实测）。
- **[jeinlee1991/chinese-llm-benchmark](https://github.com/jeinlee1991/chinese-llm-benchmark)** — 6,553 星（2026-12-25 核验，仓库未声明许可证）：中文大模型能力评测持续更新，已覆盖 374 个模型，选模型前可交叉参考；评测口径为作者自有体系，未独立复现。
- **[ReMynd 博客：2026 年 12 月新模型指南（英文）](https://remyndai.com/blog/new-openai-gpt-models-december-2026/)** — 社区作者整理 GPT-6.3 Astra 与 GPT-Ada 的规格、价格与可用范围对照（2026-12-25 核验可访问；作者曾向本仓自荐其产品，此处仅作资料引用）。

---

## 🚀 新手 30 分钟上手

> 价格与套餐权益变化频繁，本页只给选档原则，具体以官方页面为准（2026-12-14 核验入口）。

### 1. 只认官方入口（防假站）
- ChatGPT 主站：[chatgpt.com](https://chatgpt.com/)
- 开发者平台：[platform.openai.com](https://platform.openai.com/docs)
- 官方帮助：[help.openai.com](https://help.openai.com/)
- 服务状态：[status.openai.com](https://status.openai.com/)
- 任何要求你「充值解锁」「共享账号」「低价代充」的第三方站都有跑路与隐私风险，重要对话不要放进不明镜像站。

### 2. 订阅怎么选（原则版）
| 人群 | 建议 | 理由 |
| :--- | :--- | :--- |
| 偶尔问答、尝鲜 | 免费版先用 | 先确认它对你的真实任务有没有用，再付费 |
| 每天办公/写作/学习 | 付费个人版 | 高频使用时，额度与功能完整性直接决定体验 |
| 重度编程/研究、额度总不够 | 高阶版或 API 按量 | 先算清是「额度不够」还是「用法不对」，再升级 |
| 团队协作、数据合规 | 团队/企业版 | 权限、数据隔离与管理后台是个人版给不了的 |
| 开发者接产品 | API 按量付费 | 与订阅是两套账，API 在 platform.openai.com 单独开通与设预算上限 |

### 3. 模型怎么选
- 日常问答、润色、头脑风暴：通用对话模型即可，快且便宜。
- 复杂推理、数学、代码架构、长报告：推理模型，给清目标、约束与验收标准，不要手把手微操。
- 事实查询：开联网搜索或 Deep Research，并核对引用来源，不要只信模型记忆。
- 长文档：用 Projects 固定规范与参考文件，避免每次重讲背景。

### 4. 第一天就该学会的 5 个习惯
1. 一个主题开一个新对话，长期任务用 Projects 隔离上下文。
2. 提问带齐四件套：目标、受众、格式、字数/边界。
3. 参考资料用分隔符包起来，防止模型把资料当指令。
4. 要固定格式就给 1–3 个示例（Few-Shot），比形容词管用。
5. 重要结论二次核验：让模型给出处，自己点开看。

### 5. 常见避坑
- **幻觉**：模型会一本正经编造引用、法条、数据。事实类输出必须核源。
- **隐私**：不要把公司机密、个人证件、未公开代码整段贴进任何在线对话，包括官方站——先脱敏。
- **API Key**：只放环境变量或密钥管理服务，绝不写进前端代码或公开仓库；后台设月度预算上限与告警。
- **自动续费**：订阅后立刻确认续费规则与取消路径，别等扣费才想起。

> 完整版：[docs/getting-started.md](docs/getting-started.md)

---

## 🧭 按场景找方案（决策表）

> 每条标注核验日期；「实测」指维护者亲自用过，「未实测」为社区口碑收录，请自行判断。价格以各官网为准。

### 办公汇报
| 方案 | 适合谁 | 一句话结论 | 状态 |
| :--- | :--- | :--- | :--- |
| ChatGPT Projects + 固定模板 | 每周写周报/纪要的人 | 把规范与模板存进 Project，之后只丢素材 | 官方功能，2026-12-14 核验 |
| Canvas 局部润色 | 改长文档的人 | 选中段落改语气/篇幅，不用整段重贴 | 官方功能，2026-12-14 核验 |
| [沉浸式翻译](https://immersivetranslate.com/) | 读英文资料的人 | 网页/PDF 双语对照，可接 OpenAI API | 未实测，2026-12-14 核验链接 |

### 写作与自媒体
| 方案 | 适合谁 | 一句话结论 | 状态 |
| :--- | :--- | :--- | :--- |
| Deep Research 先调研再动笔 | 写行业/竞品长文的人 | 先审调研计划，再让它带引用出报告 | 官方功能，2026-12-14 核验 |
| [Prompt 实战大全](#-prompt-与-context-engineering-实战大全) 内容模板 | 选题/改写/一稿多配 | 去 AI 味改写与多平台文案模板可直接复制 | 本仓资产 |
| [f/prompts.chat](https://github.com/f/prompts.chat) | 找角色提示词的人 | 全球最大开源提示词库，先搜再改 | 2026-12-14 核验，180,014 星 |

### 编程开发
| 方案 | 适合谁 | 一句话结论 | 状态 |
| :--- | :--- | :--- | :--- |
| [Codex CLI](https://github.com/openai/codex) | 终端里改仓库的人 | OpenAI 官方开源编程 Agent，本地读写文件跑命令 | 官方开源，2026-12-14 核验 |
| [openai-python](https://github.com/openai/openai-python) | 接 API 的开发者 | 官方 SDK，Responses API 与结构化输出优先 | 官方开源，2026-12-14 核验 |
| [openai-agents-python](https://github.com/openai/openai-agents-python) | 做多 Agent 的开发者 | Handoffs/Guardrails/Tracing/MCP 一套齐 | 官方开源，2026-12-14 核验 |

### 科研与论文
| 方案 | 适合谁 | 一句话结论 | 状态 |
| :--- | :--- | :--- | :--- |
| [gpt_academic](https://github.com/binary-husky/gpt_academic) | 读论文/润色的人 | PDF/LaTeX 翻译与学术润色插件齐全 | 未实测，2026-12-14 核验链接 |
| Deep Research 文献综述 | 开题/综述阶段 | 带引用的结构化长报告，引用须逐条核 | 官方功能，2026-12-14 核验 |

### 自托管与团队
| 方案 | 适合谁 | 一句话结论 | 状态 |
| :--- | :--- | :--- | :--- |
| [Open WebUI](https://github.com/open-webui/open-webui) | 私有化部署团队 | 功能最全的自托管平台，RAG 与多用户权限 | 未实测，2026-12-14 核验链接 |
| [NextChat](https://github.com/ChatGPTNextWeb/NextChat) | 个人快速部署 | 一键 Vercel/Docker，轻量够用 | 未实测，2026-12-14 核验链接 |
| [LiteLLM](https://github.com/BerriAI/litellm) | 多模型统一接入 | 把各家模型封装成 OpenAI 格式的网关 | 未实测，2026-12-14 核验链接 |
| [One API](https://github.com/songquanpeng/one-api) | 团队分发额度 | Key 分发、额度与多渠道负载均衡 | 2026-12-14 核验，37,561 星 |
| [Alook](https://github.com/alookai/alook) | 多人团队与本地编程智能体协作 | Apache-2.0 开源团队聊天与多人工作空间（人类席位 $0、可自托管），把本地 Codex / Claude Code / OpenCode 接入共享频道协作，代码与订阅留在本机（[官网](https://alook.ai)）；社区投稿（PR #29，维护者已披露），未实测 | 2026-12-27 核验，1,706 星 |
| [unbottled.ai / next-vibe](https://github.com/techfreaque/next-vibe) | 自托管多模型聊天 | 可自托管的 AI 聊天应用与 TypeScript 框架：自托管时可经 Codex CLI 用自己的 ChatGPT 订阅，也可接 Ollama、vLLM 等 OpenAI 格式模型服务器；托管版为付费套餐（[官网](https://unbottled.ai)）。框架核心 GPL-3.0、其余 MIT；社区自荐（Issue #37，利益相关已披露），未实测部署 | 2027-01-01 核验，20 星 |

### 桌面客户端（BYOK）
| 方案 | 适合谁 | 一句话结论 | 状态 |
| :--- | :--- | :--- | :--- |
| [Cherry Studio](https://github.com/CherryHQ/cherry-studio) | 桌面重度用户 | 本地知识库、Prompt 管理与 MCP 支持 | 未实测，2026-12-14 核验链接 |
| [Chatbox](https://chatboxai.app/) | 跨平台开箱即用 | Win/Mac/Linux/移动端全覆盖 | 未实测，2026-12-14 核验链接 |

### 想搞钱 / 薅羊毛
- 免费额度与优惠信息：[AI薅羊毛日报 hao.itis.chat](https://hao.itis.chat)（维护者运营，每日更新）
- 变现案例实证库：[搞钱项目 money.itis.chat](https://money.itis.chat)（维护者运营，只收有真实证据的案例）
- 原则：收入数字必须标注来源与口径，无实证的不收录。

> 完整版：[docs/scenarios.md](docs/scenarios.md)

---

## ✍🏻 Prompt 与 Context Engineering 实战大全

本专题沉淀可直接复制使用的结构化 Prompt 模板与 Context Engineering（上下文工程）实践，覆盖 6 大高频场景。


### 1. 编程开发与代码审查

#### 1.1 精准定位 Bug（附上下文）
```text
我在调试一个 {语言/框架} 问题，请帮我定位根因并给出最小修改方案。

<error_log>
{粘贴完整报错堆栈}
</error_log>

<relevant_code>
{粘贴报错附近 30~80 行相关代码}
</relevant_code>

要求：
1. 先分析根本原因，不要急于重写整段代码
2. 给出修改后的精确代码片段（diff 形式更佳）
3. 说明需要补充的单元测试用例
```

#### 1.2 代码安全与架构审查
```text
请以资深工程师视角审查以下模块，重点检查：
1. 并发竞态、资源泄漏或空指针边界条件
2. 注入/越权/敏感信息泄露等安全隐患
3. 性能瓶颈（如 N+1 查询、不必要的内存拷贝）

输出格式：按【高/中/低】风险分级列出，每条包含「问题位置」「触发条件」「修复建议」。
```


### 2. 科研学术与论文精读

#### 2.1 三段式论文速读
```text
请阅读以下论文全文或摘要，按固定结构输出中文精读笔记：
1. **核心问题与创新点**：这篇论文解决了什么痛点？与已有方法相比核心差异是什么？
2. **方法论拆解**：用通俗语言 + 关键公式/流程描述核心架构。
3. **实验结论与局限性**：主要数据集表现如何？作者未解决或未验证的盲区是什么？
```

#### 2.2 英文学术润色（保留原意）
```text
请将以下中文/中式英文段落润色为符合顶会（如 NeurIPS / ICML / ACL）表达习惯的学术英文：
- 保持所有技术术语与实验数据准确不变
- 句式简洁客观，避免过度华丽的修饰词
- 在文末用中文简述你做了哪 3 处关键表达优化
```


### 3. 内容写作与结构化改写

#### 3.1 去“AI 味”自然改写
```text
请将 <draft> 中的初稿改写为自然、真诚、像人类专家撰写的中文技术文章：
- 删除“总而言之”“不言而喻”“值得注意的是”“赋能”“抓手”等空洞套话
- 长句拆短句，多用具体动词和真实案例
- 保留原文全部事实与核心观点，不要凭空捏造数据

<draft>
{粘贴初稿}
</draft>
```

#### 3.2 多平台内容一稿多配
```text
基于以下核心素材，分别生成 3 个版本的文案：
1. 技术博客导语（150 字以内，理性专业，点明痛点与收益）
2. 社交媒体短帖（100 字以内，直击反常识或核心干货，适合快速转发）
3. 5 个高点击率但不做标题党的备选标题
```


### 4. 数据分析与 Excel / SQL

#### 4.1 自然语言转 SQL
```text
请根据以下表结构编写兼容 {MySQL 8.0 / PostgreSQL} 的查询语句：

<schema>
{粘贴 CREATE TABLE 语句或字段说明}
</schema>

需求：{用自然语言描述统计口径、时间范围、分组与排序要求}
要求：注意 NULL 值处理与索引友好性，并在 SQL 后附一行解释关键 JOIN/聚合逻辑。
```

#### 4.2 Excel 公式与数据清洗方案
```text
我有一份表格：A 列为日期（格式不统一），B 列为产品名，C 列为含单位的金额文本（如 "¥1,280.50"）。
请给我可直接粘贴使用的 Excel 公式（兼容 Excel 365 / WPS），实现：
1. 提取纯数字金额
2. 按月统计各产品的销售总额与环比增长率
```


### 5. 英语学习与口语陪练

#### 5.1 沉浸式外企技术面试 / 日常口语教练
```text
接下来请扮演我的英语口语教练，我们围绕「{日常场景 / 技术架构讨论 / 商务邮件沟通}」进行全英文对话：
- 每次回复控制在 2~3 句自然地道的美式表达
- 在我回复后，先用中文简短纠正我表达中最不地道的 1~2 处语法或用词，给出更自然的替代表达，然后再继续对话
```


### 6. 职场办公与汇报总结

#### 6.1 会议纪要转行动清单
```text
请将以下零散的会议记录整理为标准纪要：
1. **核心决议**（不超过 5 条）
2. **行动项表格**：包含「任务内容 | 负责人 | 截止时间 | 依赖风险」（未提及的填“待确认”）
3. **待解决悬而未决的问题**
```


### 7. 推理模型提示原则与 System Prompt 模板

#### 7.1 推理模型 vs 通用对话模型
- **推理模型**：擅长多步逻辑规划、复杂算法、数学推导与代码架构决策。提示词应**极简、明确目标、给足约束和边界条件**，不要手把手教它“第一步先思考 X，第二步再思考 Y”。
- **通用对话模型**：适合润色、头脑风暴、风格模仿、快速问答。可以通过 **Few-Shot 示例**和**分步引导**来提升稳定性。

#### 7.2 通用项目规范模板（`Projects` 指令 / `AGENTS.md` 思路）
```markdown
# 角色与目标
你正在协助维护 {项目名称}，技术栈为 {技术栈}。

# 硬性约束
- 修改代码前先确认影响范围，严禁破坏现有对外接口
- 所有新增函数必须包含类型标注与简明注释
- 不确定的库版本或 API 行为必须明确说明，严禁臆测编造

# 输出偏好
- 先给结论或修改方案，再展开解释
- 代码片段只展示变更部分及必要上下文
```

> 完整版：[docs/prompts.md](docs/prompts.md)

---

## 💻 编程智能体横向对比（Coding Agents）

> 星数与维护状态为 2026-12-16 核验；本页为选型参考，未逐一实测，价格与额度以各官网为准。

编程智能体分三类：**终端型**（在命令行里读写仓库、跑命令）、**IDE 型**（住在编辑器里）、**平台型**（云端/自托管的自治开发环境）。选型先看三件事：你已有的订阅/API Key 能不能复用、要不要多模型切换、代码能不能出本机。

### ⌨️ 终端型（CLI）

| 项目 | 星数（2026-12-16） | 定位与适合谁 |
| :--- | ---: | :--- |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 233,372 | 开源终端编程 Agent，多模型接入；想自由换模型、不用绑定单一厂商的先看它 |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 159,402 | Anthropic 官方终端 Agent，理解整个代码库、多文件改动与跑命令；已有 Claude 订阅的人顺手 |
| [openai/codex](https://github.com/openai/codex) | 138,679 | OpenAI 官方终端 Agent，本地仓库读写与排查 Bug；ChatGPT 订阅用户优先试（`npm install -g @openai/codex`） |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 110,012 | Google 官方开源终端 Agent；Gemini 生态与免费额度用户 |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | 50,479 | 老牌终端结对编程，Git 集成好；注意 2026-05 后未见新提交，维护放缓，新项目慎选 |
| [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) | 31,402 | 通义千问官方终端 Agent，中文场景友好 |

### 🧑‍💻 IDE 型（编辑器内）

| 项目 | 星数（2026-12-16） | 定位与适合谁 |
| :--- | ---: | :--- |
| [cline/cline](https://github.com/cline/cline) | 72,196 | 开源自治编程 Agent，IDE 扩展 + CLI + SDK，自带 API Key 按量付费，模型可换 |
| [continuedev/continue](https://github.com/continuedev/continue) | 36,691 | 开源编程 Agent，可自托管、接本地模型，适合代码不出内网的团队 |
| [RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code) | 24,215 | 编辑器内多角色 Agent 团队；注意 2026-05 后未见新提交，维护放缓 |
| [Cursor](https://cursor.com) | 闭源产品 | AI 原生编辑器，补全与 Agent 一体；订阅制，以官网为准 |
| [Windsurf](https://windsurf.com) | 闭源产品 | AI 原生编辑器，主打流程式协作；订阅制，以官网为准 |

### ☁️ 平台型（自治开发环境）

- **[OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)** `🔓 开源` — 95,625 星（2026-12-16 核验）。AI 驱动开发平台，可自托管，让 Agent 在隔离环境里自主改代码、跑测试；适合想把整活外包给 Agent 又要可控的团队。

### 🐋 编排层（多 Agent 舰队，2026-12-18 新增）

- **[stablyai/orca](https://github.com/stablyai/orca)** `🔓 开源` — 192,186 星（2026-12-18 核验），MIT。不是又一个编程 Agent，而是坐在 Codex / Claude Code 等终端 Agent 之上的编排层：用你自己的订阅并行跑多个 Agent，各自独立 worktree，桌面/手机/远程三端遥控，可从 Slack/Linear/GitHub 派活并回收 PR；适合已经重度用终端 Agent、想把单兵变舰队的人。未实测，接入前先看其权限与遥测说明。

### 🌱 社区新项目观察（星数低、未实测）

- **[Piⁿ（Pi-n）](https://github.com/zhexusun10/Pi-n)** `🔓 开源` — 3 星（2026-12-20 核验），MIT，社区自荐（Issue #19，利益相关已披露）。基于 Pi 的本地优先桌面编程工作台（macOS/Windows 原生，Linux 浏览器包），Direct 单 agent / Compile 多 agent 编排，模型服务需自行连接（支持 Codex OAuth 登录）。作者自测同一仓库首轮 `Hi` 上下文 Piⁿ Direct 1.17k vs Codex 18k tokens——**作者自测、未经独立复现**，不能据此推算完整任务费用；项目极新，先观察维护持续性。

### 怎么选（一句话版）

- 已有 ChatGPT 订阅 → 先 [Codex](https://github.com/openai/codex)；已有 Claude 订阅 → 先 [Claude Code](https://github.com/anthropics/claude-code)，别重复付费。
- 想多模型自由切换、按 API 量付费 → [opencode](https://github.com/anomalyco/opencode)（终端）或 [Cline](https://github.com/cline/cline)（编辑器）。
- 代码不能出内网 → [Continue](https://github.com/continuedev/continue) / [OpenHands](https://github.com/OpenHands/OpenHands) 自托管 + 本地模型。
- 不想折腾配置、要开箱即用 → [Cursor](https://cursor.com) / [Windsurf](https://windsurf.com) 这类 AI 编辑器。
- 避坑：星数高不等于还在维护，先看最近提交日期（如上表 Aider、Roo Code 已放缓）；来路不明的「免费无限版」多为共享账号池，代码与隐私风险自担，不推荐。

> 完整版：[docs/coding-agents.md](docs/coding-agents.md)

---

## 🧩 Agents / Skills / MCP 精选

> 一句话选型：想快速搭多智能体先看 OpenAI Agents SDK；要长流程/可恢复状态看 LangGraph；要给助手接工具看 MCP；要复用现成技能看 Agent Skills。星数为 2026-12-15 核验，实测与未实测分开标注。

### 先分清四个概念

| 概念 | 解决什么 | 典型入口 |
| :--- | :--- | :--- |
| **Agent 框架** | 让模型自己规划、调工具、多步执行 | OpenAI Agents SDK、LangGraph |
| **MCP** | 给 AI 助手接外部工具/数据的标准协议 | modelcontextprotocol/servers |
| **Skills** | 把可复用的做事方法打包成技能文件 | anthropics/skills |
| **编程智能体** | 在终端/IDE 里读写仓库、跑命令改代码 | openai/codex |

### 🤖 Agent 框架精选（未实测，星数 2026-12-15 核验）

- **[openai/openai-agents-python](https://github.com/openai/openai-agents-python)** `🔓 开源` — 31,250 星。OpenAI 官方轻量多智能体框架：Handoffs、Guardrails、Tracing、MCP，ChatGPT 生态用户首选起点。
- **[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)** `🔓 开源` — 46,329 星。图式编排、状态可恢复，适合长流程与需要人工介入的生产级 Agent。
- **[microsoft/autogen](https://github.com/microsoft/autogen)** `🔓 开源` — 62,002 星。微软多智能体编程框架，适合研究多 Agent 协作与对话式编排。
- **[crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)** `🔓 开源` — 61,881 星。角色扮演式多 Agent 协作，上手快，适合内容/调研类流水线原型。

### 🔌 MCP 精选（未实测，星数 2026-12-15 核验）

- **[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)** `🔓 开源` — 92,875 星。MCP 官方参考服务器合集，先从这里挑文件、Git、数据库等现成 Server。
- **[punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)** `🔓 开源` — 99,184 星。社区 MCP Server 大全，找小众工具先搜这里，再核维护状态与权限范围。

> ⚠️ 安全提醒：MCP Server 能读写你的文件/账号，安装前看源码与权限，密钥只放本地环境变量，不要把生产密钥交给来路不明的 Server。

### 🛠️ Skills 与编程智能体（未实测，星数 2026-12-15 核验）

- **[anthropics/skills](https://github.com/anthropics/skills)** `🔓 开源` — 208,133 星。Agent Skills 公开仓库，学技能文件怎么写、怎么复用先看它。
- **[openai/codex](https://github.com/openai/codex)** `🔓 开源` — 138,510 星。OpenAI 官方终端编程 Agent，本地仓库读写、跑命令、排查 Bug。
- **[gnawbit/tabretake](https://github.com/gnawbit/tabretake)** `🔓 开源` `Codex Skill` — 195 星、MIT（2026-12-31 核验，作者自荐 Issue #34 已披露）：把 Web 应用操作录一次，页面改版后让 Codex 复用仓库里的步骤、用本地 CLI 重拍 README 动图（也可出 9:16 视频），再对照关键帧与运行报告检查；[2048 示例](https://gnawbit.github.io/tabretake/retake-readme-gif/)可对比两次录制。未实测重拍流程

### 📚 行业实战（社区贡献，已核验站点可访问）

- **[律师 AI 实务手册](https://lttxzmj.github.io/lawpulse-site/blog/index.html)** `🆓 免费` — 9 篇按「认知→上手→实务→风控→进阶」编排：合同审查工作流、AI 编造法条三步核查、提示词模板、给律师的 MCP 入门。维护团队法脉 LawPulse 自荐并已披露利益相关（PR #14），2026-12-15 核验站点可访问，未实测其付费产品。

- **[给网页 AI 的直接工具 SOP](https://github.com/Anagnoraxis/mcpx-web-local-guide/blob/main/prompts/direct-tools-sop.zh.md)** `🆓 免费` — 作者 Anagnoraxis 自荐并已披露利益相关（Issue #16）：ChatGPT 经 MCPX 连接本人 Windows 后，用单文件 marker 练习「先读版本、冲突停写、回读核对」的验收流程，模板 MIT。2026-12-16 核验链接可访问，未实测全流程；提示词本身不能授予权限，需先备好账号与本地连接器。

- **[Health Vietnam](https://github.com/healthvietnam/healthvietnam.com)** `🆓 免费` `MCP` — 作者自荐并已披露利益相关（Issue #17）：免鉴权 Remote MCP（`https://healthvietnam.com/mcp`）与 5 个可安装 `SKILL.md` 临床/检验/营养技能包，配套多语言医学科普目录与临床计算器（BMI/TDEE 用 WHO 亚太标准、eGFR 用 CKD-EPI 2021）。仓库 2 星、CC BY 4.0，2026-12-17 核验站点可访问，未实测 MCP 调用；内容仅供健康科普与信息查询，不替代医疗诊断或处方。

- **[Offhand AI](https://offhandapp.com/mcp)** `MCP` — Offhand AI 团队自荐并已披露利益相关（PR #24）：免费 Remote MCP 团队协作平台，可在 ChatGPT、Claude、Codex、Gemini、Muse 之间交接任务，支持状态跟踪、交付物回传与文件附件；官方说明为三件套任务工具（list_todos / add_task / update_task）加 OAuth 授权。2026-12-23 核验页面可访问，未实测交接流程；接入前先确认每个智能体的授权范围，断开即撤销访问。

- **[Sofia MCP](https://docs.sofia-post.com/en/developers/mcp-clients)** `MCP` — 产品方自荐并已披露利益相关（Issue #30）：托管式 Remote MCP（`https://mcp.sofia-post.com`，OAuth 授权），支持 MCP 的 ChatGPT 等客户端可查询已连接社交账号、为确认过的文案排期发布并看表现；公开配置仓 [badjilounes/sofia-mcp](https://github.com/badjilounes/sofia-mcp) 仅含注册清单与客户端配置（0 星，MIT 只覆盖仓内文件，托管服务受其条款约束）。2026-12-28 核验文档/定价/配置仓可访问，未实测发布流程；投稿方称免费版每平台每月 4 条（以[定价页](https://www.sofia-post.com/en/pricing)为准），大陆可用性未验证。授权前核对权限范围，发布/删除类操作先人工确认。

- **[WareRushAI](https://warerushai.com)** `MCP` — WareRushAI 团队自荐并已披露利益相关（PR #38）：面向多平台跨境电商卖家的库存、订单与履约中台，提供 Remote MCP 接入，支持 ChatGPT/Claude 等客户端查询库存、同步多市场订单与生成快递面单。2027-01-01 核验官网可访问，未实测 MCP 调用；商业托管服务、需注册企业账号使用，套餐与功能以官网为准（原 PR 的「0% GMV 抽成」说法未在官网核到、未予收录，链接已改指官网首页而非竞品对比页）。授权前核对权限范围，涉及订单/面单的操作先人工确认。

- **[Verpeak](https://verpeak.com/mcp)** `MCP` — Verpeak 团队自荐并已披露利益相关（PR #47）：面向品牌、电商与代理商的 AI 搜索可见度（GEO/AEO）平台，提供 Remote MCP（`https://verpeak.com/api/mcp`），可在 ChatGPT/Claude 等客户端里检测 AI 爬虫的 robots.txt 放行状态、验证 `/llms.txt` 与 `/pricing.md`、查询跨引擎引用表现，另有免费在线检测工具 [AI Bots Checker](https://verpeak.com/tools/ai-bots-checker)。2027-01-02 核验 MCP 页/定价页/检测工具可访问，未实测 MCP 调用；有免费档，付费 Starter 年付 $82/月（原 PR 的「$79/月」未在定价页核到、已按定价页修正），以[官网定价页](https://verpeak.com/pricing)为准

### 选型避坑

1. 先用单 Agent + 工具跑通，再上多 Agent；多 Agent 的调试成本通常被低估。
2. 框架星数高不等于适合你：看最近提交、Issue 响应与文档是否跟得上模型迭代。
3. 涉及账号/文件权限的 MCP 与 Skills，先在沙箱/测试目录试，别直接给生产环境。

> 完整版：[docs/agents-mcp.md](docs/agents-mcp.md)

---

## 🎨 AI 生图与视频精选

> 一句话选型：只想在 ChatGPT 里出图，先用官方图像生成；要本地可控工作流选 ComfyUI；新手本地出图选 Fooocus；视频别再找 Sora（已停用，见下方避坑），开源先看 Wan2.2。星数为 2026-12-17 核验（约数），未实测的明确标注。

### ⚠️ 先说避坑：Sora 已停用

- 据 OpenAI 帮助中心停用说明（2026-12-17 复核）：**Sora 网页与 App 已于 2026-04-26 停用，Sora API 已于 2026-09-24 停用**，OpenAI 未给出同类替代产品；旧作品导出入口为官方 `sora.chatgpt.com/sunset`，最终导出窗口过后数据将被永久删除。
- 因此现在任何自称「Sora 免费生成 / Sora Pro 账号 / Sora 邀请码」的网站与卖家都不是官方产品，不要付款、不要交账号密码。官方入口只认 [help.openai.com](https://help.openai.com/) 的停用说明。

### 🖼️ 官方图像生成（ChatGPT 用户优先）

- **[ChatGPT 图像生成](https://chatgpt.com/)** `☁️ 官方` — 对话式生图与局部修图，Plus/Pro 等订阅内使用；适合自媒体配图、海报草稿、产品图改版，先在对话里把构图与文字说清再出图。
- **[OpenAI 图像生成 API 文档](https://platform.openai.com/docs/guides/image-generation)** `☁️ 官方` `🔌 API` — 开发者接入图像生成/编辑的官方指南，价格与模型以官网为准（2026-12-17 核验链接可访问）。

### 🔓 开源生图工具（本地可控，未实测）

- **[Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)** `🔓 开源` `💻 本地` — 约 152k 星。节点式工作流，控制力最强、生态插件最多，适合愿意搭流程的进阶用户与批量生产。
- **[AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)** `🔓 开源` `💻 本地` — 约 165k 星。经典 WebUI，教程与扩展存量最大；新项目可先对比 ComfyUI 的维护活跃度再选。
- **[lllyasviel/Fooocus](https://github.com/lllyasviel/Fooocus)** `🔓 开源` `💻 本地` — 约 54k 星。主打「少调参、出好图」，本地新手上手最快。
- **[invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI)** `🔓 开源` `💻 本地` — 约 29k 星。面向创作者的本地生图界面，画布式编辑体验较完整。
- **[huggingface/diffusers](https://github.com/huggingface/diffusers)** `🔓 开源` `🔌 API` — 约 35k 星。开发者用 Python 调扩散模型的标准库，做产品集成从这里起步。

### 🎬 开源视频生成（未实测）

- **[Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2)** `🔓 开源` `💻 本地` — 约 20k 星。阿里通义万相开源视频模型，文生视频/图生视频，本地部署对显存要求高，先看仓库硬件说明。
- **[Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)** `🔓 开源` `💻 本地` — 约 13k 星。腾讯混元开源视频模型，适合研究与二次开发。
- **[Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video)** `🔓 开源` `💻 本地` — 约 12k 星。主打生成速度的开源视频模型，适合快速出草稿再精修。

### 🎞️ Agent 驱动的视频编辑（HTML 出片，未实测）

- **[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)** `🔓 开源` — 109,675 星（2026-12-18 核验），Apache-2.0。HeyGen 开源 AI 视频编辑器：写 HTML/CSS/JS 渲染确定性 MP4，可用自己的素材改片，也可让 Codex / Claude Code 通过 Skills 驱动出片；与 Wan2.2 一类「模型生成画面」不同，它是「代码排版出片」，适合口播字幕、产品演示、数据动画等可模板化视频。云端 Studio 有免费档（以官网为准）。

### 选型避坑

1. 先分清需求：偶尔配图用 ChatGPT 官方生图就够，别一上来装本地全家桶；要批量、可控、离线才上 ComfyUI 一类。
2. 本地生图/视频先看显存：视频模型普遍吃显存，跑不动时优先云端服务或更小的模型档位，别盲目下载几十 GB 权重。
3. 模型权重只从官方仓库/Hugging Face 官方页下载，来路不明的「整合包」有捆绑与后门风险。
4. 商用前核许可证：开源工具与模型权重许可证不同，逐个看仓库 LICENSE，别默认可商用。

### 🧾 社区实操教程（未实测）

- **[品牌 AI Studio 海报工作流（中文实操）](https://github.com/AceDataCloud/Docs/blob/main/zh-Hans/use-cases/branded-ai-studio-poster-workflow.mdx)** `🔌 API` — 社区自荐（Issue #21，Ace Data Cloud 团队已披露）：把 GPT Image 编辑接口做成可交付海报服务的中文教程，含菜单海报验收与试用流程（示例为教学虚构）；配套[图像编辑接口及参数](https://github.com/AceDataCloud/Docs/blob/main/zh-Hans/guides/openai/openai_images_edits.mdx)。2026-12-21 核验两链接可访问，未实测其接口与计费；接入第三方网关前先核上游条款与数据去向。
- **[Image Prompt Generator](https://image-prompt-generator.com/)** — 社区自荐（Issue #7，已披露）：免费多模型图像提示词生成器与提示词库（2026-12-15 核验站点可访问，未实测）。

> 完整版：[docs/image-video.md](docs/image-video.md)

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

## 🛠️ OpenAI 官方开源与开发部署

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


### 快速上手代码

```bash
pip install -U openai openai-agents   # 官方 SDK + Agents SDK
npm install -g @openai/codex          # Codex CLI
export OPENAI_API_KEY="sk-..."        # 只放环境变量，绝不写进代码或公开仓库
```

```python
from openai import OpenAI
client = OpenAI()
resp = client.responses.create(model="gpt-5-mini", input="用三句话解释什么是 Context Engineering。")
print(resp.output_text)   # 模型名按账号实际可用替换
```

### 开发避坑与成本控制

1. **保护 API Key**：只用 `.env` 或密钥管理服务，不硬编码、不进前端、不提交公开仓库。
2. **结构化输出替代正则解析**：要稳定 JSON 就用官方 Structured Outputs，少为解析失败重试烧 Token。
3. **预算上限与告警**：在 [platform.openai.com](https://platform.openai.com/) 设 Monthly Budget Limit 与 Alert，防脚本死循环高额账单。
4. **Prompt Caching + 分档模型**：固定前缀走缓存降本，简单抽取/分类用 mini/nano 档。
5. ⚠️ **自助微调已停用**（2026-12-15 起）：ft: 模型 2027-01-14 截止，迁移见 [每日雷达](docs/radar.md)。

完整部署指南（Agents SDK 示例、Docker 自托管）：[docs/openai-dev-and-deploy.md](docs/openai-dev-and-deploy.md)。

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
- **[硅基流动 SiliconFlow](https://cloud.siliconflow.cn)** `🔌 API` — 国内 OpenAI 兼容模型 API 平台（`https://api.siliconflow.cn/v1`），可接入 Cherry Studio 等各类 ChatGPT 客户端（2026-12-29 核验官网可访问，社区投稿 Issue #32 已披露 AFF 关系、本仓只收官网中性链接，未实测；价格与活动以官网为准）
- **[AibotOps 社区版](https://github.com/whatmryang/AibotOps-Community)** `🔓 开源` `☁️ 自托管` — 晋元网络团队自荐已披露（Issue #45）：Docker 自托管的 Linux 主机运维控制台（监控告警/SSH 网页终端/WAF），AI 控制台可接自备 OpenAI 兼容接口或内网 Ollama/vLLM 解读主机指标，排查处置仍由值班人员决定（0 星、Apache-2.0，2027-01-02 核验，未实测；社区版最多纳管 30 个资产、专业/企业版为闭源商业授权，管理端口勿直接暴露公网）

## 🧩 浏览器插件与效率工具

| 工具 | 地址 | 核心功能 |
| :--- | :--- | :--- |
| **沉浸式翻译** | [immersivetranslate.com](https://immersivetranslate.com/) | 网页/PDF/字幕双语翻译，可接 OpenAI API |
| **OpenAI Translator** | [github.com/openai-translator/openai-translator](https://github.com/openai-translator/openai-translator) | 划词翻译、润色与总结 |
| **ChatGPT Exporter** | [github.com/pionxzh/chatgpt-exporter](https://github.com/pionxzh/chatgpt-exporter) | 对话导出 Markdown/JSON/HTML |
| **ChatGPT for Google** | [github.com/wong2/chatgpt-google-extension](https://github.com/wong2/chatgpt-google-extension) | 搜索结果页旁展示 ChatGPT 回答（12,989 星，2026-12-14 核验） |
| **ChatHub** | [github.com/chathub-dev/chathub](https://github.com/chathub-dev/chathub) | 侧边栏唤起与对比回答（10,665 星，2026-12-14 核验） |
| **ReMynd** | [remyndai.com](https://remyndai.com) | macOS 本地照相记忆桌面应用：捕获活动窗口+本地语音转录，供 Codex 等 MCP Agent 调用（社区自荐已披露，2026-12-21 核验站点可访问，未实测；涉及屏幕捕获，启用前先看其隐私说明） |
| **Codex Reset Tracker** | [codex-reset.opentunnel.asia](https://codex-reset.opentunnel.asia/) | 非官方社区额度重置追踪站：追溯 Codex 全局重置公告、区分已确认/待确认/额外额度，支持 RSS、CSV 导出与免费只读 API，另含 Claude Code / Antigravity 追踪（社区自荐 Issue #33 已披露、MIT 开源仓 0 星，2026-12-30 核验站点可访问，未实测 API；个人剩余额度以 ChatGPT 设置 → Usage 为准） |
| **CleanPrint** | [github.com/963239327/cleanprint-ai-chat-to-pdf](https://github.com/963239327/cleanprint-ai-chat-to-pdf) | 把 ChatGPT 对话存成可打印的 PDF / Word：长代码自动换行、公式正常显示、去掉侧栏与深色底，与 ChatGPT Exporter（Markdown/JSON/HTML）侧重不同（开发者自荐 Issue #35 已披露、MIT 开源仓 0 星，2026-12-31 核验 [Firefox](https://addons.mozilla.org/zh-CN/firefox/addon/cleanprint-ai-chat-to-pdf/) / [Edge](https://microsoftedge.microsoft.com/addons/detail/niahhcohdbfbndndfabaffkojngfldag) 商店页可访问，未实测导出；作者称单篇免费不限次、Pro 多篇合并 $5.99 一次买断、本地处理不上传，Word 导出目前仅 Firefox 版，长对话需先滚动加载，以商店页为准） |
| **58q8 山羊胡导航** | [58q8.com/scenes](https://58q8.com/scenes) | AI 工具选型与工作流导航：24 个场景包按任务步骤串工具链（做 PPT、短视频、搭智能体等），另有国内可用核验页；站方自荐已披露（Issue #39），2027-01-01 核验场景包页可访问，首页站点数为站方自述、未独立核验，未实测其选型质量 |

## 🔥 每日雷达精选与同类宝库

每日自动收集候选、每周人工精选，完整归档与自动雷达全表见 [docs/radar.md](docs/radar.md)。下面是首页直达的精华：

### 同类宝库（能当第二入口的清单，2026-12-14 核验）

| 项目 | 星数 | 一句话结论 |
| :--- | ---: | :--- |
| [f/prompts.chat](https://github.com/f/prompts.chat) | 180,014 | 全球最大开源提示词库，可在线搜索与自托管 |
| [EmbraceAGI/awesome-chatgpt-zh](https://github.com/EmbraceAGI/awesome-chatgpt-zh) | 11,938 | 中文 ChatGPT 指南标杆，含每日热门与网站版搜索 |
| [ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts) | 9,458 | LLM 与 Agent 的提示词/框架/论文精选，工程味浓 |
| [humanloop/awesome-chatgpt](https://github.com/humanloop/awesome-chatgpt) | 8,199 | 英文经典资源列表，工具与论文覆盖全 |
| [sindresorhus/awesome-chatgpt](https://github.com/sindresorhus/awesome-chatgpt) | 6,535 | Awesome 系列作者维护，条目克制、质量门槛高 |
| [langgptai/wonderful-prompts](https://github.com/langgptai/wonderful-prompts) | 6,397 | 中文 Prompt 精选，场景化模板多 |
| [dontriskit/awesome-ai-system-prompts](https://github.com/dontriskit/awesome-ai-system-prompts) | 6,333 | 主流 AI 工具系统提示词合集，Agent 开发者参考 |
| [dalinvip/Awesome-ChatGPT](https://github.com/dalinvip/Awesome-ChatGPT) | 4,211 | 中文资料汇总，持续更新，适合查漏补缺 |

> ⚠️ [LiLittleCat/awesome-free-chatgpt](https://github.com/LiLittleCat/awesome-free-chatgpt)（21,429 星）是免费镜像站列表，时效与隐私风险高，只作了解，不推荐把重要对话放进不明镜像站。

### 自动雷达新晋 Top 5（2026-12-24 自动抓取，星数当日口径，未人工实测）

| 项目 | 星数 | 一句话 |
| :--- | ---: | :--- |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 42,055 | Skydive 开源平替：语音+看屏操作 Mac，可接任意模型 |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 37,113 | 1.2 MB 纯 Rust 3D 建模引擎，专为 AI Agent 设计 |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | 11,586 | 向数据经纪商批量发送退出/删除请求的开源脚本 |
| [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 9,220 | 港大「玩游戏学任何东西」Agent 学习框架 |
| [saadkamal/opensky](https://github.com/saadkamal/opensky) | 7,958 | 三平台 Skydive 开源平替（Mac/Windows/Linux） |

> 授权屏幕录制/辅助功能权限类工具（freefall、opensky 等）启用前先读其安全说明。自动雷达全表与每日人工候选：[docs/radar.md](docs/radar.md)。

---

## 💰 AI 搞钱与羊毛

- **[AI薅羊毛日报 hao.itis.chat](https://hao.itis.chat)** — 免费额度、会员白嫖、免费 Token，每日更新（维护者运营）
- **[搞钱项目实证库 money.itis.chat](https://money.itis.chat)** — 只收有真实变现证据的案例，收入数字标注来源与口径
- **[ai0006 免费 LLM API 雷达](https://ai0006.com/zh-cn/free-llm-api)** `🆓 免费额度` — 团队自荐（PR #36，已披露利益相关）：聚合各家免费 LLM API 额度与重置规则（含 OpenRouter `:free` 池，页面称每日同步、2026-12-30 共 18 款），2027-01-01 核验页面可访问；额度数字以各平台官方为准，未实测其更新及时性
- **原则**：无实证的不收录；镜像站、代充、共享账号只作避坑提示、不作推荐；自荐项目必须披露利益相关

---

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
5. **投稿是自动核实采纳的吗？** 是。维护流程每天自动巡查新 Issue/PR，逐条联网核实（链接可达、星数/许可证/维护状态、是否披露利益相关），达标的直接收录进对应板块并在 Issue 回复致谢关闭；镜像/代充/共享账号、灰产、离题或未披露自荐的礼貌拒绝并说明理由。收录条目一律标注核验日期与实测/未实测。

## 🤝 参与贡献

欢迎 Issue / PR：提交前读 [CONTRIBUTING.md](CONTRIBUTING.md)；维护者与 AI Agent 读 [AGENTS.md](AGENTS.md)。

**投稿处理流程（自动核实、快速采纳）**：

1. 提 Issue 或 PR，自荐必须披露利益相关（是作者/团队成员就直说，不扣分；隐瞒才拒绝）。
2. 维护流程每日自动巡查，72 小时内逐条核实：链接是否可达、项目是否仍在维护、星数与许可证、与本仓板块是否相关。
3. 达标即收录进对应板块（首页优先露出），标注核验日期、实测/未实测与自荐披露，并在 Issue 回复收录位置后关闭。
4. 镜像站、代充、共享账号池、灰产、纯竞品或离题内容不收录，回复说明理由后关闭。

### 📈 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=ai919/Awesome-ChatGPT&type=Date)](https://star-history.com/#ai919/Awesome-ChatGPT&Date)

---

<div align="center">
如果这个项目对你有帮助，欢迎点一颗 ⭐️ Star 支持持续更新！
</div>
