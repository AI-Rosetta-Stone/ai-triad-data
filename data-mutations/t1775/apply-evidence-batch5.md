# t/1775 batch 5: entity curation (104 entities)

Frozen record: `frozen_entity_curation_batch5.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#43`, `sha256` = `66bc0351a543b00b13af67b01b7e99c09cfc131b2ecc47c0e89c3fdfc883da6b` (equals `freeze_record_check.py hash`). 105 targets: 104 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 92 vectors). Authorization: TL go t/1775#43.

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10), from `curation_batch5.json` only, 6 calls of at most 20 (104 proposals), on a scratch git worktree of this repo, with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 92 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 45f07700 was git blob 5cce7c5857b252822351769a093e09e3c598c924. Checked: yes. `entity_embeddings.json` base blob 6c62e091d7203da402809edf69f142624dc8bac4, also as pinned.
- Dispositions applied: 88 approve (status approved, the record's description, `description_provenance: ai-drafted`; retyped: none), 5 merge (ent-952 into ent-759; ent-987 into ent-109; ent-1047 into ent-998; ent-1050 into ent-469; ent-1073 into ent-886: `deprecated` plus `merged_into`), 7 reject (ent-928, ent-939, ent-1000, ent-1023, ent-1030, ent-1046, ent-1048; reason and day as in the record), 4 alias add.
- **Derived fields** (TL p/37#1111): `dolce_category` follows `entity_type` on the retyped approvals (none in this batch), and `last_modified` is set on every changed record. Both are on records that are already targets.
- Written in chunks with a local commit between them (the clean-tree guard), squashed to one commit on data main 45f07700. The apply now starts alias lists from the stored aliases and refuses an empty or dropped alias (the batch 2 fault, described in its evidence).

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b5.json`)

- **entities.json:** 1269 entities before and after, no id added or removed. Entities whose object differs: **104**, equal to the 104 frozen target ids (0 changed that are not targets, 0 targets unchanged). Envelope differences: none. Fields changed: alias_add:aliases x 4; alias_add:last_modified x 2; approve:aliases x 2; approve:description x 88; approve:description_provenance x 88; approve:last_modified x 88; approve:status x 88; merge:last_modified x 5; merge:merged_into x 5; merge:status x 5; reject:last_modified x 7; reject:rejected_at x 7; reject:rejected_reason x 7; reject:status x 7. Each equals what its row says (content mismatches: 0). Aliases are added, and removed only where the record's `drop_alias` says so ({'ent-1037': 'Wait'}; an explicit allow-list, the apply refuses any other dropped alias): other stored aliases lost 0, empty aliases 0, listed drops applied.
- **entity_embeddings.json:** 858 vectors before, 946 after: **92 vectors added or changed** (88 new, 4 re-embedded), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 92.
- **Name collisions:** none among live (approved or proposed) names and aliases after case and punctuation folding (0 in the result, 0 in the base).
- **Canonical bytes (6a):** written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs. Staged sha256: entities.json cab4ff0ca221bab2a3847fe0bbb3b6c67b6cdf6eec8f2b2be5a804ce37a5ec05, entity_embeddings.json cf7e932163b6c6dd09f0b74b6b54070156c135ee1cd40ac51bad25b00651bfc6.
- Status counts after: approved 946 (was 858), proposed 250 (was 350), deprecated 42 (was 37), rejected 31 (was 24).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt (one rebuild after batch 6, t/1775#9); `source_evidence_index.json` is not regenerated (8a).
- Size: see t/1845.
