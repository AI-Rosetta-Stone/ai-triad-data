# t/1521 apply evidence: entity registry (CPPA alias, California Privacy Protection Agency, three surname-only entities)

**Authorization:** TL t/1521#1 and p/37#842 (go ahead via /data-mutation); content: Comp-Linguist t/1521#2 (decisions 1, 2 and 4; item 3 declined below). Hash-bound go: to be recorded by the TL on t/1521 before merge.

**Change** (`Import-Entity`, the registry's own write path, run on this worktree; no text splice):
- `taxonomy/Origin/entities.json`:
  - ent-420 'Colorado Privacy Act': aliases `['CPPA']` -> `[]`; `source_refs` `[machine-unlearning...]` -> `[]`, `source_refs_basis` -> `{}`, `source_refs_status` `attributed` -> `none-matched` (the only ref is a document with 0 mentions of Colorado; CPPA there is Canada's act, CL t/1521#2).
  - ent-388 'Watson', ent-431 'Kaplan', ent-432 'Bennett': `status` approved -> proposed (surname-only, identity unconfirmed; E4 reads approved only, so they are no longer matched).
  - new ent-467 'California Privacy Protection Agency' (institution, non-agentive-social-object, approved, description_provenance ai-drafted, aliases none: no bare 'CPPA' anywhere, three referents in the corpus; source_refs 2026-ai-laws-update-key-regulations-practical-guidance-2026).
- `taxonomy/Origin/entity_embeddings.json`: ent-420 re-embedded (its aliases feed name_vector) with its `_src_hashes`; ent-467 added; the vectors and `_src_hashes` of ent-388, ent-431, ent-432 removed (proposed records carry no vector), with `Write-EntityStoreAtomic`.

**Not done:** the optional Canadian 'Consumer Privacy Protection Act' entity (CL item 3): the registry has no source text to ground its description and status. `entity_mentions.json` is stale until its own regeneration (it is not an input of the full run's E4). The E4 re-run on the smoke and published stores is a $0 step after the full run.

**Dry-run, structural (against origin/main e7a75474):** entities changed = ent-388, ent-420, ent-431, ent-432 (only the fields above and `last_modified`), added = ent-467, removed = none, order of the 466 existing kept; envelope differs only in `entity_count` (466 -> 467) and `last_modified`. Embeddings: vectors changed = ent-420, added = ent-467, removed = ent-388, ent-431, ent-432; `_src_hashes` the same; nothing else differs; envelope unchanged.

**Canonical bytes:** both files were written by the module's writers (the working files are CRLF, the committed blobs LF by `.gitattributes`); the round-trip is checked on the committed blob after the commit.

**Second agent:** recount on the committed tree: entities changed/added/removed as above, the three proposed records, aliases of ent-420 empty, ent-467 present with no alias, vector set differences as above, record hash by `python3 .github/scripts/freeze_record_check.py hash` equals `sha256` in the record.

Rollback: `git revert` the write commit.
