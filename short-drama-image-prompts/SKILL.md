---
name: short-drama-image-prompts
description: >-
  当用户需要为已接受的短剧或漫剧角色、造型、地点、视角、道具、状态或 Look Development 帧编写
  可追溯的图片提示词规格时使用。触发场景包括角色设定板、三视图、场景设计板、道具设定图、提示词
  修订和整集资产图片提示词覆盖。新增或修改资产事实请使用 short-drama-assets；直接生成图片、调用
  API，或项目外的一次性图片 Prompt、模型选择与编辑建议请使用 LIRA。
license: MIT
---

# 短剧资产图片提示词

把**已接受的资产事实**编译为可追溯、可复用、可复制的图片 Prompt。产物是文本规格和
Markdown，不是图片或媒体任务。

## 适用范围

本 skill 只拥有图片提示词的构图、表达、局部编辑边界和派生文本；不拥有角色身份、Look、
地点、View、道具或状态等资产事实。

| 用户目标 | 路由 |
|---|---|
| 已接受资产 → 角色设定板、三视图、场景设计板、道具图、状态变体或图片 Prompt | 本 skill |
| 已接受视觉方向 → Look Development 人物、地点或高压力风格帧 | 本 skill |
| 新增、合并或改写角色、Look、地点、View、道具或状态 | `short-drama-assets` |
| 项目外的一次性 Prompt、模型选择、已有图片编辑或失败诊断 | LIRA |
| 基于已有场景参考图反推四视角与空间布局 | `shot-drama-scene-layout` |
| 内容审查、verdict 或修订要求 | `short-drama-review` |

始终保留不绑定供应商的通用 Prompt；不得创建图片、提交任务、调用接口、记录远端 ID、
模型参数、轮询结果或“生成成功”结论。

## 输入

开始前只读取当前批次的直接输入，不批量加载整个项目。

- **项目内必需**：资产 ID、版本/快照引用、资产生命周期、稳定识别点、当前用途，以及项目中已
  接受的 `creator_authority.visual_direction` 和 `production_profile`（如存在）。
- **项目内可选**：参考图绑定、剧集 occurrences/continuity、storyboard asset bindings、
  文字政策和已生产的共享基准图。
- **独立输入**：创作者提供的等价资产事实、制作形态和使用边界；它们只能作为候选，不能
  被表述为项目已经接受的事实。

缺少精确资产事实、版本、资产生命周期、文字政策或会影响身份/地理/状态的关键信息时，停止编写正式规格：
向创作者确认，或路由给 `short-drama-assets`。创作者明确要求全链预览时，可写
`candidate` 提案，但必须标明待确认。

## 按任务加载资料

先读 [阶段契约](references/stage-contract.md)；再按任务加载最少的资料。

| 任务 | 必读资料 | 输出模板 |
|---|---|---|
| 任意新资产 Prompt | [通用配方与视觉锚点](references/common-recipe.md) 与 [项目投产政策](references/project-prompt-policy.md) | [规格模板](assets/image-prompt-spec.jsonl.md) + [Markdown 模板](assets/image-prompts.md) |
| Look Development 帧 | [Lookdev 风格帧](references/lookdev-frame.md) 与 [项目投产政策](references/project-prompt-policy.md) | [风格帧规格](assets/lookdev-frame-spec.jsonl.md) + [风格帧 Markdown](assets/lookdev-prompts.md) |
| 角色设定板、三视图、动作、表情、服装或角色道具 | [人物与造型](references/character-and-look.md)、[生产资产图配方](references/production-sheet-recipes.md)、`references/xiaoluo/xiaoluo-character-*.md` | 普通资产模板 |
| Look、View 或道具状态变体 | [造型与状态变体](references/look-and-state-variant.md) | 普通资产模板 |
| 场景空镜、观察方向或空间设计板 | [场景与地理](references/location-plate.md)、[生产资产图配方](references/production-sheet-recipes.md)、`references/xiaoluo/xiaoluo-scene-*.md` | 普通资产模板 |
| 道具或道具状态 | [道具、尺度与文字](references/prop-plate.md) | 普通资产模板 |
| 局部编辑或自然语言修订 | [编辑与修订](references/edit-and-revision.md) | 普通资产模板 |
| 结构自检、语义复核或失败定位 | [审查量表与合成案例](references/review-and-fixtures.md) | 当前批次规格 |

`references/lira/lira-image-method.md` 只在需要模型友好表达或项目外路由依据时读取；它不能
覆盖本 skill 的资产来源、生命周期或接受记录。

## 工作流

1. **定边界**：确认当前任务是一组具名资产、一个 Lookdev 测试轴，还是一次有界修订；一个
   规格只服务一个主要复用目的。
