---
name: short-drama-assets
description: >-
  当用户需要从短剧或漫剧剧本拆解角色、造型、地点、视角、道具、状态、出场记录或跨场连续性时
  使用。触发场景包括拆角色/场景/道具、制作资产表、判断复用或新增变体、更新造型或道具状态、
  处理剧集资产台账。图片提示词请使用
  short-drama-image-prompts；剧本语义和台词请使用 short-drama-write；分镜构图、走位和镜头边界
  请使用 short-drama-storyboard；不生成图片或视频，不调用任何生成服务。
license: MIT
---

# 短剧资产拆解

将剧本文字变成可追溯、可复用、可接续状态的生产资产。先保留剧本证据，再判断它是旧资产、
新变体、新资产还是未决项；不要把人名和名词表误当资产台账。

## 适用范围

本 skill 是 Character/Look、Location/View、Prop/State、出现记录与资产连续性 delta 的唯一
事实 owner。

| 用户目标 | 路由 |
|---|---|
| 从已接受剧本拆角色、场景、道具、状态或连续性 | 本 skill |
| 新增、复用、合并或拆分资产身份与变体 | 本 skill |
| 已接受资产 → 角色图、场景图、道具图或图片 Prompt | `short-drama-image-prompts` |
| 剧本语义、台词、知情/目标/关系/情绪等故事事实 | `short-drama-write` |
| 镜头构图、姿态、手位、走位、景别和镜头边界 | `short-drama-storyboard` |
| 审查 verdict、问题清单或交付判断 | `short-drama-review` |

只产出文本和 JSONL。不得生成图片或视频，调用 provider API，或把下游 Prompt、
分镜、文件名当作资产真相。

## 输入

只读取当前批次的直接输入，不批量加载项目。

- **必需**：已接受的剧本与稳定 block ID/hash，或已有资产设定集与本次场次范围。
- **项目内可选**：上集 outgoing、创作者补充、参考输入、文字政策，以及 accepted 的
  `creator_authority.visual_direction` 与 `production_profile`。
- **独立输入**：用户直接提供的剧本、资产事实和制作约束；没有项目接受记录时，输出保持
  `proposed` 或 `unresolved`，不得冒充已接受资产。

缺少稳定剧本来源时，不凭行号冒充引用：先交给 `short-drama-write` 建立最小规范化预览与
block ID/hash。存在歧义称谓、冲突变体或关键状态缺失时，保留 `unresolved` 并展示证据与候选，
不要靠常识补造。

## 按任务加载资料

先读 [阶段契约](references/stage-contract.md)，再按任务读取最少的专项资料。

| 任务 | 必读资料 | 记录形状 |
|---|---|---|
| 逐场从剧本提取资产事实 | [出现记录提取](references/occurrence-extraction.md) | [occurrences 示例](assets/occurrences.example.jsonl) |
| 判断复用、新变体、新资产或未决 | [身份、版本与复用](references/identity-vs-variant.md) | [decisions 示例](assets/decisions.example.jsonl) |
| 角色与造型 | [人物与造型](references/character-and-look.md) | [Character/Look 示例](assets/character-look.example.jsonl) |
| 地点与观察视角 | [地点与视图](references/location-and-view.md) | [Location/View 示例](assets/location-view.example.jsonl) |
| 道具、状态与可读文字 | [道具与状态](references/prop-and-state.md) | [Prop/State 示例](assets/prop-state.example.jsonl) |
| 跨场、跨集资产变化 | [连续性与变化记录](references/continuity-delta.md) | [continuity 示例](assets/continuity.example.jsonl) |
| Creator acceptance、项目生命周期与发布 | [项目资产治理](references/project-asset-governance.md) | 当前批次产物 |
| 结构自检与语义复核 | [资产审查清单](references/asset-review-checklist.md) | 当前批次产物 |

## 工作流

1. **定范围**：一轮只处理明确的来源场次或 block 范围；局部请求仍要包含它依赖的连续性。
2. **提 occurrence**：按 block 记录生产必需的角色、地点、道具及其显式状态；区分出镜、
   被呈现和仅被提及，不先创建资产。
3. **做资产决定**：每条 occurrence 只选择 `reuse`、`new_variant`、`new_asset` 或
   `unresolved`。先确认持续身份，再评估变化是否需下游复用；一瞬的姿态、视线或机位属于分镜。
4. **写最小设定集与 delta**：身份锚点与临时状态分离。变体写 base、difference、cause 和
   validity；变化写 before、after、来源、有效范围及受影响 binding。
5. **展示决定并等待接受**：按复用、新变体、新资产、未决项、连续性 outgoing 的顺序给创作者
   看证据和影响。抽取完成或校验通过不等于 creator acceptance。
6. **发布当前批次**：只有被接受的身份和变体才能成为 accepted binding；更新直接依赖项，
   不重写无关剧本或资产。

## 必须保持的规则

- 资产事实只来自已接受剧本、既有设定集、连续性和创作者补充；制作形态只能改变身份锚点
  的表达通道和颗粒度，不能改写身份、地理、持物归属、文字政策或故事状态。
- occurrence 保存剧本证据，decision 才拥有资产判定；提案在创作者接受前不得流入图片 Prompt
  或分镜 binding。
- 人物的服装、伤污和携带物，地点的时段、天气和光态，道具的持有人、开合、破损、内容物
  和文字通常是状态或变体，不是新的持续身份。
- 知情、信念、目标、关系和情绪只可作为带 source pointer 的剧本投影；不得在 assets 中写
  第二份故事真相。
- 创作者可读产物使用项目语言，独立运行时使用用户语言。

## 输出与批次交接

| 类别 | 权威产物 |
|---|---|
| 跨集设定集 | `设定集/{characters,looks,locations,location-views,props,prop-states}.jsonl` |
| 单集出现、决定与连续性 | `剧集/<EP>/assets/{occurrences,decisions,continuity}.jsonl` |

每轮完成后报告覆盖范围、剩余范围、未决 occurrence、outgoing 和下一组建议资产。图片提示词、
分镜、审查和外部媒体生成均是创作者明确发起的独立工作单元。

## 验收

```text
python3 {技能目录}/scripts/asset_check.py \
  --characters <characters.jsonl> \
  --looks <looks.jsonl>
python3 {技能目录}/scripts/selftest.py
```

结构检查覆盖稳定 ID、来源快照解析、creator acceptance 和 Look → Character 绑定。语义质量、
身份/变体边界与连续性原因按 [资产审查清单](references/asset-review-checklist.md) 以证据复核；
需要 verdict 时单独路由给 `short-drama-review`。
