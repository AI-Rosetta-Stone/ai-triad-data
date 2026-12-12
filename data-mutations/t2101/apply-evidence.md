# t/2101: plain_description regenerated with the rule-10 prompt (flash-lite:v2) for situation nodes

Frozen record: `frozen_t2101_vernacular_v2_situations.json` (1 file target, record hash `8b6ff26e9bc22def3d4c2328ed7198fe93840ed4f80cedbcd4fb83b2c6204877` from `freeze_record_check.py hash`; `file_sha256` per file; the 474 node ids are in the record). Its `go` field names t/2101#6 (the TL's run authorization) until the hash-bound go comment exists; only that field is set then.

## What was run

`Invoke-VernacularBatch` (ai-triad-research origin/main `3a7a27f4a`, default version `flash-lite:v2`), model `gemini-3.5-flash-lite`, one call per node, no model fallback, `-Id` = the 462 situation nodes with `flash-lite:v1` text, the 11 situation nodes with no text, plus sit-499 and sit-154, into a scratch worktree of this repo at main `116c085b`. Summary: `Generated 474 | Skipped 1065 | SkippedHandEdited 0 | Failed 0 | Written 474`. sit-154 is `[DEPRECATED]` and is skipped by design (it stays without text). sit-499 was generated and then replaced by Comp-Linguist's hand text (TL ruling t/2101#6), with `plain_description_provenance` `agent-corrected` so the batch never overwrites it.

## Scope and checks (script over `git show HEAD:` and the working file; 0 collateral)

| check | result |
|---|---|
| files changed | 1 (`taxonomy/Origin/situations.json`) plus this record |
| nodes changed | 474, all in the frozen id list; none outside it; sit-154 untouched |
| fields changed | `plain_description` and `plain_description_version` on all 474; `plain_description_provenance` only on sit-499 |
| version after | 474 nodes `flash-lite:v2`; 1 node without text (sit-154, deprecated) |
| file-level keys and node order | unchanged |
| canonical bytes | `JSON.stringify(JSON.parse(f), null, 2) + "\n"` form (the committed file was canonical; the new file is written in the same form) |

## Spend

About 0.14 USD, ESTIMATED (0.0003 per node, as t/1919; the 42 candidates measured 0.01134), cap 1.00. Ledger: t/1050#242 (planned).

## Verification before the go

Comp-Linguist's blind read of 30 seeded regenerated situation nodes (t/2101#4 sealed, #5 result): regenerated 0 unfaithful, 0 dropped, 2 of 30 embellished; committed v1 on the same 30: 30 of 30 embellished. Bar 0 / 0 / at most 6: PASS. The 12 first-time texts: 1 unfaithful (sit-499, replaced by the hand text) and 1 embellished (sit-507). Caveat: one agent reader, never human-validated.

## Undo

`git revert` the merge commit.
