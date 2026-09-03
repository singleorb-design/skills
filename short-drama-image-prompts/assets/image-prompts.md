# `image-prompts.md` 可复制输出模板

此文件由同一生命周期状态的规格和配方 `hash` 生成。候选规格只能导出候选 Prompt，不得标成
“已覆盖”或生产母版；只复制引用块内的通用提示词。不要手写供应商参数。

```markdown
# EP<编号> · 资产图片提示词

> 生命周期：`candidate | accepted`
> 来源：`image-prompt-specs.jsonl` 对应状态快照 `<hash>`
> 配方：`<recipe>@<version>` · 当前文本 `<hash>`
> 范围：本文件仅提供提示词，不触发媒体服务

## <中文资产名> · <中文用途说明>

- **内部规格**：`IMG-<id>`（仅供追踪，不作为可复制 Prompt 内容）
- **绑定**：<中文资产名 + 中文造型/视角/状态说明；不要裸露 CHAR/LOOK/LOC/VIEW/PROP/PSTATE 内部 ID>
- **用途**：<后续复用目标>
- **上游生命周期**：<candidate | accepted；accepted 规格不得绑定 candidate 资产>
- **参考图用途**：`<slot_id / order / reference>` 只决定 `<role / may_control>`；不得导入 `<must_not_control>`；检查状态 `<observation ref | unverified + risks>`；无参考则写“无”
- **文字来源政策**：`exact_readable | graphic_only | no_readable_text | pending_creator_text`
- **本次呈现**：`readable | symbolic | blank | postproduction`（附 source → treatment 映射）
- **注意**：<未阻断的警告 / 创作者明确调整；无则写“无”>

### 可复制通用提示词

> <自然中文正文。用途/主体与区分性锚点在前，状态、构图、空间/尺度、材质/光线、背景、文字政策、保持/排除依次展开。不要出现字段名、hash、内部资产 ID、审查话术或生成历史。>

### 变体/编辑说明

- **相对基准**：<基础版本；非变体可省略>
- **变化**：<看得见的变化；无则省略>
- **必须保持**：<`preserve_set`；非局部修改可简写或省略>
- **连续性影响**：<已接受的绑定 / 无；非局部修改可省略>

---
```

每个资产或版本独立一节；不要把多个互相冲突的造型、观察方向或状态合成一个可复制段落。整集覆盖表必须
逐项写明 `candidate | accepted | blocked | 未覆盖`，并为非 accepted 项写阻断原因或后续触发条件。
若该文件与规格 `hash` 不一致，先按 `restore | adopt` 流程预览将要恢复或采用的内容。
