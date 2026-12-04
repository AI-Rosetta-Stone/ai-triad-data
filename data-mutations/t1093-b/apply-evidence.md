# t/1093 (b) apply evidence: entity_mentions regeneration after the t/1076 window (T2)

**Authorization:** TL decisions on t/1093#9: (1) hold the first build, do ONE regeneration after sources#12 and data#105 merge, from the merged evidence index; (2) the entity status filter matches the committed file (approved + proposed). `go` = t/1093#9, `go_filter` = t/1093#9 item 2. The hash-bound go is still to come; nothing is pushed.

**Read this before the go.** The record's `sha256` is `record_hash(targets)`, which covers only the target path list, so it is identical to the held first build's (`fa20fd9e...`) and does NOT bind the content. The go must therefore name the **output sha256 (LF basis): `efab9243d643f61fbc8577d3e8e753486a08b65fe3d55125cf5bbfefdecfe431`** (1,616,712 bytes).

**Change:** `taxonomy/Origin/entity_mentions.json` is replaced whole with the `Update-EntityMentionIndex -Force -Status approved,proposed` output. Rollback: `git revert` the write commit.

## Builder and inputs
- Cmdlet: `Update-EntityMentionIndex` (deterministic regex, no AI, no network). ai-triad-research `fa654144de02e150bea1ade2994b0fb659791f47` (origin/main, clean detached worktree): `scripts/AITriad/Public/Update-EntityMentionIndex.ps1` blob `b6f7f6a504218cc21684492ff8ec30c9ada4d2ac`; `scripts/AITriad/Private/EntityMentionIndexSteps.ps1` blob `e6ff29d8cd8325c335c4a0b3d8648962115b5880` (unchanged from the held build).
- Data base: ai-triad-data `b41e574987ede289f00467ef325425bcdccfc5ea` (after #105, #106, #107). Evidence index `taxonomy/Origin/source_evidence_index.json` sha256 `5429cf460a14a0630795d2b4a927cd9cfa5527ec37dd3c46c9274b1bec4307b3` (the post-window one, confirmed). Sources: ai-triad-sources `c3b0684d60fe40fd1ecb42de5c14e71d6fe4b86c` (origin/main, clean detached worktree). Inputs read: entities.json, source_evidence_index.json, summaries/*.json, the existing entity_mentions.json (node:* preserved).
- Run: `AI_TRIAD_DATA_ROOT` = a scratch copy of the data worktree (run1, run2; each 7,323 files, no .git), `AI_TRIAD_SOURCES_ROOT` = the sources worktree, `Update-EntityMentionIndex -Force -Status approved,proposed`, both runs in parallel from 23:23:50 EST; elapsed 1:18:00.99 and 1:18:01.02. 198 summary files of duplicate_of or legacy-chunk documents skipped (same as the held build). The cmdlet's clean-tree check was skipped (scratch copies are not git trees).
- Cmdlet result: 3,355 own containers + 43 preserved, 5,192 mentions, 785 aliases, IndexedStatus approved, proposed (equals the committed file's).

## Determinism
Not byte-identical: the raw files differ in 31 lines, all `last_modified` (1) or `extracted_at` (30 containers whose text changed and so were re-stamped; unchanged containers keep their existing `extracted_at`). Normalization: parse JSON, drop top-level `last_modified` and every `containers[*].extracted_at`, re-serialize compactly (`separators=(',',':')`, `ensure_ascii=False`, key order kept), SHA-256. Both runs give `887a83df32ab9eedba63c4756b6dc1a37e2a035775f2ffb63a8fd1af1c580269` and compare equal as parsed objects. The committed file is run1, so its timestamps are run1's.

Hashes (LF basis; the cmdlet writes CRLF on Windows, converted to LF to match main and `.gitattributes` `*.json eol=lf`): run1 `efab9243d643f61fbc8577d3e8e753486a08b65fe3d55125cf5bbfefdecfe431` (committed), run2 `6f39665254bb79219494bbb03516600c12514c5ad6ee52c8a6f847b4743525dd`; 1,616,712 bytes each. Raw CRLF sha256: run1 `90d6ff4b...c2bc`, run2 `3a5db111...b3c2`. Line endings: main 0 CR (69,072 bytes); committed output 0 CR.

## Diff vs main
`git diff --shortstat`: 50,781 insertions, 1,455 deletions (69,072 -> 1,616,712 bytes). The envelope `_doc` text also changes (the cmdlet now states it owns sei:* and summary:* and that node:* is preserved), and `indexed_status` stays approved + proposed.

## JSON-level summary
| | before (main) | after |
|---|---|---|
| containers | 130 | 3,398 |
| own (sei:, summary:) | 87 (all sei:) | 3,355 (407 sei:, 2,948 summary:) |
| node:* | 43 | 43 |
| mentions (all) | 290 | 5,243 |
| own mentions | 239 | 5,192 |
| node mentions | 51 | 51 |
| entities covered | 82 | 368 |
| aliases (cmdlet) | n/a | 785 |
| human mentions | 0 | 0 |
| indexed_status | approved, proposed | approved, proposed |

The 43 node:* containers are identical to main as parsed JSON. Of the 87 old own containers, 64 remain and 23 are gone; 63 of the 64 have a changed `text_sha256`.

## Filter finding
entities.json at this base has 458 approved, 7 deprecated and **0 proposed** entities. The approved + proposed filter therefore selects the same entity set as approved-only: the output has 0 mentions of proposed entities, and the only effect of the filter is that `indexed_status` equals the committed file's.

## Comparison with the held first build (fa20fd9e record, output sha256 28db72a4..., approved-only, pre-window, data 8408d91f)
Own containers 3,359 -> 3,355 (36 new, 40 gone; the held build had 5,198 own mentions, this one 5,192). Because there are no proposed entities, the difference is entirely the t/1076 window (11 re-summarized documents and the evidence index regenerated after it), not the filter. 74 of the 3,319 common containers have a different `text_sha256` (63 sei:, 11 summary:); 61 have a different mention set. Per-document changes in summary: containers (gone / new / sha-changed):
- 250610408v1-2026: 7 / 5 / 0
- climbing-towards-nlu-meaning-form-understanding-age-data-2026: 6 / 5 / 3
- dark-side-autonomous-intelligence-survey-data-leakage-2026: 1 / 0 / 1
- debt-behind-ai-boom-large-scale-empirical-study-ai-2026: 4 / 2 / 0
- effects-facebook-instagram-2020-election-deactivation-2026: 2 / 2 / 2
- gender-shades-intersectional-accuracy-disparities-2026: 1 / 0 / 0
- generative-ai-needs-adaptive-governance-2026: 3 / 2 / 0
- limits-self-correction-llms-information-theoretic-analysis-2026: 4 / 5 / 0
- stories-we-govern-by-ai-risk-power-imaginaries-2026: 4 / 4 / 3
- training-language-models-self-correct-via-reinforcement-2026: 1 / 3 / 1
- when-is-it-safe-introduce-ai-system-into-healthcare-2026: 4 / 3 / 1

These are exactly the 11 re-summarized documents. sei: containers: 3 gone (acc-beliefs-005, sit-118, skp-beliefs-254), 5 new (saf-beliefs-143, sit-102, sit-152, sit-352, skp-beliefs-193), 63 text changes, 50 with a different mention set.
