# 🛠️ OpenAI 开发、Agents SDK 与兼容部署实战指南

> 返回主指南：[README.md](../README.md)

本专题整理基于 OpenAI 官方 SDK、Agents SDK、Codex CLI 以及 OpenAI API 兼容工具链的快速上手与部署参考。

---

## 目录
- [1. OpenAI Python SDK 快速上手](#1-openai-python-sdk-快速上手)
- [2. OpenAI Agents SDK 极简示例](#2-openai-agents-sdk-极简示例)
- [3. OpenAI Codex CLI 终端编程](#3-openai-codex-cli-终端编程)
- [4. 兼容客户端与自托管部署（Docker）](#4-兼容客户端与自托管部署docker)
- [5. 开发避坑与成本控制清单](#5-开发避坑与成本控制清单)

---

## 1. OpenAI Python SDK 快速上手

安装与环境变量配置：
```bash
pip install -U openai
export OPENAI_API_KEY="sk-..."
# 如使用兼容网关或中转，可额外配置：
# export OPENAI_BASE_URL="https://your-gateway.example.com/v1"
```

使用官方 `Responses API` 进行结构化或流式调用：
```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-5-mini",  # 请按实际账号可用最新模型替换
    input="用三句话解释什么是 Context Engineering。"
)
print(response.output_text)
```

---

## 2. OpenAI Agents SDK 极简示例

[openai-agents-python](https://github.com/openai/openai-agents-python) 提供轻量的 Agent 编排、工具调用与多 Agent 交接（Handoffs）能力：

```bash
pip install -U openai-agents
```

```python
from agents import Agent, Runner, function_tool

@function_tool
def get_repo_checklist() -> str:
    """返回 Awesome 仓库日常检查项"""
    return "1. 死链检测 2. 重复链接检查 3. 保持目录与内容同步"

maintainer = Agent(
    name="RepoMaintainer",
    instructions="你是仓库维护助手，优先调用工具核对检查清单后回答。",
    tools=[get_repo_checklist],
)

result = Runner.run_sync(maintainer, "更新前需要做哪些检查？")
print(result.final_output)
```

---

## 3. OpenAI Codex CLI 终端编程

[Codex CLI](https://github.com/openai/codex) 可以直接在本地代码仓库中读写文件、运行测试与排查问题：

```bash
npm install -g @openai/codex
export OPENAI_API_KEY="sk-..."

# 在项目根目录启动
cd /path/to/your-project
codex
```

---

## 4. 兼容客户端与自托管部署（Docker）

### 4.1 NextChat 一键 Docker 部署
```bash
docker run -d -p 3000:3000 \
  -e OPENAI_API_KEY="sk-..." \
  -e CODE="your-access-password" \
  yidadaa/chatgpt-next-web
```

### 4.2 Open WebUI + OpenAI API
```bash
docker run -d -p 3000:8080 \
  -e OPENAI_API_KEY="sk-..." \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main
```

### 4.3 One API（团队 Key 分发与额度管理）
```bash
docker run --name one-api -d --restart always \
  -p 3000:3000 \
  -e TZ=Asia/Shanghai \
  -v /home/ubuntu/data/one-api:/data \
  justsong/one-api
```

---

## 5. 开发避坑与成本控制清单

1. **严格保护 API Key**：切勿将 `sk-...` 硬编码进前端代码或提交到公开 Git 仓库，始终使用 `.env` 或密钥管理服务。
2. **使用 Structured Outputs 替代正则解析**：需要稳定 JSON 输出时，优先使用官方结构化输出能力（`response_format` / Pydantic Schema），避免解析失败重试浪费 Token。
3. **设置预算上限与速率保护**：在 [platform.openai.com](https://platform.openai.com/) 后台配置 Monthly Budget Limit 与 Alert，避免脚本死循环导致高额账单。
4. **善用 Prompt Caching 与分档模型**：高频固定前缀（系统指令/长文档）利用官方缓存机制降本；简单抽取/分类任务优先使用轻量级 mini/nano 档模型。
