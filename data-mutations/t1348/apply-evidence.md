# t/1348 apply evidence

Operation: wrap 26 single-object `*_history` values (16 confidence, 6 priority, 4 operationality; 8 nodes in accelerationist.json, 18 in safetyist.json) in one-entry arrays. Restores the existing convention (taxonomy/schemas/pov-taxonomy.schema.json 177/188/199 type array; lib/debate/schemas.ts z.array). Source of the outliers: data commit 1d6a8480 (2026-06-11), an unrecorded one-off re-evaluation script; the writers in the repo emit arrays (pinned by research#6063).

Tooling: `apply_t1348.mjs` reads `frozen_t1348.json` (never re-derives the targets at apply time), checks each value's sha256, wraps it, re-serializes with JSON.stringify(o, null, 2) + "\n" (identical to scripts/json-canonical.mjs: both outputs compared byte-for-byte), and refuses on any mismatch.

Checks (dry run and again on the committed tree):
- 26 pairs, 26 wraps, 2 files; every input file round-trips through the canonical serializer, LF only.
- 0 collateral: removing the 26 fields from before and after leaves both documents deep-equal.
- Schema (pov-taxonomy.schema.json, Ajv 8): errors under the 26 pairs 26 -> 0; file totals 1438 -> 1430 and 2274 -> 2256 (exactly the 8 and 18 removed); no new errors.
- Detector (hist-check.mjs): 26 hits before, 0 after.
No AI spend. Rollback: `git revert` the write commit.
