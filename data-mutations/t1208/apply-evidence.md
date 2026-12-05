# t/1208: 14 new summaries (data half; the sources half is the metadata.json PR)

**Authority:** TL output-hash go t/1208#18 (p/37#615), bound to digest_summaries `7f7b09b45eddc1f6af578242336eee1969aa746754f340cde682b7f354acf3a5` (sha256 of the 14 sorted `path output_sha256` lines; the record carries it). record_hash over the 14 target paths: `80d202f597b5ed0a341b34d2d8c3216935879286a09ba460a8f9c3dae22d35dc`.
**Change:** 14 NEW files `summaries/<id>.json`, the re-summary (gemini-3.5-flash-lite, prompts on research main 37beb7798, taxonomy 3.4.0, scratch roots, ForceAll) of the 14 registered sources whose metadata said summary_status current but whose summary file was never committed here (t/1208 B2). No existing file changes. Spend $0.3873 for the 14 (the run's $0.4926 includes $0.1053 for 4 discarded documents, t/1208#16).
**Dry run and apply:** `apply_t1208_summaries.py` refused an existing target, a hash mismatch or a doc_id different from the file name; 0 problems; wrote 14.
**Read-back:** from the committed tree (see the PR body / ticket).
**Not touched:** 5 UNTRACKED files of the same ids in the shared data checkout (harvest WIP, 2026-11-03); their owner is asked to delete them after this merges.
**Follow-ups (own T2s, playbook 8a):** sources-index.json and _index.json refresh, source_evidence_index.json, entity_mentions.json.
**Rollback:** `git revert` of the merge commit. Merge order: sources, then data, back to back, pinned.
