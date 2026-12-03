# t/1059 part 2: re-point live taxonomy references from duplicate copies to their canonicals

Go: TL t/1059#8 and the hash-bound go on t/1059 for record sha256 `74416fe59002dc0925bd5218b864468191723e6da5ab980b799f4cd715c788af` = freeze_record_check's record_hash(targets) over the 16 target ids (12 nodes, 4 entities). **History:** the first record (detail hash `85d4f45a026d94c970a85d09c8780d85a98f31827af04f3a7196d156662c6812`, TL hash-bound go) lacked the `go` ref and `targets` that the repo's freeze_record_check.py requires, so it was re-issued in the standard format with the same per-change detail kept under `detail`; the written content did not change, base ai-triad-data main `b01bc1e7da715c0fdc3893d827b6c6090c31db58`. Record: `data-mutations/t1059/frozen_t1059_repoint.json`. No AI spend.

## Change
22 reference lines in 4 live taxonomy files (taxonomy/Origin): 12 node `source_refs` replaces (accelerationist 187; safetyist 274, 283, 284, 323, 325, 326, 327, 330, 371; situations 422, 424), entities ent-116, ent-126 and ent-127 (copy dropped, canonical already present) and ent-308 (first copy replaced by the canonical, second dropped). Commit 1 applies the record exactly; commit 2 is one extra value under the TL's ruling (t/1059 p/37#453).

## Writers
accelerationist/safetyist/situations through Read-PovTaxonomyFile / Write-PovTaxonomyFile (round trip byte-identical). entities.json is not in lib/data-formats/file-writers.json (the canonical funnel refuses it); it is written by Write-EntityStoreAtomic (ConvertTo-Json), whose only measured difference is CRLF line endings, stripped to LF (the repo pins *.json eol=lf) and then checked: every touched file equals JSON.stringify(parse(file), null, 2) + "\n".

## Diff (commit 1 + 2 against base)
accelerationist.json 1/1, safetyist.json 9/9, situations.json 2/2, entities.json 7 added / 15 removed (6/14 from the record plus the one basis line). `git diff --check` clean; 0 CR in all four files at base and at head; no whole-file rewrite.

## Basis decisions
- ent-308: both copy bases were mention-verified; the canonical keeps mention-verified (no choice needed).
- ent-127: the dropped copy `incentive-aware-ai-regulations-credal-characterisation-2026-3` was quote-attributed; the canonical `...-2026-2` was mention-verified. TL ruling: set the canonical's basis to quote-attributed. **Before:** `"incentive-aware-ai-regulations-credal-characterisation-2026-2": "mention-verified"`; **after:** `"quote-attributed"` (entities.json line 3493, commit 2).
- ent-116, ent-126: the dropped copy bases were mention-verified; the canonicals are mention-verified and quote-attributed; nothing lost.

## Read-back (committed tree, git show HEAD:<path>)
0 of the 14 copy ids remain in the four files; node and entity counts equal base (229, 390, 459, 465); with source_refs and source_refs_basis removed from every entity, base and head are identical; every changed line names a copy or canonical id; canonicals present (openais-disconcerting-hack...: no file cites its copy, so nothing was re-pointed to it).

## Derived indexes: base-versus-branch comparison (not committed)
Scratch regeneration against a clean sources worktree at main dfa17240; none of these reads node or entity `source_refs`:
- source_index.json: identical to the committed file (empty diff).
- entity_mentions.json (Update-EntityMentionIndex, full run, about 74 minutes each, deterministic regex, no AI or network): base b01bc1e7 and this branch give the same content: 3,333 own containers, 43 preserved node containers, 5,059 mentions, 785 aliases, 0 differing containers; only `last_modified` and per-container `extracted_at` differ (stripped). So the re-point does not change the mention index. The committed file is itself stale against base (130 containers committed against 3,376 regenerated): not part of this change.
- source_evidence_index.json: regenerating from base gives output byte-identical to regenerating from this branch, while differing from the committed file by about 6.8k added / 6.5k removed lines: stale already at base, ticketed as t/1083.
- sources-index.json: 42 lines differ (source_commit b45ee3ef to dfa17240 and some snapshot_sha256): stale since the t/1050 merge; refreshed in its own PR (t/1050 follow-up).
No regenerated index is committed here.

Rollback: `git revert` of the PR.
