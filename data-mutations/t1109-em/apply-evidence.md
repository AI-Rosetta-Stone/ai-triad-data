# t/1109: regenerate entity_mentions.json after data#109, sources#13/#14 and the data#111 evidence index

**Why:** data#109 re-summarized 12 documents, so the `summary:<doc>` containers of entity_mentions.json are stale (as after t/1076, data#108).
**Change:** whole-file replacement of `taxonomy/Origin/entity_mentions.json` with the `Update-EntityMentionIndex -Force -Status approved,proposed` output (research main 518c2448c, sources worktree at 66b6f1a1, data tree = 6d59116d plus the data#111 evidence index, equal to main 0dc9bf2b apart from record files), CRLF turned into LF. Pre sha256 efab9243... (1,616,712 bytes, = #108's output), output sha256 **6026898bfa6aa33155d333d415b97db822788bdd3230eae203513df15a92b1de** (1,624,133 bytes, LF, 0 CR).
**Determinism:** two independent parallel runs (1 h 36 min each) are equal after normalization (last_modified and every container's extracted_at removed): normalised sha256 e8836398ab6615752e1e4418670a597c7ad4e3f6d3d1c6dcdca81c749cc6e443 for both. The raw LF outputs differ only by those timestamps (run2 LF sha 7ff1a2a3...). Committed output is run1. Bind the go to the output sha256 above; a rebuild reproduces it by the same normalized comparison, not byte for byte.
**Record:** `data-mutations/t1109-em/frozen_t1109_entity_mentions.json`; record_hash (the path only) is fa20fd9e..., the same as #108's record.
**Counts (before -> after):** containers 3,398 -> 3,418 (own 3,355 -> 3,375; node:* 43 -> 43), mentions 5,243 -> 5,282.
**Dry run, apply:** apply_t1109.py checked the base blob against pre_sha256 and the output against output_sha256 (0 problems), then wrote it (LF).
**Rollback:** git revert.
