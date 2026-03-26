# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This skill instructs the OpenClaw agent to find Medium articles via browser, read full content, translate to Chinese, and generate Xiaohongshu-ready content. No Python automation pipeline — the agent does all browsing and generation natively.

## What's here

```
scripts/score_candidates.py   # Optional utility: rank a JSON array of candidates
content/                      # Output directory (gitignored): translations + XHS JSON
logs/                         # Execution logs (gitignored)
SKILL.md                      # Agent instructions (the main file)
```

## score_candidates.py

Standalone ranker for a pre-collected JSON array. Input items need `title`, `signals`, `scores` fields. Normalizes and sums to a 10-point total, sorts descending.

```bash
python3 scripts/score_candidates.py candidates.json
# or via stdin:
echo '[...]' | python3 scripts/score_candidates.py
```

## Output format

The agent saves two files per run:
- `content/translation_TIMESTAMP.md` — full Chinese translation of the article
- `content/xhs_TIMESTAMP.json` — XHS-ready JSON with `content_pages` for text-image generation
