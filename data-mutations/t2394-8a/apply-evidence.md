# t/2394 (8a): regenerate taxonomy/Origin/source_evidence_index.json after the re-summarise (#196) (T2 derived-file data-mutation)

Anchor: t/2394. Second Opinion: t/2394#30 (Proceed with conditions, bound to the sha256 below). Hash-bound go: **t/2394#31** (Tech Lead). Quality recounts the committed file before merge.

## Inputs (all read-only; re-checked immediately before the write)
- data: ai-triad-data origin/main `b8488505f` (this branch's base). Between `2f7ecd155` (the #196 merge, what Second Opinion reproduced) and it only `taxonomy/Origin/source_index.json` differs, which the builder does not read; `summaries/` and the taxonomy POV files are unchanged since 2f7ecd155. The committed index on main is still `606d3ac1c1be7269069f37a88c52443f0ce0e2c07489796148fe56f73d51fa00` (the rollback blob).
- sources: ai-triad-sources origin/main `7f7fe50`, the 955 `metadata.json` files only (a tree built from `git show`; the shared checkout's uncommitted edits were never read).
- builder: `scripts/build-evidence-index.py`, git blob `bd3f6f933405adf4996d922d728baacd4c0b9a49` (research main `820061dd7`).

## Command and reproduction
`python -I scripts/build-evidence-index.py --out <outside both roots> --data-root <data> --sources-root <sources>`; run twice on `git archive origin/main summaries taxonomy` at b8488505f, and twice earlier at 2f7ecd155, and by Second Opinion twice: **all byte-identical, sha256 `13553392f0ad21e1793c0b4323f5c259214d4c69f8bec83c59664438aaeae7b9`** (11,232,845 bytes). The output is canonical (round-trips through the builder's serializer). No model calls; cost 0.

## Acceptance (to be re-run on the committed blob, and by Quality)
sha256 as above; 1,205 nodes (from 970 summaries; 183 marked copies folded, 2,855 via-tagged entries, 158 chunk_of-tagged, 0 invalid marks); 9,287 facts; 9,932 keyPoints; `doc_position` on facts: supports 9,076, neutral 173, disputes 21, historical 8, qualifies 6, timeless 2, qualified 1; 0 index nodes outside the taxonomy.

## Effect vs the committed index (t/2354)
Nodes 1,091 to 1,205 (205 only new, 91 only old); facts 6,081 to 9,287; keyPoints 11,337 to 9,932; disputes 3 to 21. **90 taxonomy nodes lose all their evidence (208 entries)** because the re-summarise stripped links it judged invented: their evidence briefs go empty until t/2399's re-run (recorded for the PI, not blocking). `qualified` (1 fact) and `timeless` (2) are new `doc_position` values, passed through as the summaries wrote them; Comp-Linguist rules whether `qualified` equals `qualifies`; if so the normalisation goes into the t/2399 pipeline fix and the next index.

## Frozen record and rollback
`data-mutations/t2394-8a/frozen_source_evidence_index.json`: one whole-file target, record hash `f07d0ee3e4612509a28c31f828dda204a1bf5516c94dde9586f1018d12f0e569`, `file_sha256` of the blob. Rollback: restore blob `606d3ac1...` (its own T2 round).

## Not regenerated (accepted stale until t/2399's re-run, TL t/2394#31)
`entity_mentions`, the extraction proposals, the BDI boost weights (`assignWeights.ts`).

## First-day watcher
PowerShell: evidence-brief errors and empty-brief counts on prod for 24 hours after the data sync; stop action is the rollback.
