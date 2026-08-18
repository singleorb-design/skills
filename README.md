# AI 漫剧制作 Skills 使用指南

这个仓库是一组本机可复用的 Agent Skills，重点服务 AI 漫剧/短剧制作：当前推荐采用 script-first 流程，从已有章节、单集剧本或明确剧情目标出发，逐步完成单集剧本、资产与图片提示词、分镜、视频提示词、审查和交付。系列开发能力仍保留，但暂时作为可选分支，不再是默认主流程。

第一次使用时，不需要理解所有 skill。按下面的工作流走即可：先用 `short-drama` 建项目，再让各阶段 skill 接力完成生产资料。

## 默认主流程

当前默认采用 **script-first** 主流程。已有章节、单集剧本、故事片段或明确剧情目标时，直接从单集执行开始：

1. `short-drama`：初始化项目、查看状态、记录制作形态/视觉方向/播放面等项目级权威。
2. `short-drama-write`：写或规范化 EP001/EP002，产出单集卡、因果节拍、`screenplay.md` 和索引。
3. 资产与图片提示词：先用 `short-drama-assets` 生成唯一资产事实，再用 `short-drama-image-prompts` 把已接受资产转成角色图、场景图、道具图、服装/材质基准图等图片 Prompt。
4. `short-drama-video-prompts`：直接基于已接受剧本和资产生成带镜头编号、景别、机位、运镜、画面内容、声音和时长的即梦/Seedance 可复制 Prompt。
5. `short-drama-review`：审查剧本、资产、图片提示词、视频提示词和可选分镜，给出问题与修订 owner。
6. `short-drama`：查看状态、整理交付包、继续下一集。

一个能力暂时不在默认主流程里：

- `short-drama-develop`：可选。只有明确需要系列开发、故事引擎、创作简报、分集地图、多集整稿索引或改编方案时使用。

## AI 漫剧工作流一览

| 阶段 | 目标 | 当前 skill 怎么用 |
| --- | --- | --- |
| 入口判断 | 判断是做完整项目，还是一次性剧本/Prompt | 不确定时先用 `creative-production` |
| 项目初始化 | 建立项目目录、状态文件和后续交付边界 | 用 `short-drama` 初始化或继续项目 |
| 原著分析 | 长篇小说/网文先拆章节、判断改编价值 | 有原著时用 `short-drama-novel-analyze` |
| 系列开发（可选） | 只有明确需要故事引擎、创作简报、分集地图或多集整稿索引时使用 | 用 `short-drama-develop`，当前不作为默认主流程 |
| 单集剧本 | 写或规范化 EP001、EP002 等单集剧本 | 用 `short-drama-write` |
| 资产与图片提示词 | 先生成唯一资产事实，再把已接受资产写成角色图、场景图、道具图、Look Development 提示词 | 先用 `short-drama-assets`，再用 `short-drama-image-prompts`；主流程视为同一阶段 |
| 视频提示词 | 从剧本和资产直接生成带镜头信息的视频 Prompt | 统一用 `short-drama-video-prompts`；每条 Prompt 自带镜头编号、景别、机位、运镜、画面内容、同期声、时长、最高画质、无水印 |
| 分镜镜头信息（可选） | 需要单独镜头表、场次计划、导演方案比较或复杂连续性时再做 | 用 `short-drama-storyboard` |
| 审查 | 检查剧本、资产、图片提示词、视频提示词和可选分镜 | 用 `short-drama-review` |
| 交付续集 | 查看状态、整理交付包、继续下一集 | 回到 `short-drama` |

## 快速使用

| 你要做什么 | 优先使用 |
| --- | --- |
| 不确定该用哪个 skill，或任务跨小说、短剧、图像、视频、分镜、审查多个环节 | `creative-production` |
| 写网文、拆文、扫榜、导入小说、去 AI 味、做小说封面 | `story` |
| 创建、继续、查看或交付一个文件系统短剧/漫剧项目 | `short-drama` |
| 单次把小说、章节或片段改成短剧/AI 漫剧/影视剧本 | `novel-adaptation` |
| 项目外或一次性图像 Prompt、图片编辑、角色/场景/道具设定图、三视图、VR 全景 | `short-drama-image-prompts` |
| 把剧本、分镜、镜头清单转成视频 Prompt，或制作 90 秒分镜/故事面板/九宫格 | `video-prompt-director` |
| 审查短剧项目、单个剧本、提示词、分镜或影视剧本分析 | `short-drama-review` |
| 复用浏览器登录态、操作网页、抓取内容或提取 token | `browser-cdp` |

