# t/2934: rebuild taxonomy/Origin/entity_mentions.json (T2 derived-file data-mutation)

Anchor: t/2934. Go: D-256 (a), the PI's answer of 2026-12-23, and the Tech Lead's decision under it, t/2934#40; rebuild after the matcher fix per t/2934#45. Alias matching only; no model calls, cost 0.

This replaces the earlier rebuild on this PR (sha256 `fb9e1f43…`), which was held because about 1 in 10 added mentions were ordinary words matched to acronym entities (t/2934#43).

## Inputs (committed)
- data: ai-triad-data main `433a9ae3` (its changes since `c365364b` are in `.github` only).
- sources: `metadata.json` files of ai-triad-sources origin/main `c1df9c3e`.
- code: ai-triad-research `762217f9a` (#8424 matcher fix, #8435 timestamp fix and speed-up).
- command: `Update-EntityMentionIndex`, started from main's `entity_mentions.json`; 683 s. No manual step afterwards.

## Result
Output sha256 `c0944fe33140f3f5106235a469e1ac9b273cb513ed504f3f91e9b3227ea40151`.
Containers 4,585 -> 5,716 (added 3,039, removed 1,908, changed 2,350, unchanged 327). Mentions 9,357 -> 12,644.
The 43 `node:*` containers (owned by the grounding reconciler) are equal to main's.
Many of the changed containers differ only in `extracted_at`: main holds values in `MM/dd/yyyy` form that the command now repairs to ISO. No non-ISO value remains.

## False-match check (not a full precision measure)
Lowercase or Capitalized mentions of score, fair, mask, evolve, apps, math, star, trip, confidant, stamp: 647 on main, 0 here.
`DSA` inside `ML-DSA` still matches (word boundary, not case).

## Rollback
Restore main's blob (sha256 `14f8adc4a1a5a9a8a88e0437f53da8da7edb47140120d73eeb7b8d3ce1c9fd34`).
