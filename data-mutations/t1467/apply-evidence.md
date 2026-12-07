# t/1467 apply evidence: entity registry alias curation (values only)

**Authorization:** t/1467#4 (TL p/37#794, Comp-Linguist p/70#429, Shared Lib p/95#70). Hash-bound go: to be recorded by the TL on t/1467 before merge.

**Change** (`Import-Entity`, the registry's own write path, run on this worktree; no text splice):
- `taxonomy/Origin/entities.json`: ent-159 aliases `['GPTs']` (drops 'autoregressive models'); ent-235 aliases `['TLS','Secure Sockets Layer','Transport Layer Security']` (drops 'SSL'); new ent-466 'Jared Polis' (person, proposed, aliases 'Jared Polis','Governor Polis','Gov. Polis', description 'Governor of Colorado.', provenance ai-drafted). ent-415 untouched. `entity_count` 465 -> 466.
- `taxonomy/Origin/entity_embeddings.json`: the name vectors of ent-159 and ent-235 re-embedded (aliases feed name_vector) and their `_src_hashes`; ent-466 has no vector (proposed).

**Dry-run, structural (against origin/main)**: entities changed = ent-159, ent-235 (only `aliases` and `last_modified`), added = ent-466, removed = none, order of the 465 existing kept; envelope differs only in `entity_count` and `last_modified`. Embeddings: vectors changed = ent-159, ent-235; added none; removed none; 458 -> 458; `_src_hashes` changed = the same two; the only other difference is the envelope `last_modified`.

**Not in this write:** `entity_mentions.json` (stale until its own regeneration), the full run's entity pass. The mention index is not an input of the full run's E4.

**Canonical bytes:** both files were written by the cmdlet's own writers; the working files are CRLF and the committed blobs LF (`.gitattributes` `*.json eol=lf`); round-trip is checked on the committed blob after the commit (below).

Rollback: `git revert` the write commit.
