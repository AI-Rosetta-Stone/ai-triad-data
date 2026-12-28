# t/3403 (8a): rebuild taxonomy/Origin/source_evidence_index.json (T2 derived-file data-mutation)

Anchor: t/3403. Go: t/3403#7 (after data #220). No model calls; cost 0. Also covers t/3496 (data #221).

## Inputs
- data: ai-triad-data origin/main `1fbc44fe29d2b12561c6ac1a1758376e26df2ced` (#220 and its source_index rebuild), a clean worktree.
- sources: ai-triad-sources `8ab7de24aa27d68a10ba17077596fb142fbf3e8a` (= origin/main), read from the shared checkout; its only local changes are untracked files under `_inbox/`.
- builder: `scripts/build-evidence-index.py`, git blob `08078305cde177e42f87353fcfcf8e5beb332550`, research main `ad44d57dd410b0c25cdf5571bd68249458e518eb`.

Command: `python -I scripts/build-evidence-index.py --out <outside both roots> --data-root <data> --sources-root <sources>`, run twice: byte-identical.
Output: sha256 `4e3ef34527a64f043960e49421e7df47a7b29aab08d6f49196c002ac7e99775e`, 15,039,591 bytes. Replaced: `7b802a25e14cfdf635712085f20700c4a47f83a89b2d4c0447e34d64e1c4db75` (14,968,800 bytes, from #209).

## Counts (nodes / facts / key points)
Before 1,205 / 9,295 / 9,941. After 1,205 / 9,355 / 9,977. No node enters or leaves.

Links removed: 8, all from three of the four summaries corrected by #220 (the old wording).
Links added: 104. 8 are the corrected ones. 96 come from summaries changed on main since #209, not from #220:
fine-tuning-aligned-language-models-compromises-safety-2026 (45), generative-ai-political-campaigns-evaluating-usage-2026 (24),
humans-show-limited-ability-distinguish-human-authored-from-2026 (22), kohls-et-al-v-california-ab-2839-legal-challenge-2026 (5).
Their summaries came with #216 (one also touched by #219).

## Dependants now stale
39 nodes have changed fact text, so their `entity_mentions` sei: buckets and entity-extraction proposals are stale;
39 nodes have a changed document count, which the BDI evidence-boost weights read. None is re-run here.

## Rollback
Restore the #209 blob (its own T2 round).
