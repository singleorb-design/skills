#!/usr/bin/env python3
"""Score and rank Medium article candidates for Xiaohongshu rewriting.

Input: JSON array from stdin or file path argument.
Each item may include:
- title
- link
- reason
- quotes (list[str])
- signals (list[str])  # e.g. ["反常识观点", "情绪冲突"]
- xhs_style
- scores {emotion, reversal, rewrite, viral}

The script normalizes scores, totals them to 10, sorts descending,
and prints stable JSON for downstream use.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

VALID_SIGNALS = {
    "反常识观点",
    "情绪冲突",
    "可拆金句",
    "有方法论/步骤",
    "有方法论",
    "有人生转折",
}


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def load_items() -> list[dict]:
    if len(sys.argv) > 1:
        return json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    raw = sys.stdin.read().strip()
    if not raw:
        raise SystemExit('Provide JSON array via stdin or file path argument.')
    return json.loads(raw)


def normalize_item(item: dict) -> dict:
    scores = item.get('scores') or {}
    emotion = clamp(float(scores.get('emotion', 0)), 0, 3)
    reversal = clamp(float(scores.get('reversal', 0)), 0, 3)
    rewrite = clamp(float(scores.get('rewrite', 0)), 0, 2)
    viral = clamp(float(scores.get('viral', 0)), 0, 2)
    total = round(emotion + reversal + rewrite + viral, 1)

    signals = [s for s in (item.get('signals') or []) if s in VALID_SIGNALS]
    quotes = [q.strip() for q in (item.get('quotes') or []) if str(q).strip()][:3]

    return {
        'title': item.get('title', '').strip(),
        'link': item.get('link', '').strip(),
        'xhs_style': item.get('xhs_style', '').strip(),
        'reason': item.get('reason', '').strip(),
        'signals': signals,
        'quotes': quotes,
        'score': total,
        'score_breakdown': {
            'emotion': emotion,
            'reversal': reversal,
            'rewrite': rewrite,
            'viral': viral,
        },
    }


def main():
    items = [normalize_item(x) for x in load_items()]
    items.sort(key=lambda x: (x['score'], len(x['signals']), len(x['quotes'])), reverse=True)
    print(json.dumps(items, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
