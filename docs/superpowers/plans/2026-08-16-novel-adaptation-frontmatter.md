# Novel Adaptation Frontmatter Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 为 `novel-adaptation/SKILL.md` 添加 TraeX 可识别且触发场景完整的 YAML frontmatter。

**Architecture:** 仅在现有 Skill 文档顶部插入元数据，不调整正文或引用文件。使用仓库同级 Skill 的 `name` 与多行 `description` 格式，并通过结构校验器验证。

**Tech Stack:** Markdown、YAML frontmatter、Skill Creator 校验脚本

## Global Constraints

- 仅修改 `novel-adaptation/SKILL.md` 的文件头。
- 保持现有正文、标题和引用资料不变。
- 不修改工作区内其他已有未提交内容。
- 不创建 Git 提交。

---

### Task 1: 添加并验证 Frontmatter

**Files:**
- Modify: `novel-adaptation/SKILL.md:1`

**Interfaces:**
- Consumes: TraeX Skill 的 `SKILL.md` 发现约定
- Produces: `name: novel-adaptation` 与覆盖小说改编主要场景的 `description`

- [ ] **Step 1: 确认当前文件缺少 frontmatter**

Run: `sed -n '1,8p' novel-adaptation/SKILL.md`

Expected: 第一行是 `# Novel Adaptation Skill`，而不是 `---`。

- [ ] **Step 2: 添加最小 frontmatter**

在文件开头插入：

```yaml
---
name: novel-adaptation
description: >
  专业小说改编编剧 Skill。用于将小说、网络小说、短篇小说、小说章节或片段改编为微短剧、短剧、
  AI 漫剧、动漫剧本或影视剧本；也用于续写上一集、修改已有改编剧本，以及强化短剧节奏、冲突、
  悬念、反转、对白和视觉化表达。当用户提出小说改编、小说改剧本、小说改短剧、小说改漫剧、
  根据小说写短剧或 AI 漫剧等需求时使用。
---
```

- [ ] **Step 3: 验证文件头和正文边界**

Run: `sed -n '1,18p' novel-adaptation/SKILL.md`

Expected: frontmatter 被一对 `---` 包围，其后仍为原始标题 `# Novel Adaptation Skill`。

- [ ] **Step 4: 运行 Skill 结构校验**

Run: `python3 /Users/bytedance/.agents/skills/skill-creator/scripts/quick_validate.py /Users/bytedance/work/ai/skills/novel-adaptation`

Expected: 校验成功且进程退出码为 `0`。

- [ ] **Step 5: 检查变更范围**

Run: `git diff -- novel-adaptation/SKILL.md`

Expected: 仅显示文件首部新增 YAML frontmatter，原正文无其他变化。
