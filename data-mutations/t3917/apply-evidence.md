# t/3917 apply evidence: one phrase in the accelerationist voice, production (no model call)

**Authorization:** t/3917#8 (PI decision D-355).

**Record:** `frozen_t3917_voice_phrase.json`: 1 target, 0 removals, record sha256 `5285c112770a3ff1f6d61d7ffd4b668aa666fd169d3fcbb9d8bbd69d8302fa93`. File sha256 `c6a1b960b34f27f331fe384f838395069db5bef4db07615ead955eaef212b02f`.

## Checks before the write
The file had the expected bytes and the old phrase exactly once. Parsed before and after, the only difference is `voice.prose_style`. The text diff is that phrase.

## Undo
restore personas/accelerationist.soul.json from blob cf6dbfc5cd2424ff24a4e63466cfb11499d3bf5d (revert the commit)
