# t/1775 batch 4: entity curation (100 entities)

Frozen record: `frozen_entity_curation_batch4.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#38`, `sha256` = `c6fb902abd5a3c5452f2f0353a419a7a66fa9e39c140ff17c76f283927caec5c` (equals `freeze_record_check.py hash`). 101 targets: 100 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 90 vectors). Authorization: TL go t/1775#38.

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10), from `curation_batch4.json` only, 5 calls of at most 20 (100 proposals), on a scratch git worktree of this repo, with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 90 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 36476b3a was git blob 31121bef8dd8d24b0963690a4c3686f9df3c23c9. Checked: yes. `entity_embeddings.json` base blob 23ab164ace5578e42096d7869dc41c52bc976e13, also as pinned.
- Dispositions applied: 90 approve (status approved, the record's description, `description_provenance: ai-drafted`; retyped: none), 2 merge (ent-795 into ent-903; ent-893 into ent-539: `deprecated` plus `merged_into`), 8 reject (ent-753, ent-848, ent-856, ent-857, ent-863, ent-864, ent-865, ent-868; reason and day as in the record), 0 alias add.
- **Derived fields** (TL p/37#1111): `dolce_category` follows `entity_type` on the retyped approvals (none in this batch), and `last_modified` is set on every changed record. Both are on records that are already targets.
- Written in chunks with a local commit between them (the clean-tree guard), squashed to one commit on data main 36476b3a. The apply now starts alias lists from the stored aliases and refuses an empty or dropped alias (the batch 2 fault, described in its evidence).

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b4.json`)

- **entities.json:** 1269 entities before and after, no id added or removed. Entities whose object differs: **100**, equal to the 100 frozen target ids (0 changed that are not targets, 0 targets unchanged). Envelope differences: none. Fields changed: approve:aliases x 3; approve:description x 90; approve:description_provenance x 90; approve:last_modified x 90; approve:status x 90; merge:last_modified x 2; merge:merged_into x 2; merge:status x 2; reject:last_modified x 8; reject:rejected_at x 8; reject:rejected_reason x 8; reject:status x 8. Each equals what its row says (content mismatches: 0). Aliases are added, and removed only where the record's `drop_alias` says so ({'ent-871': 'H100 secure enclaves', 'ent-873': 'PCT'}; an explicit allow-list, the apply refuses any other dropped alias): other stored aliases lost 0, empty aliases 0, listed drops applied.
- **entity_embeddings.json:** 768 vectors before, 858 after: **90 vectors added or changed** (90 new, 0 re-embedded), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 90.
- **Name collisions:** none among live (approved or proposed) names and aliases after case and punctuation folding (0 in the result, 0 in the base).
- **Canonical bytes (6a):** written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs. Staged sha256: entities.json a7a28972d7585b6f67949cb64b6628a63d3efc139410df0b034b38e14a875527, entity_embeddings.json b3ccbbe7211f440d1956e599c0ac2ed6925c66ad55ee451c9d13a05ecc4cca47.
- Status counts after: approved 858 (was 768), proposed 350 (was 450), deprecated 37 (was 35), rejected 24 (was 16).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt (one rebuild after batch 6, t/1775#9); `source_evidence_index.json` is not regenerated (8a).
- Size: see t/1845.
