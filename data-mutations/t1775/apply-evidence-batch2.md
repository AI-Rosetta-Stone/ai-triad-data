# t/1775 batch 2: entity curation, events (87 entities)

Frozen record: `frozen_entity_curation_batch2.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#23`, `sha256` = `15cb9468f2fab628f1e31de659696d4768142a68527700ca47b621714e21fd83` (equals `freeze_record_check.py hash`). 88 targets: 87 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 80 vectors). Authorization: TL go t/1775#23.

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10), from `curation_batch2.json` only, 5 calls of at most 20 (87 proposals), on a scratch git worktree of this repo, with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 80 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 6c0f02c5 was git blob dd02ecce2d20794f06717ef8cc11ad7c442bc09a. Checked: yes. `entity_embeddings.json` base blob 404063b15dea985506300d6495c8d61a7f92da3b, also as pinned.
- Dispositions applied: 79 approve (status approved, the record's description, `description_provenance: ai-drafted`; 3 retyped from event to artifact: ent-835, ent-907, ent-1010), 6 merge (ent-741 into ent-668, ent-927 into ent-082, ent-973 into ent-791, ent-1201 into ent-902, ent-1242 into ent-965, ent-1252 into ent-574: `deprecated` plus `merged_into`; the alias adds the record names go on the canonical, 5 of them approvals in this batch and ent-082), 1 reject (ent-890, reason and its day), 1 alias add (ent-082: 3 aliases).
- **Derived fields** (TL p/37#1111): `dolce_category` follows `entity_type` on the 3 retyped approvals (artifact: non-agentive-functional-artifact), and `last_modified` is set on every changed record. Both are on records that are already targets.
- **A fault caught and fixed before this commit, for the record:** the first apply of this batch wrote an empty alias and dropped the stored aliases on the 5 approvals that also receive aliases from a merged duplicate (ent-574, 668, 791, 902, 965): the script's alias list started from a null for a row with no alias list of its own. The 0-collateral check showed it (name collisions on the empty alias); nothing was pushed. The script now starts from the stored aliases and refuses an empty alias or a dropped stored alias; the worktree was reset to the base and the batch applied again. Batch 1 was rechecked on data main: no stored alias lost, no empty alias.
- Written in 5 chunks with a local commit between them (the clean-tree guard), squashed to one commit on data main 6c0f02c5.

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b2.json`)

- **entities.json:** 1,269 entities before and after, no id added or removed. Entities whose object differs: **87**, equal to the 87 frozen target ids (0 changed that are not targets, 0 targets unchanged). Envelope unchanged (`last_modified` was already 2026-12-10). Fields changed: approve 79 x status, description, description_provenance, last_modified (+3 x entity_type, dolce_category; +5 x aliases); merge 6 x status, merged_into; reject 1 x status, rejected_reason, rejected_at; alias_add 1 x aliases. Each equals what its row says (content mismatches: 0). Aliases only ever added: stored aliases lost 0, empty aliases 0.
- **entity_embeddings.json:** 600 vectors before, 679 after: **80 vectors added or changed** (79 new for the approvals, 1 re-embedded for ent-082 whose aliases changed), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 80; envelope unchanged.
- **Name collisions:** no live (approved or proposed) entity name or alias equals another's after case and punctuation folding: 0 in the result (0 in the base).
- **Canonical bytes (6a):** both blobs written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs. Staged sha256: entities.json 75b9bea116c28a89a3cee17cdc8799d2e93b64102933d5e134acfb202f78d2b2, entity_embeddings.json 4e5edccbe2806bc5f70a118c6b9377161472baf21a9fa11fa327c5f9b38a9040.
- Status counts after: approved 679 (was 600), proposed 550 (was 636), deprecated 34 (was 28), rejected 6 (was 5).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt (one rebuild after batch 6, t/1775#9); `source_evidence_index.json` is not regenerated (8a).
- Size: see t/1845 (entity_embeddings.json grows about 23 KB per approval).
