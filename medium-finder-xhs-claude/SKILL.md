---
name: medium-finder-xhs-claude
description: Find high-quality Medium articles and generate  Xiaohongshu-style content (long-form, high-conversion) using browser session.
---

# Medium Finder XHS

## Rules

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


---

## Workflow

### 0. Pick Topic

Randomly select one topic from this fixed pool:
`[career, personal growth, psychology, relationships, lifestyle]`
(对应中文：职场 / 成长 / 心理 / 关系 / 生活方式)

Use the selected topic as `<topic>` in Step 1's search query.
No user input needed. No internet lookup needed.

---

### 1. Search (via chrome-relay)

Navigate to:
`https://medium.com/search?q=<topic>`

Wait for results to load. Collect 3 article URLs from the search results page.
Only collect URLs pointing to actual articles (format: `medium.com/@*/` or `medium.com/*/`), skip tag/collection/profile pages.

---

### 2. Filter (title-based)

Keep candidates matching ≥2:

- contrarian / uncomfortable truth
- emotional tension
- structured thinking
- quotable insights
- life transition

---

### 3. Score (0–10)

- Emotion (0–3)
- Insight (0–3)
- Virality (0–2)
- Structure (0–2)

Select the highest-scoring article automatically

---

### 4. Open & Load

- Open article using chrome-relay
- Scroll until fully loaded
- Ensure full content is visible

**404 / Failure Handling:**
If the article returns 404, paywall-only content, or fails to load after one scroll attempt:
- Mark this URL as failed, do NOT retry it
- Return to Step 3's ranked list and pick the next highest-scoring URL
- Repeat until a valid article loads
- If all candidates are exhausted, restart from Step 1 with a different topic

---

### 5. Extract Content

- Extract main `<article>` content only
- Remove:
    - comments
    - recommendations
    - footer / navigation
    - ads

---

### 6. Deep Understanding (Critical Step)

Extract:

- Core idea (1 sentence)
- Main conflict/tension
- Target audience
- 3–5 key arguments
- Potential “quote-worthy” lines

---

### 7. Generate Xiaohongshu Content (Core)

## 🎯 Hard Requirements

- Total length: 1200–1600 Chinese characters, distributed evenly across pages
- content_pages: MUST be an array of 5–7 SEPARATE strings — one per page
  - STRICTLY FORBIDDEN to merge multiple pages into one array element
  - `content` field = all pages joined with `\n\n` (do NOT generate independently)
- Language: Simplified Chinese ONLY — zero English words
- MUST feel like a native Chinese creator wrote it, not a translation

---
## Title Generation（新增）
标题必须满足：
长度：18–28 个中文字符
必须包含「情绪 + 反常识 / 冲突」
必须让人产生点击欲（但不低俗）
必须像真实小红书用户写的，而不是总结句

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

### Page 7: Ending — 收尾升华

- 用一句有力的话收尾，让读者回味
- 不要引导评论，不要问互动问题
- 句式参考：`"从今天起，你可以试试…"` / `"这件事，只有你自己知道答案。"`

---

## ✍️ Writing Style

- Short sentences (MANDATORY) — no sentence exceeds 20 characters
- Strong rhythm — frequent line breaks, never more than 3 lines per paragraph
- Emotional + rational balance — feel something, then learn something
- Oral / conversational — write like you're talking to a friend, not presenting
- Insight-driven — every page must have one line worth screenshotting

---

## 💥 Must Include

- At least 3 screenshot-worthy quote lines
- At least 1 emotional resonance moment (reader thinks "this is so me")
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

---

## 🏷 Tag Generation Rules

Generate 5–8 tags including:

- Domain: (growth, career, mindset)
- Emotion: (anxiety, clarity)
- Audience: (young professionals, freelancers)
- Trending: (self-improvement, life thinking)

---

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