示例：

```text
用 creative-production 判断：我有一段小说，想做成 AI 短剧第一集，后面还要角色图和视频提示词。
```

```text
用 short-drama-image-prompts，按角色三视图规则，把这张角色参考图整理成可复制的图像 Prompt。
```

```text
用 video-prompt-director，把这集剧本拆成 0-90s 连续时间轴分镜。
```

## AI 漫剧制作流程：从想法到交付

这一节假设你第一次看到这个 skill 仓库，目标是做一个可持续的 AI 漫剧/短剧项目，而不是一次性写几条 Prompt。

推荐始终从 `short-drama` 项目流开始。它会维护项目状态、接受记录、资产、分镜、提示词和交付包。不要一上来分别调用十几个 skill；先让 `short-drama` 建项目，再按阶段推进。

### 0. 安装或暴露 skills

如果你在 Hermes Agent 上使用：

```bash
./scripts/install-hermes-skills.sh
```

如果你的客户端支持把当前仓库作为 skill 根目录使用，直接把本仓库配置为 skills 根目录即可。当前可见入口由 [skills.json](skills.json) 记录。

### 1. 判断任务入口

如果你还不确定该从哪一步开始，先问总入口：

```text
用 creative-production 判断：我想做一部 AI 漫剧，已有一个故事点子/一段小说/一份剧本，后面要做角色图、分镜和视频提示词。应该从哪个 skill 开始？
```

常见判断：

| 你手上有什么 | 推荐入口 |
| --- | --- |
| 只有一句点子、题材方向、人物关系 | 若要马上做第一集：`short-drama` → `short-drama-write`；若明确要先做系列规划：`short-drama-develop` |
| 有长篇小说、连载网文、很多章节 | `short-drama` → `short-drama-novel-analyze` |
| 有现成单集剧本，想进入资产/分镜/制作 | `short-drama` → `short-drama-write` 先规范化 |
| 只想把一章小说临时改成一集剧本，不做项目 | `novel-adaptation` |
| 只想要一次性视频 Prompt，不维护项目 | `video-prompt-director` |

### 2. 初始化漫剧项目

让 `short-drama` 建立项目根目录和状态文件：

```text
用 short-drama，在 ./my-comic-drama 初始化一个漫剧项目，标题是《项目名》。语言用中文，提示词正文默认中文。先给我项目状态和下一步建议。
```

也可以让 Agent 用项目工具执行：

```bash
python3 short-drama/scripts/project_tool.py init ./my-comic-drama --title "项目名"
```

项目初始化后，后续请求都尽量带上项目路径：

```text
项目路径：./my-comic-drama
继续下一步。
```

### 3. 确定制作方向

先把作品方向说清楚，避免后面角色、画风、镜头和视频提示词互相打架：

```text
用 short-drama，基于这个项目，帮我确定漫剧制作方向：竖屏、AI 漫剧、中文对白、主要用于短视频平台。先给我需要确认的制作形态、视觉方向和 Look Development 路径。
```

这一阶段通常只做选择和记录，不急着生成图。需要定角色风格、场景质感或样片方向时，进入 `short-drama-image-prompts`，由它把视觉方向投影成项目内可追溯的图片规格。

### 4. 如果输入是小说：先做原著分析

有长篇小说或很多章节时，不要直接写剧本。先建立只读原文索引和改编价值判断：

```text
项目路径：./my-comic-drama
用 short-drama-novel-analyze，读取 ./source/novel.txt，建立章节索引，先做改编价值快评，判断这本书适不适合改成竖屏 AI 漫剧。
```

如果快评通过，可以继续全量拆解；但默认不再要求立刻进入 `short-drama-develop`。需要系列规划、分集地图或多集整稿索引时，再明确调用 `short-drama-develop`。

```text
继续 short-drama-novel-analyze，全量提取剧情单元、人物候选、设定冲突和分集候选。先保留为分析材料；需要分集地图时再进入 short-drama-develop。
```

### 5. 写或规范化单集剧本

当前默认主流程从单集执行开始。每次推进一集或一个场景组：

