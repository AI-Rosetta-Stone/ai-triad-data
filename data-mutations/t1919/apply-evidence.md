# t/1919: plain_description regenerated with the rule-10 prompt (flash-lite:v2), 1,000 POV nodes

Frozen record: `frozen_t1919_vernacular_v2.json` (3 file targets, record hash `0fe1afe4c276e5831e86440b34de8d8510eb1f47bfc80c1b11917e0821f66b0a` from `freeze_record_check.py hash`; per-file `file_sha256`; the 1,000 node ids and their sha256 are in the record). Its `go` field names t/1919#14 (the TL's run authorization) until the hash-bound go comment exists; only that field is set then.

## What was run

`Invoke-VernacularBatch` (ai-triad-research origin/main with #6764 rule 10 and #6830 default `flash-lite:v2`), model `gemini-3.5-flash-lite`, one call per node, no model fallback, with `-Id` = the 1,012 unmarked `flash-lite:v1` POV nodes plus the 52 `agent-corrected` nodes (so the summary proves the 52 are skipped), into a scratch git worktree of this repo at main `68e2944e`. Two runs (the first was killed by a time limit after 812 checkpointed nodes; the second resumed): final summary of the resume `Generated 200 | Skipped 1327 | SkippedHandEdited 52 | Failed 0 | Written 200`. 1,000 nodes carry the new text; the other 12 of the 1,012 are SUPERSEDED nodes (`superseded_by` set), which the batch skips by design; they stay `flash-lite:v1` (ids in the record).

## Scope and checks (script over `git show HEAD:` and the working files; 0 collateral)

| check | result |
|---|---|
| nodes changed | 1,000, all in the frozen id list; none outside it |
| fields changed | `plain_description` (1,000) and `plain_description_version` (1,000, `flash-lite:v1` to `flash-lite:v2`); nothing else |
| the 52 `agent-corrected` nodes | byte-identical |
| situations.json and every other file | untouched (3 files in the change) |
| file-level keys and node order | unchanged |
| canonical bytes | `JSON.stringify(JSON.parse(f), null, 2) + "\n"` equals each file; 0 CR |
| `tests/Write-PovTaxonomyFile.Tests.ps1` (AI_TRIAD_DATA_ROOT at this tree) | 14 pass |

## Spend

About 0.30 to 0.34 USD, ESTIMATED (tokens are not recorded; rate 0.0003 per node measured on t/1919's two rounds), cap 1.00. Ledger: t/1050#239 (planned), t/1050#240 (measured as far as possible).

## Verification before the go (ruling t/1919#9)

Comp-Linguist's blind read of 30 seeded regenerated nodes (t/1919#16 sealed, #17 result): regenerated 0 unfaithful, 0 dropped sub-concepts, 3 of 30 embellished (10%, Wilson 3.5 to 25.6), committed on the same 30: 21 of 30 embellished, 1 unfaithful. Bar 0 / 0 / at most 6: PASS. Caveats from the read: one agent reader; regenerated texts are shorter (mean 50 vs 94 words) and omit Excludes statements more often (not counted as dropped); POV nodes only, situations are untested and not in this change.

## Undo

`git revert` the merge commit.
