# t/1249: regenerate source_evidence_index.json after the third mojibake repair (data#119)

**Why:** playbook 8a: the derived index is stale after summaries change. CL ruling t/1249#23: one more index rebuild after the third data PR, as its own T2; entity_mentions is not rebuilt (shown unaffected, t/1249#22).
**Change:** whole-file replacement of `taxonomy/Origin/source_evidence_index.json` with `scripts/build-evidence-index.py` output (research origin/main 93658b2a4, builder blob e6265765, unchanged since the last index; data bf47a799 = main after data#119; sources 7765cdf0). Pre sha256 03a9a09e28285f734c1de2fcade15ac8b9ff0176e3dd27dd417b6b07dcc09dd5 (9,481,559 bytes, equals main), output sha256 **17968b2e5277e151f05de415c7f3a7e2783389a04e660f6272d4b98a04ea3086** (9,481,589 bytes, LF, 0 CR).
**Determinism:** two builds byte-identical.
**Counts (before -> after):** nodes 1050 -> 1050; facts 5678 -> 5678; keyPoints 10920 -> 10920; mojibake pattern hits (letter+U+00C6+letter, spaced U+00F9) 41 -> 19.
**Diff explained:** same nodes, same list lengths; 22 entries differ in 19 nodes, every one in `keyPoints[].verbatim` (no facts, no other field, no other node). They follow from the 26 spans repaired in data#119 (24 summaries); some spans share an index entry or are clipped to 200 characters.
**Dry run, apply:** apply_t1249_idx2.py checks the base blob against pre_sha256 and the output against output_sha256, then writes it (LF).
**Rollback:** git revert. **No spend.**
