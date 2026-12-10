# t/1775 batch 1: entity curation, legislation and institution (111 entities)

Frozen record: `frozen_entity_curation_batch1.json` (Comp-Linguist's), copied byte for byte, **unchanged**. `go` = `t/1775#16`, `sha256` = `a848e827e653ada47727052769d77fffbf5451fafd366a31c336f5d8420ca656` (equals `freeze_record_check.py hash`). 112 targets: 111 ids in `taxonomy/Origin/entities.json` plus `taxonomy/Origin/entity_embeddings.json` (file-level, as t1707; `embedding_vector_ids` lists the 101 vectors). Authorization: TL go t/1775#16 (re-go after the embeddings file became a target; t/1775#13 is void).

## What was run

- `Import-Entity` (ai-triad-research origin/main fe83c0d10, which has the #6540 rejected fields and the t/4450 tombstone rule), from `curation_batch1.json` only, 6 calls of at most 20 (111 proposals), on a scratch git worktree of this repo (`C:\tmp\powershell\t1775-b1\data`), with `-Path` and `-EmbeddingsPath`. No model call, no spend; the 101 vectors are all-MiniLM-L6-v2 through the module's own embedder.
- **Base pin, refused otherwise:** the apply read the record's `base` block and refused unless `entities.json` at data commit 9300f7f2 was git blob 72e77c7e163afe8c3b53a61abad1314522581fed. Checked: yes. `entity_embeddings.json` base blob 3434d581d2276531c312773e0134f4fc2c21262a, also as pinned.
- Dispositions applied: 99 approve (status approved, the record's description, `description_provenance: ai-drafted`; 6 retyped: ent-620, 733, 758, 1094 to artifact, ent-1036 to event, ent-755 to legislation), 5 merge (ent-671, 710, 957, 1052 into ent-213; ent-889 into ent-336: `deprecated` plus `merged_into`), 5 reject (ent-388, 431, 432, 1003, 1112: `rejected` with reason and 2026-12-10), 2 alias adds on the older approved ent-213 (3 aliases) and ent-336 (2 aliases). ent-466 is not in the record and was not touched. The six generic Executive-Order aliases Comp-Linguist left out were not added.
- One deviation from the record to say plainly: for the 6 retypes the apply also sets `dolce_category` to the new type's category (artifact: non-agentive-functional-artifact, event: perdurant, legislation: normative-description), as the t/1716 retypes did; the record does not mention it. It changes 6 fields on 6 records that are already targets.
- The write went in 6 chunks with a local commit between them (the data repo's clean-tree guard refuses a second whole-file write over uncommitted changes); the chunks were squashed to the base before this commit, so the PR has one commit on top of data main 9300f7f2.

## 0-collateral, measured on the staged blobs (script `C:/tmp/c/t1775_verify.py`, output `t1775_verify_b1.json`)

- **entities.json:** 1,269 entities before and after, no id added or removed. Entities whose object differs: **111**, equal to the 111 frozen target ids (0 changed that are not targets, 0 targets unchanged). The only envelope field that changed is `last_modified` (2026-12-09 to 2026-12-10). Fields changed by disposition: approve 99 x status, description, description_provenance, last_modified (+6 x entity_type, dolce_category); merge 5 x status, merged_into; reject 5 x status, rejected_reason, rejected_at; alias_add 2 x aliases; each also last_modified. Each of the 111 equals what its row says (content mismatches: 0).
- **entity_embeddings.json:** 501 vectors before, 600 after: **101 vectors added or changed** (99 new for the approvals, 2 re-embedded for ent-213 and ent-336 whose aliases changed), equal to the record's `embedding_vector_ids` (0 outside it, 0 expected but unchanged); no vector removed; `_src_hashes` changed for exactly those 101; the only envelope field that changed is `last_modified`.
- **Name collisions:** no live (approved or proposed) entity name or alias equals another's after case and punctuation folding: 0 in the result (0 in the base).
- **Canonical bytes (6a):** both blobs written through the module's `Write-EntityStoreAtomic`; no CR in the staged blobs (none in the base either), so line endings are unchanged. Staged sha256: entities.json 5070024db04cbf8476f5d43c3a68c49cfbb9555dde5f3ab47160b63c1cb79197, entity_embeddings.json 12ae56a755fffebc29369c5ed753516bd3914c484776d52c754c1a98713d7436.
- Status counts after: approved 600 (was 501), proposed 636 (was 741), deprecated 28 (was 23), rejected 5 (was 0).
- Size: entity_embeddings.json 11,613,442 bytes before, 13,908,573 after (+2.3 MB for 99 entities); entities.json 1,118,182 after. The file grows by about 23 KB per approved entity, so batches 2 to 6 (about 480 more approvals) add about 11 MB: a size ticket is needed before the last batches (t1707 noted the same).

## Not done here

- Comp-Linguist's recount on the **committed** blob (element 8) follows the push.
- `entity_mentions.json` is not rebuilt in this batch (one rebuild after batch 6, t/1775#9). Until then the 99 newly approved entities have no mention links.
- Dependants stale after merge (8a): `source_evidence_index.json` is not regenerated here.
