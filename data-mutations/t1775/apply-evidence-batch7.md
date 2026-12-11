# t/1775 batch 7: entity curation (93 entities)

Frozen record: `frozen_entity_curation_batch7.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#58`, `sha256` = `774e717278c5c281dd9c029bfa103d6a01fed410b995607542c2c054c1f98e7c` (equals `freeze_record_check.py hash`). 94 targets: 93 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 86 vectors). Authorization: TL go t/1775#58.

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10), from `curation_batch7.json` only, 5 calls of at most 20 (93 proposals), on a scratch git worktree of this repo, with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 86 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 913237d5 was git blob a3e2d8eeedaea252fa34877817122209f5945277. Checked: yes. `entity_embeddings.json` base blob 96d03a7678556895985735091d67674bc8c696a5, also as pinned.
- Dispositions applied: 85 approve (status approved, the record's description, `description_provenance: ai-drafted`; retyped: none), 3 merge (ent-634 into ent-1268; ent-651 into ent-342; ent-680 into ent-967: `deprecated` plus `merged_into`), 4 reject (ent-894, ent-948, ent-1021, ent-1128; reason and day as in the record), 1 alias add.
- **Derived fields** (TL p/37#1111): `dolce_category` follows `entity_type` on the retyped approvals (none in this batch), and `last_modified` is set on every changed record. Both are on records that are already targets.
- Written in chunks with a local commit between them (the clean-tree guard), squashed to one commit on data main 913237d5. The apply now starts alias lists from the stored aliases and refuses an empty or dropped alias (the batch 2 fault, described in its evidence).

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b7.json`)

- **entities.json:** 1269 entities before and after, no id added or removed. Entities whose object differs: **93**, equal to the 93 frozen target ids (0 changed that are not targets, 0 targets unchanged). Envelope differences: none. Fields changed: alias_add:aliases x 1; alias_add:last_modified x 1; approve:aliases x 2; approve:description x 85; approve:description_provenance x 85; approve:last_modified x 85; approve:status x 85; merge:last_modified x 3; merge:merged_into x 3; merge:status x 3; reject:last_modified x 4; reject:rejected_at x 4; reject:rejected_reason x 4; reject:status x 4. Each equals what its row says (content mismatches: 0). Aliases are added, and removed only where the record's `drop_alias` says so (none in this batch; an explicit allow-list, the apply refuses any other dropped alias): other stored aliases lost 0, empty aliases 0, listed drops applied.
- **entity_embeddings.json:** 1040 vectors before, 1125 after: **86 vectors added or changed** (85 new, 1 re-embedded), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 86.
- **Name collisions:** none among live (approved or proposed) names and aliases after case and punctuation folding (0 in the result, 0 in the base).
- **Canonical bytes (6a):** written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs. Staged sha256: entities.json 2157e52fbc74edfa559fb7d982122317879563c994965571de0f958c462785fb, entity_embeddings.json c004fc0a658c268f5469b4ba8e12ab0605fcd6be518179ca82d792ee575fa574.
- Status counts after: approved 1125 (was 1040), proposed 57 (was 149), deprecated 46 (was 43), rejected 41 (was 37).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt (one rebuild after batch 6, t/1775#9); `source_evidence_index.json` is not regenerated (8a).
- Size: see t/1845.
