# t/2934: rebuild taxonomy/Origin/entity_mentions.json (T2 derived-file data-mutation)

Anchor: t/2934. Go: D-256 (a), the PI's answer of 2026-12-23, and the Tech Lead's decision under it, t/2934#40. Alias matching only; no model calls, cost 0.
An earlier revision cited t/2934#31 as the go. That comment was not a PI go; the Tech Lead corrected this in t/2934#35.

## Inputs (committed)
- data: ai-triad-data `9f3553c2` plus the two later commits on main up to `c365364b` (#210 and a source_index regeneration). Neither changes text the command reads.
- sources: `metadata.json` files of ai-triad-sources origin/main, as for the index rebuild.
- command: `Update-EntityMentionIndex` (AITriad, research main at the time of the run), about 2 hours.

## One step after the command: timestamp form
The command rewrote every `extracted_at` it kept from ISO to `MM/dd/yyyy HH:mm:ss` (a date-coercion defect; main already held 2,120 such values).
1,012 values of that form were converted back to `yyyy-MM-ddTHH:mm:ssZ` (UTC) by text substitution on that field only.
Check: all 1,055 unchanged containers carry the same instant as on main; no other form remains. The command's fix is a separate research-repo change.

## Result
Output sha256 `fb9e1f4334306367393939c8efca7bf1ceaeb17cf68aa05c6923c057692efc5a`.
Containers 4,585 -> 6,291 (added 3,407, removed 1,701, changed 1,829, unchanged 1,055). Mentions 9,357 -> 13,849.
The 43 `node:*` containers (owned by the grounding reconciler) are equal to main's.
The index was last built on 2026-12-11 (`fc5b1fb1`). Of the added and removed `summary:*` containers, all but one of each belong to a summary changed since;
the two others (`ai-policy-bulletin-2026#fc-4`, `proportional-evaluation-approaches-open-weight-models-2026#fc-4`) come from the alias table.

## Rollback
Restore main's blob (sha256 `14f8adc4a1a5a9a8a88e0437f53da8da7edb47140120d73eeb7b8d3ce1c9fd34`).
