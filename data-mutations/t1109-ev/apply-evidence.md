# t/1109 (t/1083 repeat): regenerate source_evidence_index.json after data#109 and sources#13/#14

**Why:** data#109 re-summarized 12 documents and sources#13 removed the snapshot.md of 14 marked copies; the evidence index is derived from summaries (and the sources tree), so it is stale. Same regeneration as t/1083-b (#107).
**Change:** whole-file replacement of `taxonomy/Origin/source_evidence_index.json` with `scripts/build-evidence-index.py` output (research main 518c2448c, data worktree at 6d59116d, sources worktree at 66b6f1a1). Two runs byte-identical. Pre sha256 5429cf46... (9,345,848 bytes; equals the #107 output), output sha256 **b9b118ff91307cfd49cf3b4114ccc74862e2eaefda7fd26640075a2d7057ff44** (9,405,009 bytes), LF, 0 CR.
**Record:** `data-mutations/t1109-ev/frozen_t1109_evidence_index.json`; record_hash over the single target path is f07d0ee3... (the same path as #107's record, so the same hash): the go must name the OUTPUT sha256 above.
**Counts (before -> after):** nodes 1036 -> 1040 (4 added, 0 removed, 130 changed), facts 5507 -> 5570, keyPoints 10820 -> 10855, via 2601 -> 2602, chunk_of 154 -> 154. Links to the 12 re-summarized documents: facts 30 -> 93, keyPoints 64 -> 99 (this is the effect of data#109).
**Dry run, apply:** apply_t1109.py checked the base blob against pre_sha256 and the scratch output against output_sha256 (0 problems), then wrote it (LF).
**Not in this change:** entity_mentions.json (next, own record and go). Rollback: git revert.
