# t/1076 step 2: summary run evidence

## Step 2 (summaries): run evidence
- Go: TL p/37#494 and p/37#499 (run the summaries with the $0.80 stop and post the spend; ruling (a): the User-scope GEMINI_API_KEY is accepted). Record sha256 `43960f37f2e269e8acb312ced9e26b898da34b67ea8ccce9452ac986e9fbbc3a`; sources #11 merge `c4afed71`.
- Key source: User-scope `GEMINI_API_KEY` (SHA-256 prefix `e0b58f58824b`, last 4 `k__g`), verified before any call; the call log records KeySource `env:GEMINI_API_KEY` for all 45 calls. The key itself is not in any file or log of this change.
- Research commit: `5d073e768` (pinned, with #5848 and #5853). Model `gemini-3.5-flash-lite`, all 45 calls HTTP 200.
- Run time: main run 22:30:53 to 22:58:05 on 2026-12-03 (27 min 12 s, 11 documents, 41 calls, $0.425). One re-run of one document: `limits-self-correction-llms-information-theoretic-analysis-2026` (first pass lost chunk 1 of 4 to a JSON parse failure, "1/4 chunks failed"), 1 min 48 s, 4 calls, $0.044; the re-run had 4/4 chunks and replaced the first result.
- Spend (call log, 0.30 / 2.50 per 1M): 45 calls, 614,770 input tokens, 114,078 output tokens, **$0.470** (estimate $0.45 likely / $0.58 high; hard stop $0.80 honored, never reached; script-printed costs $0.425 and $0.044).
- Per-document result (key_points per camp as accelerationist/safetyist/skeptic, new vs old at data main; claims new / old; guard counters from model_info; verbatim = dropped/snapped/interleaved):

| document | pov_tags | key_points new | key_points old | claims | mode, chunks | camp_bridge_dropped | verbatim | empty cells |
|---|---|---|---|---|---|---|---|---|
| 250610408v1-2026 | (none) | 7/2/2 | 9/8/6 | 10 / 8 | single_shot/rag_per_chunk, 3 chunks | 0 | 2/0/2 | 4 |
| climbing-towards-nlu-meaning-form-understanding-age-data-2026 | skeptic | 0/0/13 | 2/2/9 | 11 / 8 | single_shot/rag_per_chunk, 4 chunks | 0 | 2/1/0 | 7 |
| dark-side-autonomous-intelligence-survey-data-leakage-2026 | safetyist, skeptic, situations | 0/12/6 | 4/11/7 | 7 / 8 | single_shot/rag_per_chunk, 3 chunks | 0 | 2/0/0 | 3 |
| debt-behind-ai-boom-large-scale-empirical-study-ai-2026 | skeptic, situations | 1/0/5 | 2/6/6 | 12 / 5 | single_shot/rag_per_chunk, 4 chunks | 4 | 0/0/0 | 5 |
| effects-facebook-instagram-2020-election-deactivation-2026 | skeptic | 0/0/8 | 0/0/10 | 12 / 16 | single_shot/rag_per_chunk, 4 chunks | 0 | 1/0/0 | 8 |
| gender-shades-intersectional-accuracy-disparities-2026 | skeptic, situations | 0/0/9 | 4/4/13 | 9 / 3 | single_shot/rag_per_chunk, 3 chunks | 1 | 1/0/1 | 5 |
| generative-ai-needs-adaptive-governance-2026 | safetyist, situations | 0/7/0 | 5/8/5 | 8 / 6 | single_shot/rag_per_chunk, 4 chunks | 1 | 0/0/0 | 6 |
| limits-self-correction-llms-information-theoretic-analysis-2026 | safetyist, situations | 2/11/4 | 3/8/4 | 7 / 5 | single_shot/rag_per_chunk, 4 chunks | 8 | 1/0/0 | 2 |
| stories-we-govern-by-ai-risk-power-imaginaries-2026 | accelerationist, safetyist, skeptic, situations | 9/9/10 | 8/8/9 | 14 / 7 | single_shot/rag_per_chunk, 4 chunks | 0 | 1/3/2 | 0 |
| training-language-models-self-correct-via-reinforcement-2026 | accelerationist, situations | 6/1/1 | 6/6/3 | 7 / 3 | single_shot/rag_per_chunk, 4 chunks | 4 | 1/0/0 | 4 |
| when-is-it-safe-introduce-ai-system-into-healthcare-2026 | safetyist, situations | 0/10/0 | 4/9/9 | 8 / 5 | single_shot/rag_per_chunk, 4 chunks | 0 | 0/1/1 | 6 |

- No document has 0 key_points overall. All 11 are `chunked` true with `taxonomy_filter` rag_per_chunk.
- Tagged-camp key_points below the old count, with camp_bridge_dropped in the same document: debt (skeptic 5 vs 6, bridge 4), gender-shades (skeptic 9 vs 13, bridge 1), generative-ai (safetyist 7 vs 8, bridge 1). Below the old count with camp_bridge_dropped 0 (not explained by the camp-bridge rule): dark-side (skeptic 6 vs 7) and effects-facebook (skeptic 8 vs 10).
- Untagged camps lose key_points by design (empty_cells). `250610408v1-2026` has no pov_tags, so its total falls from 23 to 11.
- Not checked: hand-read quality of the summaries; the guard counts are only those in model_info; policy-registry warning from Invoke-BatchSummary (11 nodes without policy_id, t/3943) is not part of this change.
- Hold-out list unchanged: of the 12 held out, these 11 are done; `effective-accelerationism-2026` (t/1077) stays held out.
- Rollback: `git revert` of the PR commit. Merge order: sources, then data, back to back pinned (as in t/1050).
