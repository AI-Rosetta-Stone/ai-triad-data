# t/1083 apply evidence (evidence-index regeneration, T2)

**Authorization:** TL decision option (1), t/1083#4 (p/37#463). The TL's hash-bound go on the record's hash is still to come; nothing is pushed.

**Change:** `taxonomy/Origin/source_evidence_index.json` is replaced whole with the builder output. Rollback: `git revert` the write commit.

## Builder and inputs
- Builder: `scripts/build-evidence-index.py`, git blob `c00df99f67b1e9a6586278bcaf0c8e20ee2eb7a8`, ai-triad-research `7d96677a3833b35099f5d41014d2e59d70bc0364` (clean detached worktree of origin/main). Legacy-chunk manifest: that tree's `docs/specs/source-identity-legacy-chunks.json`.
- Data base: ai-triad-data `791f8b27857ba5e6bd0e75dabf25c196d0bffe58` (after #101). Sources: ai-triad-sources `dfa172407aba0e49c56b0c59715c1efc8ee3da12` (clean detached worktree).
- Command: `python -I scripts/build-evidence-index.py --out C:/tmp/t1083/sei{1,2}.json --data-root <data worktree> --sources-root <sources worktree>`; the output paths are outside both roots. The builder reported: 1030 nodes from 888 summaries; 182 marked copies folded, 2601 via-tagged entries, 16 listed chunks folded, 154 chunk_of-tagged entries, 0 invalid marks. Warnings: 3 summaries without a source dir count as their own document (adversarialaithreatmodelingframework-aatmfv3-kaiaizen-2026, ...-2026-1, practical-tech-leader-2026); spec 6.1 check 4 not evaluated here.

## Determinism
Two runs: byte-identical (`cmp`), sha256 `b96802972d54508d0dcbcfec3e59fd852eb0035aa0729129547259c884c16ddc`, 9,340,148 bytes, 0 CR (LF, as the committed file, which also has 0 CR).

## The two committed copies
They are NOT the same file and are not kept in sync. `taxonomy/Origin/source_evidence_index.json` (9,349,299 bytes, 998 nodes) is the live one: `.aitriad.json` has `taxonomy_dir: taxonomy/Origin` and every reader joins `source_evidence_index.json` onto that. `taxonomy/source_evidence_index.json` (4,833,457 bytes, 565 nodes, a flat format with no indentation, 394 node ids shared with Origin) was last touched 2026-06-11 (a9a9782e); t/290 (8d15d499) and t/292 (6e5a164e) changed only the Origin file, and nothing reads the top-level copy. It is left untouched here; deleting it or regenerating it is a separate TL call.

## Diff vs main (Origin file)
`git diff --shortstat`: 6,782 insertions, 6,529 deletions (whole-file replacement; the t/1083#1 estimate of 6.8k/6.5k holds).

## JSON-level summary
| | before | after |
|---|---|---|
| nodes | 998 | 1030 |
| facts | 5283 | 5444 |
| key points | 11135 | 10876 |
| links with `via` | 2557 | 2601 |
| links with `chunk_of` | 0 | 154 |

Nodes: 48 added, 16 removed, 467 changed, 515 identical. Removed ids: acc-beliefs-120/121, acc-intentions-126/137, saf-beliefs-149/224/237/283, saf-desires-023/036, saf-intentions-137, sit-050, sit-296, skp-beliefs-185/245/287. Per top-level prefix (nodes/facts/key points) before -> after: acc 173/1062/2660 -> 175/1072/2576; saf 339/1848/4481 -> 340/1895/4395; sit 158/517/85 -> 184/609/89; skp 328/1856/3909 -> 331/1868/3816. New link keys on 178 entries: `chunk_generated_at`, `chunk_model` (with `chunk_of`).

## t/1050 effect
bc8dc947 (t/1050, 43 summary files changed) and 7532f9e1 (t/652 quote repairs) are the summary changes since the last regeneration (6e5a164e). Links to the 43 re-summarized documents: 1197 before, 1139 after. The old index therefore served the pre-t/1050 summaries for them.

## Loader contract
`lib/debate/evidenceIndexLoader.ts` only `JSON.parse`s the file and casts it to `SourceEvidenceIndex` (`{[nodeId]: {facts: SourceFact[], keyPoints: SourceKeyPoint[]}}`, `lib/debate/evidenceFromSummaries.ts`); there is no runtime validation. A script checked every node for exactly the keys `facts`/`keyPoints` as arrays, every fact for string claim/label/doc_id/specificity, temporal_bound string or null, optional doc_position string, every key point for string stance/pov/point/doc_id: 0 violations. One known deviation, present before as well: `verbatim` is an array of strings (1 to 5 items) on 379 key points after (319 before), where the TS type says `string?`. Same builder behavior as in the committed file, so not introduced here; `if (kp.verbatim)` in evidenceFromSummaries.ts treats an array as truthy, so look at that if the string form matters.

## Readers and derived files
Read the file from `taxonomy_dir`: lib/debate/evidenceIndexLoader.ts and evidenceFromSummaries.ts (debate grounding), lib/debate/assignWeights.ts, taxonomy-editor server routes/sources.ts and main/ipc/sourceHandlers.ts (a load failure degrades to null), Get-SourceEvidenceDocCounts (Invoke-BDIWeightAssignment evidence boost), InvokeEntityExtractionSteps/Invoke-EntityExtraction (the corpus), Update-EntityMentionIndex (reads it; `sei:<key>` buckets in lib/entities/mentionTypes.ts), Invoke-CcToSitMigration (rewrites it), Assert-TaxonomyCacheFresh (freshness list).
Derived outputs that depend on it: entity_mentions (the `sei:` buckets) and the entity-extraction proposals, and the BDI weights (evidence boost by unique doc_ids per node). They will be stale until rerun; not run here (entity_mentions takes about 74 minutes). Whether to rerun and in what order is a TL call after the merge.
