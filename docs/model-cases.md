# 🧪 ChatGPT 最新模型实战案例

> 返回主指南：[README.md](../README.md)
> 收录标准：只收当前最新模型（GPT-6.3 Astra / GPT-Live-1.2 / GPT-Ada，及 Codex 最新工作流）的使用教程与实战案例，来源限 GitHub、X 原帖、官方案例与可核验的社区长文；每条标注来源、日期、核验状态，实测与未实测分开；X 只摘录要点+原帖链接，不全文转载；自荐案例必须披露利益相关。模型换代后旧案例移入文末归档。

> 收集 GitHub、X 与社区对**最新模型**（当前：GPT-6.3 Astra / GPT-Live-1.2 / GPT-Ada）的使用教程与实战案例，精选不堆量：每条标注来源、日期与核验状态，未实测的明确写未实测；X 只摘录要点+原帖链接。完整归档与收录标准：本页。欢迎 Issue 投稿你自己的实战案例（自荐请披露）。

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

## 历史归档

- （模型换代后，上一代案例移至此处）
