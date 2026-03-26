# Medium Finder XHS 优化 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 修复 SKILL.md 中 JSON 非法、分页错误两个 bug，并重写写作风格指令以消除翻译腔。

**Architecture:** 单文件编辑任务，目标文件为 `SKILL.md`。分三个独立任务依次修改：Rules 区（JSON 规则）、Workflow 区（Step 0 选题 + Step 7 写作风格）、Output Format 区（分页说明）。

**Tech Stack:** Markdown 文件编辑，无代码依赖。

**Spec:** `docs/superpowers/specs/2026-03-25-medium-finder-xhs-optimization-design.md`

---

### Task 1：Rules 区 — 补充 JSON 合法性规则

**Files:**
- Modify: `SKILL.md` (Rules 区，第 8–17 行)

当前 Rules 区只有 `MUST output valid JSON`，太模糊。需要扩展为具体规则。

- [ ] **Step 1：替换 Rules 区**

将 Rules 区从：
```
- You MUST use chrome-relay for all browsing
- Do NOT use web search
- DO NOT ask the user for input
- Do NOT ask user to choose
- Always complete full pipeline automatically
- MUST output valid JSON
- MUST generate ≥1200 Chinese characters
- DO NOT translate directly (must rewrite)
```

改为：
```
- You MUST use chrome-relay for all browsing
- Do NOT use web search
- DO NOT ask the user for input
- Do NOT ask user to choose
- Always complete full pipeline automatically
- MUST output valid JSON:
  - All newlines inside strings MUST be escaped as `\n` — no literal newlines
  - Output MUST be bare JSON — do NOT wrap in markdown code fences (no ```json)
- MUST generate 1200–1600 Chinese characters total
- DO NOT translate directly — must rewrite in authentic Chinese internet style
- Language: Simplified Chinese only — no English words mixed in
```

- [ ] **Step 2：验证编辑**

读取 SKILL.md 确认 Rules 区更新正确，无遗漏。

---

### Task 2：Workflow 区 — 新增 Step 0 选题

**Files:**
- Modify: `SKILL.md` (Workflow 区，在 Step 1 之前插入)

- [ ] **Step 1：在 Step 1 之前插入 Step 0**

在 `## Workflow` 和 `### 1. Search (via chrome-relay)` 之间插入：

```markdown
### 0. Pick Topic

Randomly select one topic from this fixed pool:
`[职场, 成长, 心理, 关系, 生活方式]`

Use the selected topic as `<topic>` in Step 1's search query.
No user input needed. No internet lookup needed.

---
```

- [ ] **Step 2：更新 Step 1 搜索说明**

将 Step 1 的搜索查询从：
```
site:medium.com <topic> (contrarian OR "hard truth" OR lessons OR framework OR mindset OR psychology)
```
改为：
```
site:medium.com <topic> (lessons OR framework OR mindset OR psychology OR "life change" OR insight)
```
（移除 contrarian / hard truth 作为主要搜索词，不强制反常识方向）

- [ ] **Step 3：验证编辑**

读取 SKILL.md 确认 Step 0 已插入且 Step 1 搜索词已更新。

---

### Task 3：Step 7 写作风格全面重写

**Files:**
- Modify: `SKILL.md` (Step 7 及其下属的所有 section：Hard Requirements、Content Structure、Writing Style、Must Include、Strictly Forbidden)

这是改动最大的任务。将原有 Step 7 内容替换为新的写作指令。

- [ ] **Step 1：替换 Step 7 标题和 Hard Requirements**

将：
```markdown
### 7. Generate Xiaohongshu Content (Core)

## 🎯 Hard Requirements

- Total length: 1200–1600 Chinese characters
- content_pages: 5–7 pages
- Language: Simplified Chinese
- MUST feel like original writing (not translation)
```

改为：
```markdown
### 7. Generate Xiaohongshu Content (Core)

## 🎯 Hard Requirements

- Total length: 1200–1600 Chinese characters, distributed evenly across pages
- content_pages: MUST be an array of 5–7 SEPARATE strings — one per page
  - STRICTLY FORBIDDEN to merge multiple pages into one array element
  - `content` field = all pages joined with `\n\n` (do NOT generate independently)
- Language: Simplified Chinese ONLY — zero English words
- MUST feel like a native Chinese creator wrote it, not a translation
```

- [ ] **Step 2：替换 Content Structure（分页结构）**

将：
```markdown
## 🧠 Content Structure (MANDATORY)

### Page 1: Hook (Critical)

- Strong emotional tension or contrarian idea
- One sentence that breaks expectations
- Must trigger curiosity

---

### Page 2–5: Core Content

Each page must include:

- One key idea
- Explanation
- Real-life scenario or emotional context
- One punchline / quote

---

### Page 6: Insight Upgrade

- Elevate to a higher-level perspective
- Provide a broader cognitive takeaway

---

### Page 7: Ending + Engagement

- Ask a question or create resonance
- Encourage comments / saves
```

