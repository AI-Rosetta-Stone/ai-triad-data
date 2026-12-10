# t/1775 batch 3: entity curation (100 entities)

Frozen record: `frozen_entity_curation_batch3.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#28`, `sha256` = `bb234d4ceb29c008a6881d550f400b8dfb5a5263b0f50d2d72a65c893ef6459e` (equals `freeze_record_check.py hash`). 101 targets: 100 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 89 vectors). Authorization: TL go t/1775#28.

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10), from `curation_batch3.json` only, 5 calls of at most 20 (100 proposals), on a scratch git worktree of this repo, with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 89 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 25357dce was git blob 4b5fcb5759cd71e087b0b4717bec7cc31a88d47e. Checked: yes. `entity_embeddings.json` base blob 0b0469ce54aea662e3baee4da921efdfaae5f07b, also as pinned.
- Dispositions applied: 89 approve (status approved, the record's description, `description_provenance: ai-drafted`; retyped: none), 1 merge (ent-652 into ent-539: `deprecated` plus `merged_into`), 10 reject (ent-557, ent-597, ent-604, ent-606, ent-607, ent-608, ent-638, ent-639, ent-711, ent-712; reason and day as in the record), 0 alias add.
- **Derived fields** (TL p/37#1111): `dolce_category` follows `entity_type` on the retyped approvals (none in this batch), and `last_modified` is set on every changed record. Both are on records that are already targets.
- Written in chunks with a local commit between them (the clean-tree guard), squashed to one commit on data main 25357dce. The apply now starts alias lists from the stored aliases and refuses an empty or dropped alias (the batch 2 fault, described in its evidence).

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b3.json`)

- **entities.json:** 1269 entities before and after, no id added or removed. Entities whose object differs: **100**, equal to the 100 frozen target ids (0 changed that are not targets, 0 targets unchanged). Envelope differences: none. Fields changed: approve:aliases x 1; approve:description x 89; approve:description_provenance x 89; approve:last_modified x 89; approve:status x 89; merge:last_modified x 1; merge:merged_into x 1; merge:status x 1; reject:last_modified x 10; reject:rejected_at x 10; reject:rejected_reason x 10; reject:status x 10. Each equals what its row says (content mismatches: 0). Aliases are added, and removed only where the record's `drop_alias` says so ({'ent-642': 'XSTest/OR-Bench'}; an explicit allow-list, the apply refuses any other dropped alias): other stored aliases lost 0, empty aliases 0, listed drops applied.
- **entity_embeddings.json:** 679 vectors before, 768 after: **89 vectors added or changed** (89 new, 0 re-embedded), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 89.
- **Name collisions:** none among live (approved or proposed) names and aliases after case and punctuation folding (0 in the result, 0 in the base).
- **Canonical bytes (6a):** written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs. Staged sha256: entities.json 7e8362358c1c64f9b00ad5b499e05e7a26abe3961858adf75bbecf368eeeb102, entity_embeddings.json b5ee8d402003e84a8082623630a9a95f61e5c89e83ee5fce0147713de6356d7e.
- Status counts after: approved 768 (was 679), proposed 450 (was 550), deprecated 35 (was 34), rejected 16 (was 6).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt (one rebuild after batch 6, t/1775#9); `source_evidence_index.json` is not regenerated (8a).
- Size: see t/1845.
