# t/1249: regenerate source_evidence_index.json after the mojibake repairs (data#116, #117)

**Why:** playbook 8a: the derived index is stale after summaries change. CL (p/70#330) held it until the second repair PR merged.
**Change:** whole-file replacement of `taxonomy/Origin/source_evidence_index.json` with `scripts/build-evidence-index.py` output (research 628d6abf9, builder blob e6265765, data 88f5ffc1, sources 7765cdf0). Pre sha256 f346e6fc... (9,497,738 bytes, equals main), output sha256 **03a9a09e28285f734c1de2fcade15ac8b9ff0176e3dd27dd417b6b07dcc09dd5** (9,481,559 bytes, LF, 0 CR).
**Determinism:** two builds byte-identical.
**Counts (before -> after):** nodes 1050 -> 1050; facts 5678 -> 5678; keyPoints 10920 -> 10920; mojibake pattern hits (letter+U+00C6+letter, spaced U+00F9) 289 -> 41.
**Diff explained:** 436 entries differ, all in place (no list changes length). 215 come from the data repair; 227 from the builder: since the last index build (research 3d81e8c55, data#114) the builder clips each verbatim span to 200 characters instead of slicing an array to 200 elements (t/1222, #5930), which also shrinks the file by about 16 KB. Measured by building the current builder on the pre-#116 data (builder effect 227 entries, data effect 215; they overlap on a few). Pattern hits: 289 before, 288 after the builder change alone, 41 after the data change.
**Dry run, apply:** apply_t1249_idx.py checked the base blob against pre_sha256 and the output against output_sha256 (0 problems), then wrote it (LF).
**Rollback:** git revert. **No spend.** entity_mentions.json follows as its own T2.
