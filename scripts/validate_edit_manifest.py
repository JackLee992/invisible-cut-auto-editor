#!/usr/bin/env python3
"""Validate an Invisible Cut edit manifest.

The script keeps the manifest contract lightweight so Codex can generate it
quickly, then use the report to catch missing rationale before touching FCP.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


REQUIRED_TOP_LEVEL = ("project", "brief", "assets", "sections", "decisions")
REQUIRED_DECISION_FIELDS = (
    "id",
    "section",
    "source_clip",
    "in",
    "out",
    "timeline_start",
    "principle",
    "rationale",
)
KNOWN_PRINCIPLES = {
    "anticipation",
    "beat_variation",
    "cross_cut",
    "decelerate",
    "geography_reset",
    "hold_emotion",
    "hold_performance",
    "impact",
    "information_setup",
    "insert_bridge",
    "lyric_alignment",
    "motion_cut",
    "music_support",
    "new_information",
    "orientation",
    "preserve_options",
    "reaction",
    "reaction_over_line",
    "remove_repetition",
    "review_marker",
    "room_tone",
    "rough_shape",
    "silence",
    "sound_accent",
    "sound_bridge",
    "subtext",
    "suspense_extension",
    "time_compression",
}


EXAMPLE = {
    "project": {
        "name": "Example Rough Cut",
        "frame_rate": 24,
        "target_runtime_seconds": 5,
    },
    "brief": {
        "intent": "Create curiosity, then clarify the emotional turn.",
        "audience": "Mobile social viewers",
        "delivery": "9:16 rough cut",
    },
    "assets": [
        {
            "id": "clip_001",
            "path": "/absolute/path/to/source.mov",
            "role": "video",
            "description": "Opening statement and listener reaction",
            "shot_scale": "medium",
            "usable": True,
        },
        {
            "id": "music_001",
            "path": "/absolute/path/to/music.wav",
            "role": "music",
            "description": "Sparse pulse bed",
            "usable": True,
        },
    ],
    "sections": [
        {
            "id": "hook",
            "purpose": "Establish stakes and pull attention to the listener.",
            "target_seconds": 8,
        }
    ],
    "decisions": [
        {
            "id": "d001",
            "section": "hook",
            "source_clip": "clip_001",
            "in": 1.2,
            "out": 5.8,
            "timeline_start": 0,
            "video_action": "appendEdit",
            "audio_action": "l-cut",
            "principle": "reaction_over_line",
            "rationale": "The listener reaction reveals the emotional shift.",
            "mcp_plan": ["appendEdit", "addMarker"],
        }
    ],
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def as_list(value: Any, field: str) -> list[Any]:
    if not isinstance(value, list):
        fail(f"`{field}` must be a list")
    return value


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"file not found: {path}")
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}")
    if not isinstance(data, dict):
        fail("manifest must be a JSON object")
    return data


def validate_manifest(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for field in REQUIRED_TOP_LEVEL:
        if field not in data:
            errors.append(f"missing top-level field `{field}`")

    if errors:
        return errors, warnings

    assets = as_list(data["assets"], "assets")
    sections = as_list(data["sections"], "sections")
    decisions = as_list(data["decisions"], "decisions")

    asset_ids: set[str] = set()
    for index, asset in enumerate(assets):
        if not isinstance(asset, dict):
            errors.append(f"asset #{index + 1} must be an object")
            continue
        asset_id = asset.get("id")
        if not isinstance(asset_id, str) or not asset_id.strip():
            errors.append(f"asset #{index + 1} missing string `id`")
            continue
        if asset_id in asset_ids:
            errors.append(f"duplicate asset id `{asset_id}`")
        asset_ids.add(asset_id)
        if "path" not in asset and asset.get("role") != "generated":
            warnings.append(f"asset `{asset_id}` has no `path`")

    section_ids: set[str] = set()
    for index, section in enumerate(sections):
        if not isinstance(section, dict):
            errors.append(f"section #{index + 1} must be an object")
            continue
        section_id = section.get("id")
        if not isinstance(section_id, str) or not section_id.strip():
            errors.append(f"section #{index + 1} missing string `id`")
            continue
        if section_id in section_ids:
            errors.append(f"duplicate section id `{section_id}`")
        section_ids.add(section_id)
        if not section.get("purpose"):
            warnings.append(f"section `{section_id}` has no purpose")

    decision_ids: set[str] = set()
    total_runtime = 0.0
    last_timeline_start = -1.0
    beat_locked_count = 0

    for index, decision in enumerate(decisions):
        label = f"decision #{index + 1}"
        if not isinstance(decision, dict):
            errors.append(f"{label} must be an object")
            continue

        decision_id = decision.get("id")
        if isinstance(decision_id, str) and decision_id:
            label = f"decision `{decision_id}`"
            if decision_id in decision_ids:
                errors.append(f"duplicate decision id `{decision_id}`")
            decision_ids.add(decision_id)

        for field in REQUIRED_DECISION_FIELDS:
            if field not in decision:
                errors.append(f"{label} missing `{field}`")

        section_id = decision.get("section")
        if section_id and section_id not in section_ids:
            errors.append(f"{label} references unknown section `{section_id}`")

        source_clip = decision.get("source_clip")
        if source_clip and source_clip not in asset_ids:
            errors.append(f"{label} references unknown source_clip `{source_clip}`")

        try:
            start = float(decision.get("in"))
            end = float(decision.get("out"))
            timeline_start = float(decision.get("timeline_start"))
        except (TypeError, ValueError):
            errors.append(f"{label} has non-numeric in/out/timeline_start")
            continue

        if start < 0 or end < 0 or timeline_start < 0:
            errors.append(f"{label} has negative timing")
        if end <= start:
            errors.append(f"{label} has out <= in")
        duration = max(0.0, end - start)
        total_runtime += duration
        if duration < 0.25:
            warnings.append(f"{label} is shorter than 0.25s; verify this is intentional")
        if timeline_start < last_timeline_start:
            warnings.append(f"{label} timeline_start is earlier than the previous decision")
        last_timeline_start = timeline_start

        principle = decision.get("principle")
        if principle not in KNOWN_PRINCIPLES:
            warnings.append(f"{label} uses unknown principle `{principle}`")

        rationale = str(decision.get("rationale", "")).strip()
        if len(rationale) < 12:
            warnings.append(f"{label} rationale is too thin")

        mcp_plan = decision.get("mcp_plan", [])
        if mcp_plan and not isinstance(mcp_plan, list):
            errors.append(f"{label} `mcp_plan` must be a list when present")

        if principle in {"beat_variation", "music_support", "lyric_alignment"}:
            beat_locked_count += 1

    if decisions and beat_locked_count == len(decisions):
        warnings.append("all decisions are music/beat-led; verify story logic is not being outsourced to music")

    target_runtime = data.get("project", {}).get("target_runtime_seconds")
    if isinstance(target_runtime, (int, float)) and target_runtime > 0:
        drift = abs(total_runtime - float(target_runtime))
        if drift > max(3.0, target_runtime * 0.15):
            warnings.append(
                f"sum of source durations is {total_runtime:.2f}s vs target {target_runtime:.2f}s; explain or revise"
            )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", help="Path to edit_manifest.json")
    parser.add_argument("--example", action="store_true", help="Print an example manifest and exit")
    args = parser.parse_args()

    if args.example:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return 0

    if not args.manifest:
        parser.error("manifest path required unless --example is used")

    data = load_manifest(Path(args.manifest))
    errors, warnings = validate_manifest(data)

    print("Invisible Cut manifest validation")
    print(f"- assets: {len(data.get('assets', []))}")
    print(f"- sections: {len(data.get('sections', []))}")
    print(f"- decisions: {len(data.get('decisions', []))}")

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"- {warning}")

    if errors:
        print("\nErrors:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("\nOK: manifest is structurally valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
