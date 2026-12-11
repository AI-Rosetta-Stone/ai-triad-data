# t/1844: entity_embeddings.json to format C

Frozen record: `frozen_t1844_embeddings_format_c.json` (a file-level target, record hash `fa89deebbd07778e7fd2305932b676c603b994ef9a456e5c4762831e4c748dce`, from `freeze_record_check.py hash`). Its `go` field is a placeholder until the TL's go comment exists; only that field is set then.

## What was run

`Write-EntityStoreAtomic` (ai-triad-research PR #6759, the format C writer; TL decision t/1844#3) on a scratch git worktree of this repo at data main `c3b47e7a`, reading the committed file and writing it back. Nothing else was touched.

## Parity (script over `git show HEAD:` and the staged blob; 0 differences)

- Envelope (`_schema_version`, `_doc`, `model`, `dim`, `last_modified`): equal.
- `vectors`: 1,125 records, same ids in the same order, same field names in the same order (`name_vector`, `description_vector` where present).
- 864,000 numbers: every new value equals the old one after a float32 cast (0 differences). The new text holds each value as the shortest decimal that round-trips to the same float32 (at most 9 significant digits); no rounding below float32.
- Line endings in the staged blob: 0 CR (LF), as the base.
- Size: 26,077,983 bytes to 10,752,596 (-58.8%).

## Not in this change

No reader change (still a JSON array of numbers), no schema change, no vector recomputed, `last_modified` unchanged.
