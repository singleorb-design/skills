#!/usr/bin/env python3
"""Offline self-test for the standalone image-prompt checker."""

from __future__ import annotations

import copy
import sys
from typing import Any

from image_prompt_check import SKILL_ROOT, ValidationError, load_jsonl, validate_records

MINIMUM_PYTHON = (3, 10)
if sys.version_info < MINIMUM_PYTHON:
    raise SystemExit("selftest.py requires Python 3.10 or newer")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def fail(records: list[dict[str, Any]], sources: dict[str, dict[str, Any]], marker: str) -> None:
    try:
        validate_records(records, sources)
    except ValidationError as exc:
        require(marker in str(exc), f"expected {marker!r}, got {exc!s}")
    else:
        raise AssertionError(f"expected failure containing {marker!r}")


def expanded(ref: dict[str, Any], sources: dict[str, dict[str, Any]]) -> dict[str, Any]:
    entry = sources[ref["src"]]
    inline = {key: entry[key] for key in ("owner", "artifact", "hash")}
    inline.update({key: value for key, value in ref.items() if key != "src"})
    return inline


def main() -> int:
    sources, records = load_jsonl(SKILL_ROOT / "examples/minimal-image-prompt-specs.jsonl")
    require(validate_records(records, sources)["specs"] == 1, "valid fixture count")
    require(len(sources) == 3, "fixture declares its upstream snapshots once")

    duplicate = [records[0], copy.deepcopy(records[0])]
    fail(duplicate, sources, "duplicate spec_id")

    bad_order = copy.deepcopy(records)
    bad_order[0]["reference_bindings"].append(copy.deepcopy(bad_order[0]["reference_bindings"][0]))
    fail(bad_order, sources, "duplicate slot_id")

    leaked = copy.deepcopy(records)
    leaked[0]["provider"] = "example"
    fail(leaked, sources, "provider execution fields")

    missing_character_sheet_terms = copy.deepcopy(records)
    missing_character_sheet_terms[0]["generic_prompt"] = "年轻女性角色林岚，深蓝雨衣，中性背景。"
    fail(
        missing_character_sheet_terms,
        sources,
        "character_sheet generic_prompt missing required production-sheet terms",
    )

    english_prompt = copy.deepcopy(records)
    english_prompt[0]["generic_prompt"] += " cinematic portrait"
    fail(english_prompt, sources, "generic_prompt must use Chinese only")

    nested_provider = copy.deepcopy(records)
    nested_provider[0]["reference_bindings"][0]["provider"] = "example"
    fail(nested_provider, sources, "reference_bindings[0].provider")

    nested_secret = copy.deepcopy(records)
    nested_secret[0]["asset_binding"]["credentials"] = {"token": "not-safe"}
    fail(nested_secret, sources, "asset_binding.credentials")

    undeclared = copy.deepcopy(records)
    undeclared[0]["asset_binding"]["identity_ref"]["src"] = "no-such-source"
    fail(undeclared, sources, "REF_SRC_IS_NOT_DECLARED")

    unbound = copy.deepcopy(records)
    del unbound[0]["source_refs"][0]["src"]
    fail(unbound, sources, "REF_HAS_NO_UPSTREAM_BINDING")

    accepted_from_candidate = copy.deepcopy(records)
    accepted_from_candidate[0]["status"] = "accepted"
    accepted_from_candidate[0]["asset_binding"]["source_lifecycle"] = "candidate"
    fail(accepted_from_candidate, sources, "accepted spec cannot bind candidate upstream assets")

    readable_without_text = copy.deepcopy(records)
    readable_without_text[0]["text_handling"] = {
        "source_mode": "exact_readable",
        "render_treatment": {"mode": "readable", "surface": "屏幕"},
    }
    fail(readable_without_text, sources, "exact_text must be non-empty text")

    graphic_only_as_readable = copy.deepcopy(records)
    graphic_only_as_readable[0]["text_handling"] = {
        "source_mode": "graphic_only",
        "render_treatment": {"mode": "readable", "surface": "纸面", "exact_text": "评级结果"},
    }
    fail(graphic_only_as_readable, sources, "graphic_only source text must use symbolic treatment")

    three_d_without_boundary = copy.deepcopy(records)
    three_d_without_boundary[0]["production_context"] = {
        "mode": "3d_animation",
        "profile_ref": {"src": "characters", "record_id": "PROFILE-3D"},
    }
    fail(three_d_without_boundary, sources, "3d_animation character_sheet missing digital-character boundary terms")

    location_without_layout_contract = copy.deepcopy(records)
    location_without_layout_contract[0]["purpose"] = "location_plate"
    fail(location_without_layout_contract, sources, "location_plate requires layout_contract")

    scene_sheet_without_panels = copy.deepcopy(records)
    scene_sheet_without_panels[0]["purpose"] = "location_plate"
    scene_sheet_without_panels[0]["layout_contract"] = {
        "mode": "scene_design_sheet",
        "reuse_reason": "供后续反打镜头复用大厅地理",
        "panels": {"C1": "主视觉"},
    }
    fail(scene_sheet_without_panels, sources, "scene_design_sheet requires C1/C2/C3/C4/layout panels")

    valid_three_d = copy.deepcopy(records)
    valid_three_d[0]["production_context"] = {
        "mode": "3d_animation",
        "profile_ref": {"src": "characters", "record_id": "PROFILE-3D"},
    }
    valid_three_d[0]["generic_prompt"] += "同一虚构数字角色，非真人照片，3D CG 动画生产设定板。"
    require(validate_records(valid_three_d, sources)["specs"] == 1, "valid 3d character sheet")

    valid_scene_sheet = copy.deepcopy(records)
    valid_scene_sheet[0]["purpose"] = "location_plate"
    valid_scene_sheet[0]["layout_contract"] = {
        "mode": "scene_design_sheet",
        "reuse_reason": "供后续反打镜头复用大厅地理",
        "panels": {
            "C1": "主视觉",
            "C2": "侧面空间",
            "C3": "材质细节",
            "C4": "功能区域",
            "layout": "高位三分之四空间布局",
        },
    }
    require(validate_records(valid_scene_sheet, sources)["specs"] == 1, "valid scene design sheet")

    # Projects released before the sources declaration write the snapshot inline on
    # every reference; both forms resolve to the same upstream binding.
    inline = copy.deepcopy(records)
    binding = inline[0]["asset_binding"]
    binding["identity_ref"] = expanded(binding["identity_ref"], sources)
    binding["variant_ref"] = expanded(binding["variant_ref"], sources)
    inline[0]["source_refs"] = [expanded(ref, sources) for ref in inline[0]["source_refs"]]
    for slot in inline[0]["reference_bindings"]:
        slot["artifact_ref"] = expanded(slot["artifact_ref"], sources)
    require(validate_records(inline, {})["specs"] == 1, "inline snapshots resolve without sources")

    print("20 self-tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
