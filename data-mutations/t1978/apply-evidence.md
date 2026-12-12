# t/1978 step 3: move taxonomy/proposals from the code repository to the data repository

Frozen record: `frozen_t1978_proposals_move.json` (10 file targets, 0 removals, record hash `ebd5e7e1cf77d42e00ebd181af7ec67bc35ca0a9342e524bb5ea0a97ab5053f4` from `freeze_record_check.py hash`; `file_sha256` per file). Its `go` field names t/1978#7 (the TL's confirmed order) until the hash-bound go comment exists; only that field is set then.

## What was run

Each of the 10 `taxonomy/proposals/*.json` files was read with `git show origin/main:<path>` from ai-triad-research (after #6775, which made `Invoke-TaxonomyProposal` write under the data root) and written byte for byte to the same path here. No other file changes. No model call.

## Checks

| check | result |
|---|---|
| file count | 10 |
| names collide with files already in this repo's `taxonomy/proposals/` (`proposal-t2740-anti-exceptionalism.json`, `proposal-t2754-excludes-backfill.json`) | none |
| line endings | 0 CR in all 10 (LF) |
| sha256 of each file here equals the blob in the code repo | yes (recorded in `file_sha256`) |
| total bytes | 69,059 |

## Follow-up

The matching delete of the 10 files in the code repository rides my next train once this merges. Nothing reads those files from the code repo: `Get-TaxonomyProposalsDir` defaults to the data root since #6775.

## Undo

Delete the 10 files here; the code repository keeps its copies until its delete merges.
