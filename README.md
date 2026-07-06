# Invisible Cut Auto Editor

[![Validate skill](https://github.com/JackLee992/invisible-cut-auto-editor/actions/workflows/validate.yml/badge.svg)](https://github.com/JackLee992/invisible-cut-auto-editor/actions/workflows/validate.yml)

`invisible-cut-auto-editor` is a Codex skill for planning, assembling, refining, and QA-ing Final Cut Pro edits with SpliceKit MCP. It turns Bobbie O'Steen's `The Invisible Cut` editing principles into an operational workflow for edit manifests, FCPXML planning, and MCP-driven timeline work.

这个仓库的根目录本身就是一个 Codex skill。`SKILL.md` 是 Codex 读取的入口；本文档只给人类读者看，方便跨设备安装和维护。

## What It Does

- Builds an edit brief before cutting: audience, platform, runtime, story spine, source media, audio, and delivery target.
- Converts scene purpose into edit decisions: reaction, motion cut, sound bridge, time compression, suspense extension, geography reset, and more.
- Provides book-derived decision cards for diagnosing pacing, confusion, visible continuity problems, overcutting, weak dialogue scenes, and music montage issues.
- Defines an edit manifest shape that can be validated before changing a timeline.
- Documents the local SpliceKit MCP workflow for Final Cut Pro control.

## Install

Clone the repository somewhere stable:

```bash
git clone https://github.com/JackLee992/invisible-cut-auto-editor.git ~/codex-skills/invisible-cut-auto-editor
```

Link it into Codex's skill discovery directory:

```bash
mkdir -p ~/.codex/skills
ln -s ~/codex-skills/invisible-cut-auto-editor ~/.codex/skills/invisible-cut-auto-editor
```

Restart Codex or open a new thread, then invoke:

```text
Use $invisible-cut-auto-editor to plan and execute an invisible rough cut in Final Cut Pro.
```

On this Mac, the installed skill is managed as a symlink:

```text
~/.codex/skills/invisible-cut-auto-editor -> /Users/jacklee/develop/daillyTasks/invisible-cut-auto-editor
```

## Validate

Check the skill metadata with Codex's system validator if available:

```bash
python3 /Users/jacklee/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

Run the built-in manifest smoke test:

```bash
python3 scripts/validate_edit_manifest.py --example > /tmp/invisible-cut-example.json
python3 scripts/validate_edit_manifest.py /tmp/invisible-cut-example.json
```

Compile the helper script:

```bash
python3 -m py_compile scripts/validate_edit_manifest.py
```

GitHub Actions runs the same lightweight checks on push and pull request.

## Repository Layout

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── editing-decision-cards.md
│   ├── invisible-cut-breakdown.md
│   └── splicekit-mcp-workflow.md
└── scripts/
    └── validate_edit_manifest.py
```

## SpliceKit MCP Notes

The skill assumes a SpliceKit MCP environment for programmatic Final Cut Pro control. On the original development machine, the expected paths are:

```text
SpliceKit repo: /Users/jacklee/develop/daillyTasks/SpliceKit
Patched Final Cut Pro: /Users/jacklee/Applications/SpliceKit/Final Cut Pro.app
MCP Python: /Users/jacklee/.venvs/splicekit-mcp/bin/python
MCP server: /Users/jacklee/develop/daillyTasks/SpliceKit/mcp/server.py
Bridge: 127.0.0.1:9876
```

Check local readiness from the SpliceKit repo:

```bash
make mcp-doctor
```

If the bridge is not running, launch the patched Final Cut Pro copy and rerun the doctor.

## Manifest Helper

Generate a starter manifest:

```bash
python3 scripts/validate_edit_manifest.py --example
```

Validate a manifest:

```bash
python3 scripts/validate_edit_manifest.py path/to/edit_manifest.json
```

The manifest validator checks required sections, asset references, decision timing, known editing principles, thin rationales, suspicious beat-only logic, and target-runtime drift.

## Copyright And Source Note

The skill is inspired by and operationally derived from Bobbie O'Steen's `The Invisible Cut`. It does not reproduce the book text. The references are distilled editing heuristics and workflow guidance for original editing work.

## Update Flow

```bash
git pull
python3 scripts/validate_edit_manifest.py --example > /tmp/invisible-cut-example.json
python3 scripts/validate_edit_manifest.py /tmp/invisible-cut-example.json
git status
```

When changing skill behavior, update `SKILL.md` or the relevant file under `references/`, then run validation before pushing.
