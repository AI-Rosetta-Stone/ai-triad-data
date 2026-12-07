# t/1482 apply evidence (v2, after Comp-Linguist's FAIL on v1): backfill of missing POV aphorisms

**Authorization:** the first go (t/1482#3) was withdrawn (TL ruling t/1482#6). A new hash-bound go is to be recorded on the new head.

**What changed since v1:** the `pov-aphorism` prompt was fixed by Comp-Linguist (Beliefs as indicative statements, stay on the node, hard 3-8 words, one sentence). Prompt sha256 `71238a67146f8ca6f2f69b3941446d06804a2d8cf6e7124aba531e5b9628177f` (file `scripts/AITriad/Prompts/pov-aphorism.prompt`; it lands on main through a PowerShell train, the run used that exact file from a worktree).

**Run:** `Invoke-AphorismBatch -Concurrency 5 -Force -Id <the 139 frozen ids>` with the fixed prompt: Generated 139, Failed 0. A length check (3-8 words, no '!' or quote) found 3 misses (acc-beliefs-129, saf-beliefs-282, skp-beliefs-325); those 3 were regenerated once, then 0 misses. 142 calls in all, estimate ~$0.03 (the cmdlet reports no usage), cap $0.25.

**Structural 0-collateral proof (vs origin/main):** ids and order unchanged in all three files; exactly 139 nodes differ and they equal the frozen ids; for each the only differing top-level key is `graph_attributes`, within it only `aphorism`, which was empty before. The 2 superseded nodes (`saf-intentions-256`, `saf-beliefs-281`) stay empty by the TL's ruling.

**Word counts (words: nodes):** {3: 1, 4: 8, 5: 22, 6: 47, 7: 51, 8: 10}.

Rollback: `git revert` the write commit.
