# t/3403: ten corrections to four saved summaries (D-286)

- **Authorization:** the PI, D-286 (t/3403#5); Tech Lead go, t/3403#7 (merge only after t/3377).
- **Edit list:** `edits.json`, committed before the write. Ten corrections; two of them are removals of a claim, and two further field edits are the ones D-286 names (`temporal_bound`, `sample_size`).
- **Script:** `ai-triad-research` `research/comp-linguist/analyses/t3403/apply.py`. It refuses unless each old text occurs exactly once in its field.
- **Diff:** 4 files, 10 lines added, 48 removed (the two removed claims). Each output is byte-identical to its canonical serialization.
- **Position references:** the removed claims were the last two of three, so no remaining claim moves. `source_index.json` and `source_evidence_index.json` identify claims by text, not position. `claims/v2/` ids come from source offsets, not summary positions. No key such as `claim_index` turned up outside `debates/`.
- **After merge:** read the automatic `source_index.json` rebuild, rebuild `source_evidence_index.json`, post before-and-after counts.
- No AI calls; no re-summarising.
