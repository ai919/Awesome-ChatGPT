# 🤖 Awesome-ChatGPT 维护指南（人类 & AI Agent 通用）

本文件为 `ai919/Awesome-ChatGPT` 的标准维护手册。无论你是仓库作者还是接手本仓库的 AI Coding Agent，请严格遵循以下定位、格式、校验与推送规范进行日常更新。

---

## 1. 仓库定位与收录红线（必读）

- **核心定位**：**只聚焦 ChatGPT 与 OpenAI 全生态**的中文实战知识库。
- **准入标准（满足其一即可收录）**：
  1. OpenAI 官方产品、API、SDK、开源项目与研究论文（如 ChatGPT 新特性、Responses API、Agents SDK、Codex CLI、Whisper 等）。
  2. 直接面向 ChatGPT 用户的效率增强工具或浏览器插件（如对话导出、搜索增强、划词翻译）。
  3. 原生支持 **OpenAI API 协议** 的优质开源客户端、自托管平台、网关或科研工具（如 Cherry Studio、Chatbox、Open WebUI、One API、LiteLLM、gpt_academic 等）。
  4. 经过验证的高质量 Prompt / Context Engineering 方法论、模板与学习资源。
- **拒绝收录（红线）**：
  - 与 ChatGPT / OpenAI 生态关联性弱的其他厂商独立产品、纯竞品单独教程或泛 AI 大杂烩。
  - 来源不明的第三方镜像站、共享账号池、逆向破解工具（易失效且有安全风险）。
  - 未经核实存在的 URL 或与现有条目重复的链接。

---

## 2. 仓库文件结构

| 文件 / 目录 | 职责 | 更新规则 |
| :--- | :--- | :--- |
| `README.md` | 主门面与核心目录索引 | 保持高信噪比，同步维护「🔥 本期重点更新」与目录锚点 |
| `docs/prompts.md` | 6 大场景可复制 Prompt 与推理模型模板库 | 新增高质量实战模板时优先沉淀到此文件 |
| `docs/openai-dev-and-deploy.md` | OpenAI SDK / Agents SDK / Codex / Docker 部署指南 | 更新代码示例时务必核对官方最新 API 写法 |
| `CONTRIBUTING.md` | 面向社区贡献者的 PR 投稿指南 | 与 `README.md` 格式规范保持一致 |
| `.github/workflows/link-check.yml` | GitHub Actions 自动死链巡检 | 定期检查或手动触发，及时清理 404/410 死链 |

---

## 3. 条目格式与排版规范

- **微标签图例**（按需选用 1~3 个）：
  - `` `☁️ 官方` `` / `` `☁️ 自托管` `` / `` `💻 本地` `` / `` `🔓 开源` `` / `` `🔌 API` `` / `` `🆓 免费额度` ``
- **列表条目标准格式**：
  ```markdown
  - **[项目名称](https://example.com)** `🔓 开源` `🔌 API` — 一句话核心卖点（15~30 字，直击用途）。
  ```
- **禁止事项**：
  - 严禁在同一文档内重复收录相同 URL。
  - 严禁凭记忆编造仓库地址或官方文档链接，所有新增链接必须先通过联网检索或 HTTP 请求核实存在。

---

## 4. 标准更新 SOP（Agent 推荐执行流程）

1. **信息核查**：检索 OpenAI 官方博客（`openai.com`）、文档（`platform.openai.com`）及 `github.com/openai` 最新开源动态，确认产品状态（注意下线或更名项）。
2. **去重与相关性过滤**：对照第 1 节收录红线过滤无关竞品，并用脚本检查目标 URL 是否已存在于 `README.md` 或 `docs/`。
3. **编辑更新**：
   - 将更新内容写入 `README.md` 或对应 `docs/*.md`。
   - 更新 `README.md` 顶部的「🔥 本期重点更新（YYYY-MM）」。
4. **本地链接与格式校验**：运行以下 Python 校验命令，确保 **0 重复 URL** 且 **0 个 404/410 死链**：
   ```bash
   python -c "
   import re, glob
   from collections import Counter
   for path in ['README.md'] + glob.glob('docs/*.md'):
       urls = re.findall(r'https?://[^\s\)\]>\"\'`]+', open(path, encoding='utf-8').read())
       dups = {k:v for k,v in Counter(urls).items() if v > 1}
       print(path, 'total:', len(urls), 'unique:', len(set(urls)), 'dups:', dups)
   "
   ```
5. **提交并推送**（见第 5 节账号通道说明）。

---

## 5. 本机多 GitHub 账号推送配置（重要）

本机配置了多个 GitHub 账号通道，本仓库归属于 **`ai919`**。推送前务必确认以下局部配置（切勿覆盖全局 `~/.gitconfig`）：

- **Remote URL**：必须使用 `~/.ssh/config` 中定义的 `github.com-ai919` 别名：
  ```bash
  git remote set-url origin git@github.com-ai919:ai919/Awesome-ChatGPT.git
  ```
- **局部提交者身份**：
  ```bash
  git config user.name "AI"
  git config user.email "49973376+ai919@users.noreply.github.com"
  ```
- **验证 SSH 通道与推送**：
  ```bash
  ssh -T git@github.com-ai919   # 应返回 Hi ai919! You've successfully authenticated...
  git add -A
  git commit -m "docs: update OpenAI & ChatGPT resources (YYYY-MM)"
  git push origin main
  ```
