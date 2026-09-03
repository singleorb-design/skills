#!/usr/bin/env python3
"""Verify the public contract of the lightweight micro-drama skill."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT.parent / ".claude/workflows/ai-micro-drama.js"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read(relative_path: str) -> str:
    path = ROOT / relative_path
    require(path.is_file(), f"missing file: {relative_path}")
    return path.read_text(encoding="utf-8")


def main() -> int:
    skill = read("SKILL.md")
    templates = read("references/output-templates.md")
    protocol = read("references/multi-agent-protocol.md")

    for phrase in (
        "中文 3D",
        "横向 16:9",
        "人物冲突",
        "结尾反转",
        "不使用 JSONL",
        "推进",
        "单步调试",
        "Seedance 2.5",
        "5–15 秒",
        "3–6 秒",
        "分镜镜头不等于生成段",
        "2–5 个镜头节拍",
        "视频入参只引用",
        "不再把场景参考图或场景多视图放进视频 Prompt",
    ):
        require(phrase in skill, f"SKILL.md missing user contract: {phrase}")

    for filename in (
        "01-创意简报.md",
        "03-完整剧本.md",
        "04-角色场景与动作空间.md",
        "06-分镜与运镜设计.md",
        "07-故事板图片提示词.md",
        "08-即梦视频提示词.md",
        "09-终检报告.md",
    ):
        require(filename in templates, f"template missing deliverable: {filename}")

    for phrase in (
        "故事板图片 Prompt",
        "故事板画面",
        "单张横向 16:9",
        "无排版",
        "动作开始前",
        "实际选定",
        "没有实际选定的故事板画面",
        "不得生成 08-即梦视频提示词.md",
        "@故事板画面",
        "不使用：场景参考图、场景多视图、声音参考",
        "关键台词必须逐字写出",
        "关键台词覆盖检查",
        "剧本原句",
        "承载生成段",
        "角色同期说出",
        "后期配音",
        "动作常识演练",
        "空间边界因果检查",
        "不得跨越关闭的门",
        "边界动作分段",
        "镜头固定在同一侧",
        "下一段再开门",
        "资产提示词不算实际资产",
    ):
        require(phrase in templates, f"template missing production contract: {phrase}")

    for phrase in (
        "创意导演",
        "编剧",
        "剧本审读",
        "制作设计师",
        "分镜导演",
        "故事板画面师",
        "Seedance 提示词师",
    ):
        require(phrase in protocol, f"protocol missing role: {phrase}")

    for phrase in ("支持子 Agent", "不支持子 Agent", "交接物", "只推进一个阶段"):
        require(phrase in protocol, f"protocol missing host-neutral rule: {phrase}")

    require("JSONL" not in templates, "user-facing templates must not expose JSONL")
    require("【0–x秒】" not in templates, "Seedance template must not use a coarse time placeholder")
    require("【x–y秒】" not in templates, "Seedance template must not use a coarse time placeholder")
    require("【0–2秒】" not in templates, "Seedance template must not force fixed micro-beats")
    require("【2–4秒】" not in templates, "Seedance template must not force fixed micro-beats")
    require("四宫格" in templates, "storyboard template must reject contact sheets")
    require("九宫格" in templates, "storyboard template must reject contact sheets")
    require("@声音参考" not in templates, "final Jimeng template must not use an audio reference")
    require("@当前场景版本多视图" not in templates, "templates must not use scene multiview as the default")
    require("@{当前场景版本参考图}" in templates, "storyboard template must use scene reference image")
    for legacy_term in ("@首帧图", "【参考锚定】", "开始状态：", "结束状态：", "起止状态"):
        require(legacy_term not in templates, f"all-powerful reference template must not use {legacy_term}")

    workflow = WORKFLOW.read_text(encoding="utf-8")
    active_documents = {
        "SKILL.md": skill,
        "references/output-templates.md": templates,
        "references/multi-agent-protocol.md": protocol,
        "references/seedance25-wanwusheng-prompt-strategy.md": read("references/seedance25-wanwusheng-prompt-strategy.md"),
        ".claude/workflows/ai-micro-drama.js": workflow,
    }
    for filename, content in active_documents.items():
        require("07-Seedance导演化生成段.md" not in content, f"legacy direct-to-video file remains: {filename}")
        require("08-制作清单.md" not in content, f"legacy standalone checklist remains: {filename}")
        for legacy_term in ("@首帧图", "【参考锚定】", "开始状态：", "结束状态：", "起止状态"):
            require(legacy_term not in content, f"all-powerful reference workflow must not use {legacy_term}: {filename}")
        if filename in ("SKILL.md", "references/seedance25-wanwusheng-prompt-strategy.md", ".claude/workflows/ai-micro-drama.js"):
            for forbidden in ("镜头确实需要离开故事板机位", "镜头需要展示画外空间时才增加", "才补@当前场景版本多视图", "才补当前场景版本多视图"):
                require(forbidden not in content, f"final video prompt must not allow scene fallback: {filename}: {forbidden}")
            require("视频入参只能" in content or "入参只" in content, f"final video input boundary missing: {filename}")

    for phrase in (
        "STORYBOARD_IMAGE_SCHEMA",
        "storyboardImage",
        "07-故事板图片提示词.md",
        "08-即梦视频提示词.md",
        "storyboardImages",
        "没有实际选定的故事板画面",
        "@故事板画面",
    ):
        require(phrase in workflow, f"workflow missing storyboard gate: {phrase}")

    require(
        not (ROOT / "06a-关键帧图片故事板.md").exists(),
        "legacy image-storyboard artifact must not return",
    )

    for filename in (
        "01-创意简报.md",
        "02-故事节拍.md",
        "03-完整剧本.md",
        "04-角色场景与动作空间.md",
        "05-视觉资产提示词.md",
        "06-分镜与运镜设计.md",
        "07-故事板图片提示词.md",
        "08-即梦视频提示词.md",
        "08-制作清单.md",
        "09-终检报告.md",
    ):
        require(not (ROOT / filename).exists(), f"production artifact must live under projects/: {filename}")
    print("ai-micro-drama self-test passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
