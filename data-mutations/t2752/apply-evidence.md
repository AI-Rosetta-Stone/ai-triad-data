# t/2752 apply evidence: the AI pack's content files ($0, no model call)

**Authorization:** PI decision D-265 (t/2752#20) and Tech Lead t/2752#22. **This PR is a draft: nothing merges before the staging write and check are clean and the Tech Lead's go names its full head SHA.**

**Record:** `frozen_t2752_ai_pack_content.json`: 8 targets, 0 removals, record sha256 `116df19bc99004c4d5201d10a82508a6aa8149e8dfbdaa64fed300ff4f6c3129`. Per-file sha256 and sizes are in the record and equal t/2752#12.

## What changes
Seven new files (`personas/*.soul.json` x5, `wording/wording.json`, `wording/intro.json`). `topic.json` gains `framing.examples`, `intro`, three camp `slot` values and `compat`. The text is copied from the platform code at 24a8a0a83.

## Checks (t/2752#10, #12, #14)
- Each persona equals the code copy minus `color`; checkWording and checkIntro 0 problems; Test-TopicManifest 0 issues; the data repo's pinned parser accepts topic.json.
- Comp-Linguist: debate prompts render byte-identical with these files (t/2752#14).
- The TypeScript side fills a slot the wording file does not hold (t/2752#10).
- data main was ba58fb5d when the files were built and when this branch was cut: topic.json has not moved.

## Staging
Pending (t/3080 build).

## Undo
Restore `topic.json`; then the added files are unread.
