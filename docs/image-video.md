# 🎨 AI 生图与视频精选

> 返回主指南：[README.md](../README.md)
> 一句话选型：只想在 ChatGPT 里出图，先用官方图像生成；要本地可控工作流选 ComfyUI；新手本地出图选 Fooocus；视频别再找 Sora（已停用，见下方避坑），开源先看 Wan2.2。星数为 2026-12-17 核验（约数），未实测的明确标注。

## ⚠️ 先说避坑：Sora 已停用

- 据 OpenAI 帮助中心停用说明（2026-12-17 复核）：**Sora 网页与 App 已于 2026-04-26 停用，Sora API 已于 2026-09-24 停用**，OpenAI 未给出同类替代产品；旧作品导出入口为官方 `sora.chatgpt.com/sunset`，最终导出窗口过后数据将被永久删除。
- 因此现在任何自称「Sora 免费生成 / Sora Pro 账号 / Sora 邀请码」的网站与卖家都不是官方产品，不要付款、不要交账号密码。官方入口只认 [help.openai.com](https://help.openai.com/) 的停用说明。

## 🖼️ 官方图像生成（ChatGPT 用户优先）

- **[ChatGPT 图像生成](https://chatgpt.com/)** `☁️ 官方` — 对话式生图与局部修图，Plus/Pro 等订阅内使用；适合自媒体配图、海报草稿、产品图改版，先在对话里把构图与文字说清再出图。
- **[OpenAI 图像生成 API 文档](https://platform.openai.com/docs/guides/image-generation)** `☁️ 官方` `🔌 API` — 开发者接入图像生成/编辑的官方指南，价格与模型以官网为准（2026-12-17 核验链接可访问）。

## 🔓 开源生图工具（本地可控，未实测）

- **[Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)** `🔓 开源` `💻 本地` — 约 152k 星。节点式工作流，控制力最强、生态插件最多，适合愿意搭流程的进阶用户与批量生产。
- **[AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)** `🔓 开源` `💻 本地` — 约 165k 星。经典 WebUI，教程与扩展存量最大；新项目可先对比 ComfyUI 的维护活跃度再选。
- **[lllyasviel/Fooocus](https://github.com/lllyasviel/Fooocus)** `🔓 开源` `💻 本地` — 约 54k 星。主打「少调参、出好图」，本地新手上手最快。
- **[invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI)** `🔓 开源` `💻 本地` — 约 29k 星。面向创作者的本地生图界面，画布式编辑体验较完整。
- **[huggingface/diffusers](https://github.com/huggingface/diffusers)** `🔓 开源` `🔌 API` — 约 35k 星。开发者用 Python 调扩散模型的标准库，做产品集成从这里起步。

## 🎬 开源视频生成（未实测）

- **[Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2)** `🔓 开源` `💻 本地` — 约 20k 星。阿里通义万相开源视频模型，文生视频/图生视频，本地部署对显存要求高，先看仓库硬件说明。
- **[Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)** `🔓 开源` `💻 本地` — 约 13k 星。腾讯混元开源视频模型，适合研究与二次开发。
- **[Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video)** `🔓 开源` `💻 本地` — 约 12k 星。主打生成速度的开源视频模型，适合快速出草稿再精修。

## 🎞️ Agent 驱动的视频编辑（HTML 出片，未实测）

- **[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)** `🔓 开源` — 109,675 星（2026-12-18 核验），Apache-2.0。HeyGen 开源 AI 视频编辑器：写 HTML/CSS/JS 渲染确定性 MP4，可用自己的素材改片，也可让 Codex / Claude Code 通过 Skills 驱动出片；与 Wan2.2 一类「模型生成画面」不同，它是「代码排版出片」，适合口播字幕、产品演示、数据动画等可模板化视频。云端 Studio 有免费档（以官网为准）。
- **[Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio)** `🔓 开源` — 932 星（2027-01-02 核验），MIT，Orkas 研发团队自荐已披露（PR #43）。让 Codex / Claude Code / Cursor 当导演的 AI 视频编辑工具：剪手头素材、做动态图形、加旁白字幕、渲染成可继续修改时间线的 MP4，页面渲染环节用 HyperFrames，生成镜头走你自己的服务商 Key；剪辑/字幕/转写不需 API Key。未实测（团队称本地只核验了安装与合成素材裁剪）

## 选型避坑

1. 先分清需求：偶尔配图用 ChatGPT 官方生图就够，别一上来装本地全家桶；要批量、可控、离线才上 ComfyUI 一类。
2. 本地生图/视频先看显存：视频模型普遍吃显存，跑不动时优先云端服务或更小的模型档位，别盲目下载几十 GB 权重。
3. 模型权重只从官方仓库/Hugging Face 官方页下载，来路不明的「整合包」有捆绑与后门风险。
4. 商用前核许可证：开源工具与模型权重许可证不同，逐个看仓库 LICENSE，别默认可商用。

## 🧾 社区实操教程（未实测）

- **[品牌 AI Studio 海报工作流（中文实操）](https://github.com/AceDataCloud/Docs/blob/main/zh-Hans/use-cases/branded-ai-studio-poster-workflow.mdx)** `🔌 API` — 社区自荐（Issue #21，Ace Data Cloud 团队已披露）：把 GPT Image 编辑接口做成可交付海报服务的中文教程，含菜单海报验收与试用流程（示例为教学虚构）；配套[图像编辑接口及参数](https://github.com/AceDataCloud/Docs/blob/main/zh-Hans/guides/openai/openai_images_edits.mdx)。2026-12-21 核验两链接可访问，未实测其接口与计费；接入第三方网关前先核上游条款与数据去向。
- **[轻画 AI 提示词库](https://lightcanvasai.com/zh-hans/ai-image-prompts/)** `网页工具` — 团队自荐已披露（Issue #42）：15 组样图附中英文提示词、画风与比例可直接套用改写，网页文生图免费、免注册、下载 PNG 无水印（2027-01-02 核验提示词页与[价格页](https://lightcanvasai.com/zh-hans/pricing/)可访问，未实测出图质量；图生图与 API 有每日免费额度、高清优先为付费点数，以价格页为准）