```text
项目路径：./my-comic-drama
用 short-drama-write，写 EP001。没有 episode-map 时，直接在写作阶段建立最小单集卡和因果节拍，再写可拍摄 Markdown 剧本。
```

如果你已经有剧本：

```text
项目路径：./my-comic-drama
用 short-drama-write，导入 ./drafts/EP001.md。保留原文，先做最小规范化预览、语义 diff 和未映射片段。得到我接受前不要发布为正式 screenplay.md。
```

写作阶段只负责剧本，不拆资产、不写图片 Prompt、不生成媒体。

### 6. 做资产与图片提示词

剧本接受后，主流程进入同一个“资产与图片提示词”阶段。内部顺序固定为先资产事实、后图片 Prompt：

```text
项目路径：./my-comic-drama
先用 short-drama-assets，基于 EP001 已接受剧本，拆角色、造型、地点、视图、道具、状态变化和可选声音方向。
再用 short-drama-image-prompts，把已接受资产转成角色图、场景图、道具图、服装/材质基准图等可复制图片 Prompt。
```

`short-drama-assets` 是唯一资产事实入口，负责 Character/Look、Location/View、Prop/State。
`short-drama-image-prompts` 只消费已接受资产并生成 Prompt，不新增角色、造型、地点、视图、道具或状态。
如果写图片 Prompt 时发现缺角色、缺服装基准、缺地点视图或缺道具状态，先回到 `short-drama-assets` 补资产事实。

本仓库只输出剧本、资产、图片 Prompt、视频 Prompt、分镜、审查和交付文本，不负责执行媒体生成。

### 7. 直接写视频提示词和运动规格

资产和图片提示词接受后，主流程可以直接从剧本进入视频提示词。Prompt 本身要带镜头信息：

```text
项目路径：./my-comic-drama
用 short-drama-video-prompts，基于 EP001 已接受剧本和资产，直接生成可复制视频 Prompt。每条 Prompt 带镜头编号、景别、机位、构图、运镜、画面内容、同期声、时长、最高画质、无水印和连续性提醒。
```

输入只使用场景、人物和剧情描述，不写内部资产 ID 或 `@道具` 这类生产备注。多条 Prompt 可以对应多个短视频片段，每条按照实际可生成时长写清秒数。

### 8. 可选：做单独分镜和镜头信息

只有当你需要独立镜头表、Coverage Audition、场次视觉计划、复杂轴线/站位检查，或要先给导演方案做审查时，再进入分镜：

```text
项目路径：./my-comic-drama
用 short-drama-storyboard，基于 EP001 已接受剧本和资产，设计分镜、镜头目的、镜头信息和连续性边界。每轮处理一个场次，先做 SC001。
```

分镜阶段要交给视频提示词阶段的是：镜头编号、景别、机位、构图、运镜、画面内容、对白/声音、
时长、场景人物绑定和起止连续性。

如果关键场次有多种导演方案，可以先做 Coverage Audition：

```text
用 short-drama-storyboard，对 EP001-SC002 做 Coverage Audition，比较 3 个真正不同的导演方案，说明各自的镜头逻辑、连续性风险和适合的平台观感。
```

如果只是一次性故事面板或九宫格，不进入项目状态，可以用：

```text
用 video-prompt-director，把这段广告剧情做成 15 秒横向 Storyboard Sheet。
```

如果已经做过 `short-drama-storyboard`，`short-drama-video-prompts` 可以读取已接受镜头信息继续细化；如果没有做过，`short-drama-video-prompts` 直接从剧本和资产派生候选镜头信息并写入 Prompt。

如果你不是项目流，只是要一条单次 90 秒分镜：

```text
用 video-prompt-director，把这集剧本拆成 0-90s 连续时间轴，输出可直接用于视频生成的分镜脚本。
```

### 9. 审查一轮

生产前建议审查：

```text
项目路径：./my-comic-drama
用 short-drama-review，审查 EP001 的 story_script、assets_continuity、image_prompts、storyboard_shots 和 video_prompts。只列问题、证据、严重程度和修订 owner，不要直接替我改。
```

针对单文本影视剧本分析：

```text
用 short-drama-review，审查这份短剧文本的结构、人物动力、台词语言肖像、潜台词和视听化潜力。
```

### 10. 复核结果并校准

如果已经通过外部工具生成了媒体结果，不要直接进入下一集。先把观察和问题交给审查环节定位到对应文本 owner：