改为：
```markdown
## 🧠 Content Structure (MANDATORY)

### Page 1: Hook — 共鸣开场

- 用一句话触发情绪共鸣或悬念
- 让读者觉得"这说的就是我"
- 句式参考：`"你有没有过那种感觉——"` / `"说真的，我之前一直以为…"`

---

### Page 2–4: Core — 每页一个金句（共 3 页）

每页包含：
- 一个核心观点
- 具体生活场景说明（不能抽象）
- 一句金句 / 值得截图的话
- 句式参考：`"直到有一天，我才明白——"` / `"后来我发现，真正的问题不是…"`

---

### Page 5: Twist — 转折或升华

- 打破前面铺垫，给出反转或更深的视角
- 句式参考：`"但真相是…"` / `"你以为是 X，其实是 Y"`

---

### Page 6: Takeaway — 干货提炼

- 1–3 条读者可以收藏的结论
- 句式参考：`"记住这 3 句话：\n1. …\n2. …\n3. …"`

---

### Page 7: Ending — 互动收尾

- 问一个让人想在评论区回答的问题
- 句式参考：`"你有没有类似的经历？评论区告诉我。"`
```

- [ ] **Step 3：替换 Writing Style**

将：
```markdown
## ✍️ Writing Style

- Short sentences (MANDATORY)
- Strong rhythm (frequent line breaks)
- Emotional + rational balance
- Insight-driven (not generic motivation)
```

改为：
```markdown
## ✍️ Writing Style

- Short sentences (MANDATORY) — no sentence exceeds 20 characters
- Strong rhythm — frequent line breaks, never more than 3 lines per paragraph
- Emotional + rational balance — feel something, then learn something
- Oral / conversational — write like you're talking to a friend, not presenting
- Insight-driven — every page must have one line worth screenshotting
```

- [ ] **Step 4：替换 Must Include 和 Strictly Forbidden**

将：
```markdown
## 💥 Must Include

- At least 3 strong quote lines
- At least 2 contrarian statements
- At least 1 engaging question

---

## 🚫 Strictly Forbidden

- Direct translation
- Long paragraphs (>5 lines)
- Academic tone
- Empty or generic statements
```

改为：
```markdown
## 💥 Must Include

- At least 3 screenshot-worthy quote lines
- At least 1 emotional resonance moment (reader thinks "this is so me")
- At least 1 engaging question at the end
- At least 2 concrete life scenarios (specific, not abstract)

---

## 🚫 Strictly Forbidden

- ANY English words mixed into Chinese text (e.g. "cravings 是骗局", "salt水")
- Direct translation — every sentence must be rewritten in Chinese internet style
- Formal connectors: "一方面…另一方面", "由此可见", "综上所述"
- Passive voice: "被证明", "被认为"
- Long paragraphs (>3 lines)
- Academic tone or abstract statements without a concrete scene
- Empty motivational filler
```

- [ ] **Step 5：验证编辑**

读取 SKILL.md 完整内容，确认：
1. 新的 Content Structure 有 7 页正确定义（Page 1 / 2–4 / 5 / 6 / 7）
2. Strictly Forbidden 包含中英混用禁令
3. Must Include 没有强制要求 contrarian statements

---

### Task 4：Output Format — 修复分页说明和 JSON 示例

**Files:**
- Modify: `SKILL.md` (Output Format 区，第 170 行至文件末尾)

**注意：** Tag Generation Rules（第 159–167 行）保持不变，该区块是给 agent 的指令，使用英文没有问题。

**注意：** 当前 SKILL.md 的 Output Format 区存在一个预存 bug：第 172 行有 ` ```json ` 但文件在第 190 行直接以 `}` 结尾，没有对应的关闭 ` ``` `。本次替换会完整修复此问题。

- [ ] **Step 1：替换 Output Format 区（从第 170 行到文件末尾）**

将以下内容（从 `## 📦 Output Format` 到文件末尾，注意 ```json 代码块未关闭）：

```
## 📦 Output Format (STRICT)

```json
{
  "title": "Short, emotional, contrarian title",
  "content": "Full content (1200–1600 Chinese characters)",
  "content_pages": [
    "Page 1...",
    "Page 2...",
    "Page 3...",
    "Page 4...",
    "Page 5...",
    "Page 6...",
    "Page 7..."
  ],
  "tags": ["tag1", "tag2", "..."],
  "source": {
    "title": "Original article title",
    "link": "Original article URL"
  }
}
```
（文件在此处结束，```json 代码块未被关闭）

替换为：

```markdown
## 📦 Output Format (STRICT)

Output MUST be bare JSON — no markdown code fences, no extra text before or after.

Schema (for reference only — actual output has no code fence):

{
  "title": "短标题，情绪化，口语化",
  "content": "content_pages 所有页用 \\n\\n 拼接的完整正文（1200–1600 汉字）",
  "content_pages": [
    "第 1 页正文...",
    "第 2 页正文...",
    "第 3 页正文...",
    "第 4 页正文...",
    "第 5 页正文...",
    "第 6 页正文...",
    "第 7 页正文..."
  ],
  "tags": ["标签1", "标签2", "标签3", "标签4", "标签5"],
  "source": {
    "title": "原文标题",
    "link": "原文 URL"
  }
}

## ✅ Pre-Output Checklist (run before writing to disk)

1. content_pages has 5–7 elements, each is a standalone page — no merging
2. `content` field equals all content_pages elements joined with `\n\n` — not generated independently
3. No literal newlines inside any string value — all use `\n`
4. Output is bare JSON — no ``` wrapping
5. Style check (generation-time constraint, cannot be mechanically verified): no English words, no formal connectors, no passive voice
```

- [ ] **Step 2：最终全文验证**

读取完整 SKILL.md，从头到尾确认：
1. Step 0 存在，话题池正确
2. Rules 区包含 JSON 合法性具体规则
3. Step 7 写作结构为新的 7 页定义
4. Output Format 为裸 JSON 说明（无代码块包裹要求）
5. Pre-Output Checklist 存在

---
