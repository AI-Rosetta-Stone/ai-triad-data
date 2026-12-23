# t/2934 (8a): rebuild taxonomy/Origin/source_evidence_index.json (T2 derived-file data-mutation)

Anchor: t/2934. Ruling: t/2934#10. No model calls; cost 0.

## Inputs (committed trees only, built with `git archive`)
- data: ai-triad-data origin/main `589f9c7112d893e9698c3f899b7db7f3af38e8e1` (includes #205 and #208). The branch base is `80f5f12a`; between the two only `taxonomy/Origin/source_index.json` differs, which the builder does not read.
- sources: ai-triad-sources origin/main `c1df9c3e3004624fcf21107f7c23ba616169e554`, the `metadata.json` files and folder names only.
- builder: `scripts/build-evidence-index.py`, git blob `60888ab18dd21f1eb54430ecc1b70c30f87a6f74`, research main `aceaaa6dbb8c8c517b1d4de22224f34f63d1401b`.

Command: `python -I scripts/build-evidence-index.py --out <outside both roots> --data-root <data> --sources-root <sources>`, run twice: byte-identical.
Output: sha256 `7b802a25e14cfdf635712085f20700c4a47f83a89b2d4c0447e34d64e1c4db75`, 14,968,800 bytes. Replaced blob: `13553392f0ad21e1793c0b4323f5c259214d4c69f8bec83c59664438aaeae7b9` (11,243,936 bytes, from #197).

## Counts (nodes / facts / key points)
committed 1,205 / 9,287 / 9,932; old builder on current data 1,205 / 9,295 / 9,941; this file 1,205 / 9,295 / 9,941. No index node is outside the taxonomy, before or after.

## 1. The difference that is not the clip (committed vs old builder on current data)
17 summaries changed since #197's data commit `b8488505f`: the 16 that #205 deliberately left different (15 re-imports and the held paper) and #208's one remap. Every changed entry belongs to one of those 17 documents (0 unexplained).
Facts 172 removed, 180 added; key points 132 removed, 141 added. Node `skp-beliefs-308` leaves the index and `saf-intentions-270` enters it; both changes come from `fools-gold-defensive-deception-against-safety-removal-2026`, the held paper, whose links now name the node #198 added.

## 2. The clip (old builder vs new builder, same inputs)
Same nodes in the same order; 0 list-length or key-set differences; only `point` differs (9,921 entries).
9,849 key points are now whole, 92 are cut at a sentence end (none under 250 characters), 0 at a word. None is shorter than today's.

## Dependants
- `entity_mentions`: reads facts' `claim`, not `point`. The clip does not touch it. The facts changes in part 1 change the `sei:` text of 88 nodes, so those buckets are stale until `Update-EntityMentionIndex` runs (alias matching, no model call); that is a separate data write.
- entity-extraction proposals: built from the same facts text; stale for the same 88 nodes until the next extraction run, which spends model calls and is not approved here.
- BDI evidence-boost weights: read document counts per node, not `point`; the count changes on 58 nodes, from part 1. They change only when the weight assignment is re-run.

## Rollback
Restore blob `13553392f0ad...` (its own T2 round). Prompt growth and reader cost: t/2934#7 and #8 (about 210 tokens a turn).
