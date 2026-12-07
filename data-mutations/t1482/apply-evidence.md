# t/1482 apply evidence: backfill of missing POV aphorisms (T1481)

**Authorization:** TL go on t/1482#1 (PI request t/1481; est. $0.03, cap $0.25). Hash-bound go: to be recorded before merge.

**Run:** `Invoke-AphorismBatch -Concurrency 5` (no -Force) on this worktree, model gemini-3.5-flash-lite: Generated 139, Skipped 889, Failed 0, Duplicates 0. About 139 calls; the cmdlet does not report usage, so the cost is the estimate (~$0.03), well under the $0.25 cap.

**Counts:** the ticket's 141 = TL count script's 'missing-eligible' (acc 36, saf 55, skp 50). 139 were generated; the 2 left (`saf-intentions-256`, `saf-beliefs-281`) carry `superseded_by` (retired nodes), which the cmdlet skips on purpose (t/4356) and the count script does not know about. After the run the count script reports 0 / 2 / 0; the 2 are the superseded nodes.

**Structural 0-collateral proof (vs origin/main):** node ids and order identical in all three files; exactly 139 nodes differ; for each, the only differing top-level key is `graph_attributes` and within it only `aphorism`; no envelope field differs.

**Word counts of the generated aphorisms:** {4: 3, 5: 14, 6: 53, 7: 39, 8: 20, 9: 3, 10: 4, 11: 2, 12: 1} (words: count of nodes).

**15 random samples for Comp-Linguist's spot-read (seed 1482):**
- acc-beliefs-133: Automate the task to rescue the purpose.
- skp-beliefs-308: Each copy fades what the master never wrote.
- acc-intentions-140: Purge the artifact, preserve the momentum.
- saf-intentions-247: Dissolve the firm before the failure.
- saf-beliefs-278: Extract the direction before the model acts.
- skp-beliefs-310: Robots pay no taxes, leaving states behind.
- skp-intentions-174: Query the database, not the PDF.
- saf-intentions-254: Apply old law to new minds.
- saf-beliefs-284: Narrow gains compound into broad displacement.
- skp-beliefs-306: Aggregate growth hides the quiet theft.
- acc-intentions-129: Build the sandbox; do not ban the foundation.
- acc-intentions-138: Model the dividend, build the engine.
- saf-beliefs-293: Scraped data silenced leaves no paper trail.
- acc-beliefs-131: Skill cannot outrun its demonstration.
- skp-beliefs-328: Code removes the gatekeeper to keep the gate.

Rollback: `git revert` the write commit.
