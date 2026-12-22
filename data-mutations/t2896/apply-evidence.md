# t/2896 apply evidence

- Authorization: PI decision D-243 at t/2896#6 (4 entries approved; settlement entry dropped; nothing for the safety-supervisor topic). Claim: t/2896#7.
- Frozen list: `frozen_policy_entries.json` (pol-3432..pol-3435), record sha256 `b503f464...498c`. Entry text and per-entry corpus source: `entries_t2896.json` (`_source` is a citation, not a registry field).
- Apply script (main repo, research/comp-linguist/analyses/t2896-policy-entries/apply_t2896.mjs): reads the frozen list, asserts the input round-trips byte-for-byte through `JSON.stringify(x, null, 2) + "\n"`, asserts every pre-existing policy deep-equal, only the frozen ids added, only `policy_count` changed at top level (1631 to 1635), and the output is canonical.
- Dry run and apply printed: before 1631, after 1635, output sha256 `abcd9a5bbf7c717ca757cd4ccaf86ab6e21ba52fcdab97129687a7613cade7a8`.
- Diff: one file, 38 insertions, 1 deletion (the count). New entries sit after pol-3431 (the file is string-sorted by id). `member_count` 0 is the registry's state for an entry no node references yet.
- No `real_world_refs`, no tags: no corpus source in hand states an instrument, and none was invented.
- Not done here: Quality's recount of the committed tree; the embeddings regeneration runs from the workflow after merge; the embedding-reach re-check on the six topics follows it.