```text
项目路径：./my-comic-drama
用 short-drama-review，基于这次生产结果，审查角色一致性、画面质量、提示词遗漏、连续性和需要校准的项目规则。只绑定当前版本，不泛化到整个项目。
```

如果需要修提示词，回到对应 owner：

- 图片问题 → `short-drama-image-prompts`
- 分镜边界问题 → `short-drama-storyboard`
- 运动/口型/动作问题 → `short-drama-video-prompts`
- 剧本信息不清 → `short-drama-write`

### 11. 交付和继续下一集

当一集文本、资产、分镜和提示词都可交付时：

```text
项目路径：./my-comic-drama
用 short-drama，查看 EP001 当前状态，列出已完成产物、阻断项、可交付包和下一步。不要生成新内容。
```

继续下一集：

```text
项目路径：./my-comic-drama
用 short-drama-write，继续 EP002。继承 EP001 的进入状态、资产连续性和未兑现铺垫，先给本集单集卡和因果节拍。
```

### 完整流程速查

```text
creative-production
  ↓ 判断入口
short-drama
  ↓ 初始化项目 / 查看状态 / 路由
short-drama-novel-analyze（有长篇小说时，可选）
  ↓ 原著索引、快评、剧情单元、分集候选
short-drama-write
  ↓ 单集卡、因果节拍、screenplay.md、录音表
short-drama-develop（可选：仅当明确需要系列引擎/分集地图/多集整稿索引时）
  ↘ 可为 write 提供分集地图，但不再是默认必经
资产与图片提示词
  ↓ short-drama-assets 生成唯一资产事实；short-drama-image-prompts 输出已接受资产的图片 Prompt
short-drama-video-prompts
  ↓ 直接基于剧本、资产、场景、人物和描述生成带镜头信息的视频 Prompt
short-drama-storyboard（可选：仅当需要独立镜头表/导演方案/复杂连续性时）
  ↓ 镜头表、场次视觉计划、镜头信息和连续性边界；可回流给 video-prompts 细化
short-drama-review
  ↓ 审查问题、证据、修订 owner、交付判断
short-drama
  ↓ 状态、交付包、下一集
```

## 目录规则

### 可见 skill 入口

当前仓库按一级目录暴露 skill：

```text
<skill-name>/
└── SKILL.md
```

`SKILL.md` 是唯一入口文件，必须放在某个 skill 包目录的根部，并包含 YAML frontmatter：

```yaml
---
name: example-skill
description: Use when ...
---
```

TraeX/Hermes 主要识别这种形态：

```text
$TRAE_HOME/skills/<skill>/SKILL.md
<workspace>/.trae/skills/<skill>/SKILL.md
```

本仓库自己的安装脚本也按一级目录扫描：

```text
./<skill>/SKILL.md
```

### 多级目录是否支持

支持多级目录作为资源目录，但不建议把多级目录当成可见 skill 入口。

推荐用法：

```text
short-drama-image-prompts/
├── SKILL.md
└── references/
    └── xiaoluo/
        ├── character-turnaround.md
        └── vr-panorama.md
```

也就是说：

- `short-drama-image-prompts/SKILL.md` 是可见 skill。
- `short-drama-image-prompts/references/**/*.md` 是 `short-drama-image-prompts` 按需读取的参考资料。
- `short-drama-image-prompts/references/foo/SKILL.md` 不应依赖自动发现；如果它要成为独立 skill，应移动或复制成一级目录，例如 `foo/SKILL.md`，或把该目录作为单独 skill 路径配置。

结论：**一级目录放 skill，多级目录放资料、脚本、示例和模板。**

常见资源目录：

| 目录 | 用途 |
| --- | --- |
| `references/` | 长规则、专项方法、外部资料、融合进来的子流程 |
| `scripts/` | 校验器、转换脚本、初始化脚本、自测脚本 |
| `assets/` | 模板、JSONL 样例、静态资源 |
| `examples/` | 最小示例、测试输入、参考输出 |
| `agents/` | 子 agent 提示词或审查角色说明 |

## 当前入口分组

### 总入口

| Skill | 用途 |
| --- | --- |
| `creative-production` | 总路由入口。任务跨多个创作环节或不知道该用哪个 skill 时先用它。 |

### 短剧 / 漫剧项目流

