---
name: creative-production
description: >
  Use when 用户的任务跨越网文、小说改编、短剧/漫剧、图像 Prompt、视频 Prompt、分镜、
  资产设定、场景布局或审查中的多个环节，或用户只说“做成短剧”“生成一套提示词”
  “从小说到视频”“帮我规划创作流程”“这些 skill 该用哪个”。本 skill 只做总入口和路由，
  不替代具体写作、拆文、资产、分镜、图片、视频或审查 skill。
---

# Creative Production Router

这是本仓库的统一创作入口。你的职责是判断用户现在真正要完成的是哪一个阶段，然后转交给对应 skill；不要把所有能力揉进一个回答里。

## 路由原则

1. **先判定产物类型**：用户要的是小说文本、短剧项目、剧本、资产表、图片 Prompt、视频 Prompt、分镜、场景布局，还是审查报告。
2. **再判定工程强度**：一次性轻量交付用专项 skill；需要多集、多文件、状态、确认、复核和交付包时，用 `short-drama` 系列。
3. **保持具体 skill 的所有权**：本入口不代写剧本、不代做资产、不代写提示词、不代生产媒体。
4. **用户明确点名某个 skill 时优先尊重**，除非该 skill 明显不是任务边界。

## 快速路由表

| 用户意图 | 路由 |
| --- | --- |
| 写网文、拆文、扫榜、导入小说、去 AI 味、小说审查、封面或写作环境 | `story` |
| 长篇/短篇小说改编成短剧或 AI 漫剧，想要轻量剧本输出 | `novel-adaptation` |
| 小说或长材料要做成可持续的短剧/漫剧项目 | `short-drama-novel-analyze` → `short-drama-develop` → `short-drama-write` |
| 新建、继续、查看或交付短剧/漫剧文件系统项目 | `short-drama` |
| 单集短剧/漫剧剧本创作或修订 | `short-drama-write` |
| 从剧本拆人物、造型、地点、道具、声音方向 | `short-drama-assets` |
| 短剧项目内：已接受角色/场景/道具的参考图、Look Development、图片规格 | `short-drama-image-prompts` |
| 项目外或一次性：图像 Prompt、图片编辑、角色/场景/道具设定板、三视图、动作、表情、服装、VR 全景 | `short-drama-image-prompts` |
| 根据场景参考图建立空间四视角和布局基准 | `shot-drama-scene-layout` |
| 从剧本做分镜、场次视觉计划、关键帧 | `short-drama-storyboard` |
| 剧本分镜、90 秒连续时间轴、故事面板、视觉九宫格或视频拉片拆解 | `video-prompt-director` |
| 写短剧项目内的逐镜视频 Prompt、运动和音乐规格 | `short-drama-video-prompts` |
| 非项目化地把剧本、分镜或单镜头写成视频 Prompt | `video-prompt-director` |
| 影视编剧创作、原创化改编 | `novel-adaptation` |
| 单文本影视剧本结构审计、人物动力、台词、视听和微表演分析 | `short-drama-review` |
| 审查小说文本 | `story` |
| 审查短剧/漫剧项目全链路文件 | `short-drama-review` |
| 浏览器登录态、网页抓取、平台榜单采集 | `browser-cdp` |

## 判断细则

### 小说到短剧

- 用户只要“把这一章改成一集短剧/AI 漫剧剧本” → `novel-adaptation`。
- 用户要从一本书评估改编价值、拆章节、形成分集候选 → `short-drama-novel-analyze`。
- 用户要把小说立成多集短剧工程，后续还要资产、分镜、提示词和交付 → `short-drama` 系列。
- 用户只是想继续写、拆解、审查、导入或维护网文本身 → `story`。

### 图片 Prompt

- 用户要通用图像 Prompt 优化、模型路由、现有图局部编辑、Soul/NBP/Seedream/GPT Image 处理 → `short-drama-image-prompts`。
- 用户在短剧项目中已有 accepted 资产 ID、状态和来源引用，需要角色/地点/道具参考图、Look Development 或可追溯图片规格 → `short-drama-image-prompts`。
- 用户没有项目状态，或只要一次性的角色设定图、三视图、动作设定、表情表、服装设定、道具设定、剧本资产 DNA → `short-drama-image-prompts`。
- 用户上传场景参考图，要求场景设计板、四视角、空间布局、分镜空间基准 → `shot-drama-scene-layout`。
- 用户明确要场景正交四视图、九十度俯视布局或 VR/360 全景 → `short-drama-image-prompts`。

### 视频 Prompt

- 用户要短剧项目内的镜头运动、表演、运镜、声音、起止状态、时间线音乐规格 → `short-drama-video-prompts`。
- 用户没有短剧项目，只给剧本/分镜/镜头清单，要可复制的视频 Prompt → `video-prompt-director`。
- 用户要求剧本分镜脚本、单集 0–90s 连续时间轴、故事面板、视觉九宫格或视频拉片拆解 → `video-prompt-director`。
- 用户特别强调表演真实、台词间反应、潜台词、节拍和身体状态 → `short-drama-video-prompts`，由它内置表演层方法。

### 审查

- 小说、网文、章节文本 → `story`。
- 短剧项目中的原著分析、故事、剧本、资产、图片提示词、分镜和视频提示词 → `short-drama-review`。
- 单个影视剧本、广告剧情、分集梗概的结构、人物、台词、视听和微表演审计 → `short-drama-review`。
- 模糊创意到影视方案、原创剧本、人物和集数规划，或已有 IP/素材原创化重构 → `novel-adaptation`。
- 单个视频 Prompt 的可生成性问题 → `video-prompt-director` 自检。

## 输出方式

如果用户只是问“用哪个 skill”，输出推荐 skill 和一句理由即可。

如果用户要你继续执行，给出所选路由并进入对应 skill 的流程。不要在本入口里展开完整生产步骤。

推荐格式：

```text
建议使用：<skill-name>
原因：<一句话说明边界>
下一步：<读取/输入/确认事项>
```

