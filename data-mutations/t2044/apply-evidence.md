# t/2044: vectors for the approved entities that lack a current one

Frozen record: `frozen_t2044_entity_vectors.json` (file-level target, record hash `fa89deebbd07778e7fd2305932b676c603b994ef9a456e5c4762831e4c748dce` from `freeze_record_check.py hash`; the hash covers targets only, so it equals t/1844's, whose target is the same file). Its `go` field names t/2044#1 until the TL's go comment exists; only that field is set then.

## What was run

`Update-EntityEmbeddings` (local all-MiniLM-L6-v2, $0, no API) on a scratch worktree at data main `ae3940b5`, then the line endings normalized to LF (the writer wrote CRLF on Windows; git's `text=auto` would do the same at commit, so the committed bytes are LF as the base).

## Scope finding

TL's count: 150 of 1,275 entities have no vector. 144 of those are not approved (46 deprecated, 57 proposed, 41 rejected) and are outside the vector scope by design (`Test-EntityVectorEligible`: approved and not a merge tombstone, t/4450). The 6 approved ones are ent-1303..1308. The run also embedded 3 approved entities whose embedded source (name, aliases, description) had changed since their vector was made: ent-204, ent-305, ent-335 (the writer's `_src_hash` check). So: 9 records written.

## Parity (script over `git show HEAD:` and the working file)

- Envelope `_schema_version`, `_doc`, `model`, `dim`: equal. `last_modified` 2026-12-10 to 2026-12-11.
- `vectors`: 1,125 to 1,131 records; the 1,125 old ids keep their order; 6 added (each `name_vector` and `description_vector`, 384 values); no id removed; 3 changed (ent-204, ent-305, ent-335); the other 1,122 records are equal.
- `_src_hashes`: 6 added, the same 3 changed, none removed.
- LF, 0 CR. Size 10,752,596 to 10,809,855 bytes. sha256 `09401ee623b22743920f90c7fc2dc869c8e6bd6d4eb6de5614c3a826546e80eb`.

## Undo

`git revert` the merge commit.
