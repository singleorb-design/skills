# 项目资产治理与发布

本文件在处理项目内资产、creator acceptance、发布或跨集影响时读取。它补充 `SKILL.md`，
但不改变专项资料的所有权：剧本语义归 `short-drama-write`，镜头边界归
`short-drama-storyboard`，图片提示词归 `short-drama-image-prompts`。

## 项目输入与制作形态

本 skill 可以独立运行；存在 `short-drama.json` 且项目工具可用时，读取 `status` 并使用其
目录布局、语言与发布生命周期。项目工具缺失不阻断基于直接输入的资产拆解。

项目内的 `creator_authority.visual_direction` 和 `production_profile` 必须是 `accepted` 才能
作为生产约束。它们决定同一资产可通过哪些视觉通道识别：例如剪影、面部结构、比例、材质或
色块；但不得借此补写剧情未给的身份、地理、持物、可读文字或故事状态。

未设置时向创作者提出选择，不从对话记忆或默认审美补造。独立输入中的制作约束仅是候选，
除非创作者明确接受，否则不要写成项目级事实。

## Creator acceptance

向创作者展示当前批次的决定，而不是只交付清单，顺序如下：

1. `reuse`：为何是同一资产，现有版本怎样覆盖本次事实；
2. `new_variant`：base 保持什么、差异是什么、原因和有效范围；
3. `new_asset`：不能复用的持久区分证据；
4. `unresolved`：原文证据、候选和不同选择的下游影响；
5. 连续性 delta 与跨集 outgoing，以及会 stale 的直接依赖产物。

创作者可接受、拒绝、改名、合并、拆分或暂缓。`creator_acceptance` 是独立事实：
抽取完成、结构校验通过或 reviewer 结论都不能替代它。

- 接受前记录只能是 `proposed_binding`，或保持 `unresolved`；
- 已接受身份/变体发布后才可生成 `accepted_binding`；
- 全链预览可输出待确认候选，但不得伪造决定或将其交付给下游。

## 发布、派生文本与影响范围

发布至 `设定集/*.jsonl` 与 `剧集/<EP>/assets/{occurrences,decisions,continuity}.jsonl`。
每个 JSONL 首行的 `sources` 声明上游快照；记录引用使用 `src`、稳定 `record_id` 和必要的
`field`。引用形状与内联快照规则见 [阶段契约](stage-contract.md#跨产物引用)。

项目工具可用时使用 `publish` 原子发布并声明直接输入。修改资产后，只列出直接读取该 ID 或
variant 的图片提示词、镜头或 review，由各自 owner 按需刷新；不要重写无关资产、剧本或
下游派生物。

## 完成边界

当前范围完成的最低条件：来源与引用可解析；每个 occurrence 有四类决定之一；未决项保持未决；
身份与变体的边界有证据；连续性能从 incoming 交接到 outgoing；新增、复用、变体和 delta
都已被创作者接受。

结构检查不等于语义审查或交付 verdict。需要内容 verdict 时使用 `short-drama-review`；
不将审查、图片提示词、分镜或外部媒体生成作为资产批次的隐式前置或自动后续动作。
