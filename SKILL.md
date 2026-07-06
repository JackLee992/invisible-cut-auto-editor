---
name: invisible-cut-auto-editor
description: Book-informed automatic video editing workflow based on Bobbie O'Steen's The Invisible Cut. Use when Codex needs to plan, assemble, refine, diagnose, or QA a Final Cut Pro timeline through SpliceKit MCP, FCPXML, edit manifests, beat cuts, scene cuts, dialogue cuts, rough cuts, invisible continuity edits, or Chinese requests such as 自动剪辑, 控制剪辑MCP, 剪辑拆书, 看不见的剪辑.
---

# Invisible Cut Auto Editor

## Overview

Use this skill to turn editing intent into an executable Final Cut Pro plan: analyze the scene purpose, make invisible-cut decisions, produce an edit manifest or FCPXML plan, execute through SpliceKit MCP when available, and verify the timeline.

The skill distills Bobbie O'Steen's `The Invisible Cut` into operational rules. Do not quote or reproduce the book. Use the book-derived heuristics as decision support for original edits.

## Quick Start

1. Clarify the edit brief: audience, platform, target runtime, source media, story spine, required audio/music/SFX, delivery format, and whether the user wants a rough cut or polished pass.
2. Inventory available material: clips, transcripts, audio stems, music, SFX, existing FCP project, FCPXML, or shot list.
3. Read the references needed for the task:
   - `references/invisible-cut-breakdown.md` for the book breakdown and editing principles.
   - `references/editing-decision-cards.md` for condition-to-action cards.
   - `references/splicekit-mcp-workflow.md` for Final Cut Pro and MCP execution details.
4. Build an edit manifest before touching the timeline when the task has more than a few cuts. Run `scripts/validate_edit_manifest.py <manifest.json>` before execution.
5. Execute with the least fragile path:
   - Prefer FCPXML or manifest-driven assembly for new rough cuts.
   - Use SpliceKit MCP for timeline inspection, selection, markers, blades, trims, retimes, role assignment, captions, and verification.
   - Use direct ObjC/MCP operations. Do not use AppleScript, keyboard simulation, or UI clicking.
6. Verify the result with timeline data and, when possible, viewer/timeline captures. Check story clarity, pacing, continuity, sound bridges, and whether cuts draw attention to themselves.

## Editing Workflow

### 1. Define Scene Function

For every scene or section, answer:

- What is the scene doing for the whole piece?
- What must the viewer understand, feel, or anticipate by the end?
- Whose point of view or sympathy should dominate?
- What information is new, repeated, hidden, or delayed?
- Where is the emotional high point, and where should the viewer be led next?

If this cannot be answered, add markers and notes before cutting. Automated cuts without scene function tend to become rhythm demos instead of edits.

### 2. Make The First Shape

Assemble long before fine trimming. Preserve strong performances, clear geography, and all potentially useful story beats. Avoid frame-level perfection in the first pass unless the user asked only for a micro-fix.

Use a rough-cut order such as:

1. Put the strongest story spine on the primary timeline.
2. Add reactions, inserts, cutaways, and bridge audio.
3. Add music only after the section works without it, unless the cut is explicitly music-led.
4. Mark uncertain cuts instead of over-solving them immediately.

### 3. Apply Invisible-Cut Priorities

Rank decisions in this order unless the user gives a stronger creative direction:

1. Whole piece before scene.
2. Scene before favorite shot.
3. Viewer emotion before visual continuity.
4. Reaction before spoken line when the reaction carries more story.
5. New information before repeated coverage.
6. Clarity before speed.
7. Silence or stillness before filler music when tension needs room.

### 4. Control Viewer Attention

Use the viewer's eye and ear as the hiding place for cuts:

- Cut on motivated motion, sound, eye-line shifts, entries, exits, and changes of attention.
- Use inserts, cutaways, foreground wipes, and sound bridges to hide continuity repairs.
- Re-establish geography before the viewer gets disoriented.
- Hold eyes and reactions when inner life matters more than plot mechanics.
- Use close shots for emotional intensity, wider shots for orientation, and two-shots when relationship clarity matters.

### 5. Shape Time

Compress time when the viewer already knows the action path, a repeated action adds no new information, or boredom is likely. Extend time when suspense, danger, discovery, or emotional processing needs more beats.

For compression, use cutaways, inserts, reaction shots, sound bridges, montage, or direct action ellipsis. For extension, use cross-cutting, escalating inserts, pauses, and progressively tighter reactions.

### 6. Treat Sound As Editing

Sound is not decoration. Use dialogue, room tone, SFX, silence, J-cuts, L-cuts, and music to connect discontinuous pictures and guide attention.

- Do not let music hide weak story decisions.
- Avoid cutting mechanically on every beat unless the style demands it.
- Consider cutting picture slightly before or after strong musical accents when it feels more natural.
- Keep silence when it makes the scene more uncomfortable, intimate, or tense.

### 7. Execute And Verify

After execution, review:

- Can the viewer follow who, where, why, and what changed?
- Did any cut call attention to itself without purpose?
- Are repeated shots or repeated information slowing the section?
- Are audio bridges masking or clarifying?
- Are reactions timed before, during, or after lines according to emotional intent?
- Does the section breathe after a peak before starting the next climb?

## Manifest Contract

For non-trivial work, create a JSON edit manifest with `project`, `brief`, `assets`, `sections`, and `decisions`. Validate it with:

```bash
python3 /Users/jacklee/develop/daillyTasks/invisible-cut-auto-editor/scripts/validate_edit_manifest.py path/to/edit_manifest.json
```

Generate a starter example with:

```bash
python3 /Users/jacklee/develop/daillyTasks/invisible-cut-auto-editor/scripts/validate_edit_manifest.py --example
```

Keep generated manifests and FCPXML files in the active project folder, not inside this skill.

## Handoff Expectations

When finishing an edit task, report:

- What timeline or manifest was changed.
- Which book-derived editing principles drove the cut.
- Which MCP/FCPXML operations were used.
- What verification was completed.
- Any cuts that still need human taste review.
