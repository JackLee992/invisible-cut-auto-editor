# SpliceKit MCP Workflow

Use this reference when the user wants Codex to control Final Cut Pro or generate an edit that can be executed through SpliceKit MCP.

## Local Assumptions

- SpliceKit repo: `/Users/jacklee/develop/daillyTasks/SpliceKit`
- Patched Final Cut Pro: `/Users/jacklee/Applications/SpliceKit/Final Cut Pro.app`
- MCP Python: `/Users/jacklee/.venvs/splicekit-mcp/bin/python`
- MCP server: `/Users/jacklee/develop/daillyTasks/SpliceKit/mcp/server.py`
- JSON-RPC bridge: `127.0.0.1:9876`

## Operating Rules

- Use direct SpliceKit MCP, JSON-RPC, ObjC, or FCPXML paths.
- Do not use AppleScript, Accessibility clicking, keyboard simulation, or mouse automation for timeline edits.
- Prefer manifest or FCPXML assembly when creating a new timeline.
- Use MCP for inspection, refinement, markers, trims, retimes, effects, roles, and verification.
- Capture timeline/viewer screenshots when the task changes visual layout, titles, effects, continuity, or pacing.

## Readiness Check

From the SpliceKit repo:

```bash
make mcp-doctor
```

If the bridge is not listening:

```bash
open "/Users/jacklee/Applications/SpliceKit/Final Cut Pro.app"
```

Then verify:

```bash
echo '{"jsonrpc":"2.0","method":"system.version","id":1}' | nc 127.0.0.1 9876
```

## Recommended Execution Path

1. Inspect state:
   - `bridge_status()`
   - `open_project(name)` if needed
   - `get_timeline_clips()`
   - `capture_timeline()` for layout-sensitive tasks
2. Create or validate an edit manifest:
   - Include `project`, `brief`, `assets`, `sections`, and `decisions`.
   - Run `scripts/validate_edit_manifest.py`.
3. Assemble:
   - Use FCPXML for deterministic new rough cuts.
   - Use MCP timeline actions for targeted modifications.
4. Mark rationale:
   - Add markers for scene function, uncertain choices, and review points.
   - Use marker names that include the principle, such as `reaction`, `time_compression`, or `geography_reset`.
5. Verify:
   - Read timeline clips again.
   - Use `verify_action()` after edits when available.
   - Capture timeline and viewer.
   - Compare result against the edit brief and decision cards.

## Common MCP Action Mapping

Use these as planning labels in a manifest, then translate them to available MCP calls:

- `appendEdit`: add source material in order for a rough cut.
- `insertEdit` or `overwriteEdit`: place selected clips, inserts, and cutaways.
- `blade` or `bladeAll`: split at cut points.
- `trimToPlayhead`, `trimStart`, `trimEnd`, `extendEditToPlayhead`: adjust duration.
- `addMarker`, `addTodoMarker`, `addChapterMarker`: leave rationale and review notes.
- `addTransition`: use sparingly and only when motivated.
- `retimeSlow50`, `retimeFast2x`, `freezeFrame`: use only with explicit story reason.
- `adjustVolumeUp`, `adjustVolumeDown`, `expandAudio`, `detachAudio`: support J/L cuts, bridges, and music shaping.
- `addBasicTitle`, `addCaption`: add labels or captions when the edit brief requires them.
- `exportXML`, `shareSelection`: hand off or render.

## Edit Manifest Shape

Minimal shape:

```json
{
  "project": {
    "name": "Example Rough Cut",
    "frame_rate": 24,
    "target_runtime_seconds": 60
  },
  "brief": {
    "intent": "Hold viewer curiosity through a short product story.",
    "audience": "Mobile social viewers",
    "delivery": "9:16 rough cut"
  },
  "assets": [
    {
      "id": "clip_001",
      "path": "/absolute/path/to/source.mov",
      "role": "video",
      "description": "Founder opening line",
      "shot_scale": "medium",
      "usable": true
    }
  ],
  "sections": [
    {
      "id": "hook",
      "purpose": "Create curiosity and establish stakes",
      "target_seconds": 8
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
      "rationale": "The listener's reaction carries the shift in trust.",
      "mcp_plan": ["appendEdit", "addMarker"]
    }
  ]
}
```

## Verification Checklist

Before claiming completion:

- The timeline exists and has the expected clips.
- The total runtime is close to the target or deviations are explained.
- Every major cut has a story or attention rationale.
- Audio does not pop, vanish, or fight dialogue.
- The viewer can track geography and causality.
- Markers identify review points.
- Captures or MCP verification confirm the edit took effect.
