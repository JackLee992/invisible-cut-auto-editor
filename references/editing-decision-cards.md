# Editing Decision Cards

Use these cards when diagnosing a timeline or filling an edit manifest. Each card maps a viewer problem to concrete edit actions and likely SpliceKit/FCP operations.

## Boredom

Signal: repeated information, long transit, weak middle, viewer already knows the outcome.

Actions:

- Compress time with ellipsis, cutaway, insert, montage, or reaction.
- Shorten repeated shot returns.
- Move faster to the next change in information or emotion.
- Remove lines that restate visible action.

Manifest principles: `time_compression`, `new_information`, `remove_repetition`.

Likely MCP/FCP actions: blade, trim, delete, replaceWithGap, addMarker, scene detection, silence removal.

## Confusion

Signal: viewer cannot track who, where, why, direction, or cause-and-effect.

Actions:

- Add or restore an establishing shot.
- Use a two-shot or wider shot before close coverage.
- Add an insert that explains the object, screen, door, weapon, map, phone, or target.
- Delay a cut until the viewer has enough information.
- Add markers for missing pickups or needed captions.

Manifest principles: `geography_reset`, `information_setup`, `orientation`.

Likely MCP/FCP actions: insertEdit, overwriteEdit, addMarker, addBasicTitle, addCaption.

## Emotional Flatness

Signal: the scene is clear but not felt.

Actions:

- Hold eyes, hesitation, breath, or stillness.
- Cut to the listener before or after a key line.
- Let a reaction complete before moving on.
- Remove explanatory lines that weaken subtext.
- Consider silence before music.

Manifest principles: `reaction`, `hold_emotion`, `silence`.

Likely MCP/FCP actions: trimToPlayhead, extendEditToPlayhead, addMarker, adjustVolumeDown, detachAudio, J-cut/L-cut via FCPXML.

## Visible Continuity Problem

Signal: unmatched action, prop mismatch, line jump, screen direction issue, background mismatch.

Actions:

- Hide the mismatch under a motivated cutaway, insert, foreground wipe, sound bridge, or stronger reaction.
- Cut on motion rather than at rest.
- Re-establish geography if an axis break confuses direction.
- Prefer emotional truth over a dead perfect match.

Manifest principles: `motion_cut`, `insert_bridge`, `sound_bridge`, `geography_reset`.

Likely MCP/FCP actions: blade, insertEdit, overwriteEdit, addTransition only when motivated, addMarker.

## Overcutting

Signal: cuts feel busy, viewer cannot settle, performances lose shape, music seems to drag the edit.

Actions:

- Hold the stronger shot longer.
- Remove decorative cutaways.
- Let a line or reaction finish.
- Cut between beats instead of on every beat.
- Use room tone and continuity audio to smooth fewer picture cuts.

Manifest principles: `hold_performance`, `decelerate`, `room_tone`.

Likely MCP/FCP actions: joinClips, extendEditToPlayhead, undo, adjustVolumeUp/Down.

## Weak Dialogue Scene

Signal: speaker-only coverage, flat shot-reverse-shot, no subtext, slow pace.

Actions:

- Cut for listening and thinking.
- Move sympathy with reactions.
- Remove redundant words while preserving breath before emotional turns.
- Use two-shot when relationship is more important than individual line reading.
- Use close-up only when the inner change matters.

Manifest principles: `reaction_over_line`, `subtext`, `relationship_clarity`.

Likely MCP/FCP actions: blade, trim, insertEdit, addMarker, transcript edit tools if available.

## Suspense Needs More Pressure

Signal: danger is clear but not tense.

Actions:

- Cross-cut between threat, victim, obstacle, clock, and failed solution.
- Delay the expected result.
- Tighten shot scale as danger approaches.
- Use sound or silence to make the viewer anticipate impact.
- Hold before the reveal; cut quickly after recognition.

Manifest principles: `suspense_extension`, `cross_cut`, `anticipation`.

Likely MCP/FCP actions: insertEdit, addMarker, retimeSlow50 only when motivated, volume automation via inspector or FCPXML.

## Action Is Fast But Unclear

Signal: energy is high but stakes, direction, or impact are muddy.

Actions:

- Restore directional logic with wider beats.
- Cut on impact, evasion, or tactical change.
- Use inserts for targets, weapons, obstacles, or destination.
- Keep a readable rhythm of wide, medium, close, impact, reaction.
- Add sound accents to sell contact and hide picture joins.

Manifest principles: `orientation`, `impact`, `motion_cut`, `sound_accent`.

Likely MCP/FCP actions: bladeAll, insertEdit, addMarker, addChannelEQ/enhanceAudio when appropriate.

## Music Montage Feels Mechanical

Signal: every cut lands on the obvious beat, images feel enslaved to music, lyrics do not match story.

Actions:

- Vary hard beat cuts with between-beat cuts.
- Cut to lyric meaning, instrument change, body motion, or emotional turn.
- Let some shots bridge over beat boundaries.
- Remove music if it is masking weak content.

Manifest principles: `music_support`, `beat_variation`, `lyric_alignment`.

Likely MCP/FCP actions: beat detection, addMarker, blade, trim, adjustVolumeDown.

## Rough Cut Before Polish

Signal: user asks for first assembly, many source clips, unclear best path.

Actions:

- Build sections and story order first.
- Keep alternates marked, not destroyed.
- Make the first cut slightly longer than target.
- Add notes for risky scenes.
- Verify whole-piece shape before frame trimming.

Manifest principles: `rough_shape`, `preserve_options`, `review_marker`.

Likely MCP/FCP actions: create project/import FCPXML, appendEdit, addMarker, snapshotProject.
