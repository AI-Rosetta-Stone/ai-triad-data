# t/1249 (second set): repair mojibake in the spans the quote guard resolves EXACT or SNAPPED, and in excerpt_context

**Why:** data#116 repaired the 239 key-point verbatim spans that were a substring of the repaired snapshot. CL (p/70#330): the other 137 failed that verifier on layout, not characters; re-check them with the quote guard's own letters-only comparison and repair those that resolve EXACT or SNAPPED; yes to the 13 excerpt_context repairs; hold the index rebuild for this PR.
**Rule:** `new = Repair-SnapshotMojibake(old)`, changed only when `Resolve-VerbatimQuote` (Get-VerbatimSource over Repair-SnapshotMojibake(snapshot.md)) returns exact or snapped for `new`. The stored text is the pure inverse, not the guard's own stored form.
**Result of the guard on the 131 unverified verbatim spans (with a snapshot):** EXACT 26, SNAPPED 49, INTERLEAVED 26, DROPPED 30. On the 13 excerpt_context values: EXACT 11, DROPPED 2.
**Change:** 86 string values in 51 summaries (75 `key_points[].verbatim` spans, 11 `key_points[].excerpt_context`), token swap at each path; every other byte unchanged. **Not changed (64):** 26 interleaved, 30 dropped, 2 dropped excerpt_context, 6 spans in documents without a snapshot here; with the guard outcome per span in `remainder_for_cl_t1249b.json`.
**Proof (make_outputs_t1249b.py):** per file, the parsed output equals the parsed input except at the listed paths, where it equals the frozen new text; each path held the frozen old text; no CR.
**Counts, all 902 summaries (pattern letter+U+00C6+letter or spaced U+00F9):** hits 191 -> 79; summaries with a hit 87 -> 50 (after data#116; the original corpus had 500 in 140).
**Digest:** digest_outputs 8832aa8785ad0a5e9efbcb6ba446125a7a3d2a63e665463cef7989f7b8166325; record_hash 1198e43e5a669d796552f744fa10fb50ba5ad2d569a8cded10beb5eee1a73d0c.
**Base:** data main after data#116 (4ecd04cf2); sources 7765cdf0; research 1503bc78e. **No spend.** **Dry run:** 0 problems; apply wrote 51 files.
**After the merge:** source_evidence_index.json (and entity_mentions) are regenerated once, as their own T2s (playbook 8a), with the pattern count before and after.
**Rollback:** git revert.