| Skill | 用途 |
| --- | --- |
| `short-drama` | 项目初始化、继续、状态、交付、本地 Dashboard、Look Development 路由 |
| `short-drama-novel-analyze` | 长篇小说或连载网文的章节索引、改编价值快评、剧情单元与分集候选 |
| `short-drama-develop` | 可选分支。仅在明确需要系列开发、故事引擎、创作简报、分集地图、多集整稿索引或改编方案时使用；当前不作为默认主流程 |
| `short-drama-write` | 单集短剧/漫剧剧本创作、修订、规范化和录音表相关文本 |
| `short-drama-assets` + `short-drama-image-prompts` | 主流程合并为“资产与图片提示词”：先由 assets 生成唯一资产事实，再由 image-prompts 输出已接受资产的图片 Prompt |
| `short-drama-video-prompts` | 项目内视频提示词、候选镜头信息、运动规格、表演过程、摄影声音和时间线音乐规格；直接用剧本、资产、场景、人物和描述 |
| `short-drama-storyboard` | 可选分镜增强：场次视觉计划、Coverage Audition、独立镜头表和复杂连续性 |
| `short-drama-review` | 审查原著分析、故事、剧本、资产、提示词和分镜 |

### 网文工具箱

| Skill | 用途 |
| --- | --- |
| `story` | 网文唯一入口。内部负责长篇/短篇写作、扫榜、拆文、导入、去 AI 味、审查、封面、环境部署和 Dashboard。 |

### 图像、视频和专项影视规则

| Skill | 用途 |
| --- | --- |
| `short-drama-image-prompts` | 项目外的一次性图像 Prompt、图像编辑、模型选择和失败诊断；项目内只消费已接受资产 |
| `video-prompt-director` | 非项目化剧本转视频 Prompt、90 秒分镜、故事面板、九宫格规则 |
| `novel-adaptation` | 小说、章节或片段改成短剧/AI 漫剧/影视剧本，也承接原创化改编参考 |
| `shot-drama-scene-layout` | 基于已接受场景资产或场景参考图生成场景设计板、四视角和空间布局图；不生成角色资产 |
| `browser-cdp` | Chrome CDP 浏览器自动化、复用登录态、网页抓取和 token 提取 |

## 安装和校验

如果目标是服务器上的 Hermes Agent，见 [Hermes Agent 服务器使用指南](docs/hermes-agent.md)。本仓库根目录的 [skills.json](skills.json) 提供机器可读 skill 清单。

安装到 Hermes：

```bash
./scripts/install-hermes-skills.sh
```

校验单个 skill：

```bash
python3 /Users/bytedance/.agents/skills/skill-creator/scripts/quick_validate.py <skill-dir>
```

批量校验：

```bash
for d in */; do
  [ -f "$d/SKILL.md" ] || continue
  python3 /Users/bytedance/.agents/skills/skill-creator/scripts/quick_validate.py "$d"
done
```

检查当前可见入口数量：

```bash
find . -maxdepth 2 -name SKILL.md -type f | sort
```

## 如何改进 skill

优先按这个顺序改：

1. 改 `description`：让触发条件更像用户真实会说的话。
2. 改边界说明：写清楚该 skill 做什么、不做什么、什么时候转给别的入口。
3. 把长规则放进 `references/`：不要把所有专项规则塞进 `SKILL.md`。
4. 加最小示例或脚本：能自动校验的放进 `scripts/`，典型输入输出放进 `examples/`。
5. 跑 `quick_validate.py`：确认 frontmatter 和入口格式仍可识别。

新增独立 skill 的判断标准：

- 用户会直接点名它，且它和现有入口边界明显不同。
- 它需要独立触发，不只是某个大入口的专项规则。
- 它的 `SKILL.md` 能控制在清晰、短小、可发现的范围内。

否则优先作为 `references/` 合并到现有入口。

## 维护约定

- 新增可见 skill 时，入口文件必须是一级目录下的 `SKILL.md`。
- `SKILL.md` frontmatter 至少包含 `name` 和 `description`。
- 当前本机校验器接受的 frontmatter 字段包括 `name`、`description`、`license`、`metadata`、`compatibility`、`allowed-tools`。
- 不把运行缓存封装进仓库，例如 `__pycache__/`、`.pyc`、`.pytest_cache/`。
- 对带脚本的 skill，复制后优先运行该 skill 自带的 `scripts/selftest.py`。

