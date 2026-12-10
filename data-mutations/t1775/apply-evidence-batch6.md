# t/1775 batch 6: entity curation (101 entities)

Frozen record: `frozen_entity_curation_batch6.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#48`, `sha256` = `62307bdd93afca1195921306d3b84eca591f1aced821a289c455b8a07cb567c7` (equals `freeze_record_check.py hash`). 102 targets: 101 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 94 vectors). Authorization: TL go t/1775#48.

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10), from `curation_batch6.json` only, 6 calls of at most 20 (101 proposals), on a scratch git worktree of this repo, with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 94 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 46c0ce23 was git blob 78127213d581b5a948bc38a245de43c54e0cd47d. Checked: yes. `entity_embeddings.json` base blob 536500aee546e83ead38b74a5dec45ed51032b5a, also as pinned.
- Dispositions applied: 94 approve (status approved, the record's description, `description_provenance: ai-drafted`; retyped: none), 1 merge (ent-1148 into ent-1116: `deprecated` plus `merged_into`), 6 reject (ent-1119, ent-1122, ent-1130, ent-1133, ent-1165, ent-1255; reason and day as in the record), 0 alias add.
- **Derived fields** (TL p/37#1111): `dolce_category` follows `entity_type` on the retyped approvals (none in this batch), and `last_modified` is set on every changed record. Both are on records that are already targets.
- Written in chunks with a local commit between them (the clean-tree guard), squashed to one commit on data main 46c0ce23. The apply now starts alias lists from the stored aliases and refuses an empty or dropped alias (the batch 2 fault, described in its evidence).

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b6.json`)

- **entities.json:** 1269 entities before and after, no id added or removed. Entities whose object differs: **101**, equal to the 101 frozen target ids (0 changed that are not targets, 0 targets unchanged). Envelope differences: none. Fields changed: approve:aliases x 1; approve:description x 94; approve:description_provenance x 94; approve:last_modified x 94; approve:status x 94; merge:last_modified x 1; merge:merged_into x 1; merge:status x 1; reject:last_modified x 6; reject:rejected_at x 6; reject:rejected_reason x 6; reject:status x 6. Each equals what its row says (content mismatches: 0). Aliases are added, and removed only where the record's `drop_alias` says so (none in this batch; an explicit allow-list, the apply refuses any other dropped alias): other stored aliases lost 0, empty aliases 0, listed drops applied.
- **entity_embeddings.json:** 946 vectors before, 1040 after: **94 vectors added or changed** (94 new, 0 re-embedded), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 94.
- **Name collisions:** none among live (approved or proposed) names and aliases after case and punctuation folding (0 in the result, 0 in the base).
- **Canonical bytes (6a):** written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs. Staged sha256: entities.json 0a0caab883fa5cbbc6fccd207ef3138fe8a3752f20e0e674c92da2b6188c217b, entity_embeddings.json b7bb5613769a72af5fde09c547b89e6a1e3485ab4610a382c86408ed2d28ab89.
- Status counts after: approved 1040 (was 946), proposed 149 (was 250), deprecated 43 (was 42), rejected 37 (was 31).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt (one rebuild after batch 6, t/1775#9); `source_evidence_index.json` is not regenerated (8a).
- Size: see t/1845.