2. **核对来源**：记录准确的资产/版本、来源快照、稳定锚点、状态差异、文字政策、参考图的
   单一作用，以及必须出现、保持和排除的事实。参考图只能控制已声明的内容。
3. **选择类型**：使用 `character_sheet`、`location_plate`、`prop_plate`、
   `look_state_variant`、`edit_delta` 或 `lookdev_frame`；互斥 Look、状态或用途拆为
   独立规格。
4. **先规格，后 Prompt**：按“用途/主体 → 识别点 → 状态差异 → 构图或空间关系 → 材质、
   色彩、光线 → 背景 → 文字政策 → 排除或 preserve”写权威 JSONL；再从规格导出
   `generic_prompt` 和 Markdown。
5. **预览并接受**：先给创作者展示绑定对象、关键选择、警告和可复制 Prompt。只有明确接受后，
   才将正式规格写为 `accepted`；拒绝时保留原规格与派生 Markdown。
6. **校验和交付**：运行结构检查；把语义质量或内容 verdict 单独交给
   `short-drama-review`，不在本阶段伪造审查通过。

## 必须保持的规则

- 机器追踪字段可保留资产 ID、版本和来源；创作者可读 Markdown 与可复制 Prompt 只使用中文
  可读名称和状态描述，不裸露内部 ID、hash、私有路径或供应商字段。
- Prompt 正文与面向创作者的说明均使用中文（`zh-CN`）。所有新资产图的平台画幅固定为横向
  `16:9`，不向创作者询问或提供其他画幅；画幅、分辨率、模型名和 provider 参数不写进 Prompt 正文。
- LIRA 只能优化表达、版式、构图和模型友好度，不能改写身份、Look、地理、道具状态、
  文字政策、故事状态或已接受的项目视觉方向。
- `exact_readable` 默认要求在 Prompt 中直接生成精确文字，并写清承载面和可执行样式；
  只有创作者选择后期加字，或文本仍为 `pending_creator_text`，才使用 `postproduction`。
- 局部编辑必须声明精确 target、changes、preserve 和 continuity impact；会改写身份、
  地理或已接受资产事实的请求退回资产 owner。
- 详见 [项目投产政策](references/project-prompt-policy.md)：人物生产设定板、3D 数字角色
  边界、共享一致性资产、场景设计板与整集覆盖。
- `accepted` 规格只能绑定 `accepted` 的上游资产；任一上游资产仍是 `candidate` 时，导出的
  Prompt 和覆盖清单也必须保持 `candidate`，不得将“已提出”写成“已覆盖”。
- `character_sheet` 在 3D 动画项目中必须绑定 production profile，并在 Prompt 中明确“虚构数字角色、
  非真人照片、3D CG 动画”边界；角色生产设定板仍须包含性别呈现、肖像、正/侧/后视图、面部/
  服装/材质细节和色彩参考。
- `location_plate` 必须声明是可复用的 `scene_design_sheet` 还是单视角 `single_view`；前者必须
  明确 C1/C2/C3/C4 与高位布局图，后者必须写明单视角复用原因。

## 批次和输出

一轮只处理一个明确的资产集合。整集任务先建立覆盖清单，列出候选、已接受、阻断与未覆盖资产、原因、
触发条件、共享一致性资产及其依赖；不要静默漏项。完成当前批次后报告覆盖范围、未决绑定和
推荐的下一组，然后交还控制权。实际生成、下游视频 Prompt 和审查都需要创作者明确发起。

| 用途 | 权威规格 | 派生文本 |
|---|---|---|
| 项目级 Look Development | `项目开发/lookdev-image-prompt-specs.jsonl` | `项目开发/lookdev-prompts.md` |
| 单集资产图片提示词 | `剧集/<EP>/assets/image-prompt-specs.jsonl` | `剧集/<EP>/assets/image-prompts.md` |

前者是事实来源，后者只能由同一生命周期状态的规格和配方重新生成；候选规格只能派生候选
Markdown，已接受规格才可派生生产母版。不得让手改 Markdown 反向成为资产事实。
项目工具可用时使用其发布生命周期；独立运行时直接写当前阶段文件，但不得用半成品覆盖当前版本。

## 验收

```text
python3 {技能目录}/scripts/image_prompt_check.py <当前批次-specs.jsonl>
python3 {技能目录}/scripts/selftest.py
```

结构检查覆盖绑定、reference slot/order、局部编辑必填项、文字政策冲突和 provider 字段泄漏。
内容质量仍需按照 [审查量表](references/review-and-fixtures.md) 以来源证据复核。
