# t/1083 repeat (t/1083b) apply evidence: evidence-index regeneration after the t/1076 window (T2)

**Authorization:** TL p/37#464 and #504 via t/1093#9 (one regeneration after sources#12 and data#105 merge, evidence index first, then entity_mentions, each with its own frozen record and hash-bound go). No ticket comment authorizes this repeat more specifically, so the record cites t/1093#9. The TL's hash-bound go on this record is still to come; nothing is pushed.

**Change:** `taxonomy/Origin/source_evidence_index.json` replaced whole with the builder output. Rollback: `git revert` the write commit.

## Builder and inputs
- Builder `scripts/build-evidence-index.py`, git blob `c00df99f67b1e9a6586278bcaf0c8e20ee2eb7a8` (the same blob as t/1083; the #5858 header change is not on research main), ai-triad-research `0ac59574d0fab0a1c2a4718822969d8e21c6d03f` (clean detached worktree of origin/main, C:/tmp/t1083b/wt-res).
- Data base: ai-triad-data `75e181fcb91c15211de76f3000a3522c239f96ec` (after #105; commits since the t/1083 base 791f8b27 are #102, #103 orphan delete, #104 sources-index, #105 the 11 summaries; none later). Sources: ai-triad-sources `c3b0684d60fe40fd1ecb42de5c14e71d6fe4b86c` (clean detached, C:/tmp/t1083b/wt-src).
- Command: `python -I scripts/build-evidence-index.py --out C:/tmp/t1083b/sei{1,2}.json --data-root C:/tmp/t1083b/wt-sei --sources-root C:/tmp/t1083b/wt-src` (outputs outside both roots). Builder log: 1036 nodes from 888 summaries; 182 marked copies folded, 2601 via-tagged entries, 16 listed chunks folded, 154 chunk_of-tagged entries, 0 invalid marks. Warnings as in t/1083: spec 6.1 check 4 not evaluated; the same 3 summaries without a source dir.

## Determinism
Two runs byte-identical (`cmp`), sha256 `5429cf460a14a0630795d2b4a927cd9cfa5527ec37dd3c46c9274b1bec4307b3`, 9,345,848 bytes, 0 CR (LF; the file on main also has 0 CR). The committed blob hashes the same. The orphan `taxonomy/source_evidence_index.json` is absent (deleted in #103).

**Record hash note:** the repo's record_hash covers only the target paths, so it equals the t/1083 record's hash (f07d0ee3...). The go must therefore name the output sha256 above as well, plus the input commits.

## Diff vs main (index file)
`git diff --shortstat`: 1,439 insertions, 1,309 deletions (2,748 changed lines; the t/1083 diff was 6.8k/6.5k). Previous output on main: sha256 b96802972d54508d0dcbcfec3e59fd852eb0035aa0729129547259c884c16ddc, 9,340,148 bytes.

## JSON-level summary
| | main (t/1083) | new |
|---|---|---|
| nodes | 1030 | 1036 |
| facts | 5444 | 5507 |
| key points | 10876 | 10820 |
| links with `via` | 2601 | 2601 |
| links with `chunk_of` | 154 | 154 |

Nodes: 10 added, 4 removed, 164 changed, 862 identical. Added: acc-beliefs-097, saf-intentions-137, sit-042, sit-171, sit-253, sit-258, sit-279, sit-350, sit-361, sit-394. Removed: acc-intentions-089, sit-118, skp-intentions-111, skp-intentions-159. Per camp prefix (nodes/facts/key points) old -> new: acc 175/1072/2576 -> 175/1081/2564; saf 340/1895/4395 -> 341/1897/4373; sit 184/609/89 -> 191/648/90; skp 331/1868/3816 -> 329/1881/3793. via and chunk_of totals are unchanged (2601 and 154), and no via or chunk_of link points at any of the 11 documents.

## The 11 re-summarized documents (facts / key points linked, old -> new index)
| doc | main | new |
|---|---|---|
| 250610408v1-2026 | 10 / 19 | 8 / 6 |
| climbing-towards-nlu-meaning-form-understanding-age-data-2026 | 7 / 3 | 9 / 4 |
| dark-side-autonomous-intelligence-survey-data-leakage-2026 | 8 / 14 | 10 / 13 |
| debt-behind-ai-boom-large-scale-empirical-study-ai-2026 | 3 / 8 | 15 / 3 |
| effects-facebook-instagram-2020-election-deactivation-2026 | 10 / 7 | 9 / 5 |
| gender-shades-intersectional-accuracy-disparities-2026 | 3 / 17 | 16 / 9 |
| generative-ai-needs-adaptive-governance-2026 | 6 / 18 | 15 / 3 |
| limits-self-correction-llms-information-theoretic-analysis-2026 | 5 / 15 | 9 / 13 |
| stories-we-govern-by-ai-risk-power-imaginaries-2026 | 8 / 22 | 24 / 23 |
| training-language-models-self-correct-via-reinforcement-2026 | 3 / 14 | 7 / 6 |
| when-is-it-safe-introduce-ai-system-into-healthcare-2026 | 4 / 10 | 8 / 6 |
| **total** | 67 / 147 | 130 / 91 |

Links to these 11 documents: 214 -> 221 in total; facts 67 -> 130, key points 147 -> 91. The t/1076 chunked pipeline writes more factual claims and fewer key points per document.

## Held-out and copy documents
Checked that nothing outside the 11 changed: for every other doc_id the fact and key-point counts are identical old vs new (0 documents differ), and, node by node, the entries not belonging to the 11 documents (by doc_id, via or chunk_of) are identical and in the same order in all nodes (0 nodes differ). So the 182 folded copies, the 16 folded chunks and the 154 chunk_of links are unchanged, and the change set is exactly the 11 documents' contribution.

## Readers affected
Same as t/1083: lib/debate/evidenceIndexLoader.ts and evidenceFromSummaries.ts (debate grounding), assignWeights.ts, taxonomy-editor sources routes and sourceHandlers, Get-SourceEvidenceDocCounts (BDI evidence boost), Invoke-EntityExtraction and its steps, Update-EntityMentionIndex (`sei:` buckets), Invoke-CcToSitMigration, Assert-TaxonomyCacheFresh. Derived outputs (entity_mentions, BDI weights) are not regenerated here; entity_mentions is the next step (held build fa20fd9e is superseded).
