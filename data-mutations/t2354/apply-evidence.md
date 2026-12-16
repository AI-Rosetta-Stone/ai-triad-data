# t/2354: regenerate taxonomy/Origin/source_evidence_index.json so facts carry `doc_position` (element 8a, T2 data-mutation)

Anchor: t/2354 (from t/2330, Debate Engine). Second Opinion: t/2354#5 (proceed with conditions, bound to the sha256 below). Hash-bound go: **t/2354#6** (Tech Lead). Quality recounts the committed tree before merge (condition 3).

## Inputs (all read-only)
- data: ai-triad-data origin/main `f1a078eb0` (this branch's base).
- sources: ai-triad-sources `76531fc` (HEAD, origin/main); a metadata-only tree built from `git show HEAD:<dir>/metadata.json` for all 955 source directories, so the shared checkout's 291 uncommitted metadata edits (other actors' WIP) were never read. The builder reads only the directory names and `duplicate_of`.
- research: builder `scripts/build-evidence-index.py` at main `8e496ae8d` (includes #7656, which copies the claim's `doc_position` onto each fact), git blob sha `bd3f6f933405adf4996d922d728baacd4c0b9a49`.

## Command and reproduction
`python -I scripts/build-evidence-index.py --out <outside both roots> --data-root <data> --sources-root <sources>`; run twice: byte-identical. Second Opinion reproduced the same hash independently (t/2354#5).
- output sha256 `606d3ac1c1be7269069f37a88c52443f0ce0e2c07489796148fe56f73d51fa00`.
- builder summary: 1,091 nodes from 955 summaries; 183 marked copies folded; 2,594 via-tagged entries; 16 listed chunks folded; 154 chunk_of-tagged entries; 0 invalid marks.
- writer: the builder's own serializer (`json.dumps(indent=2, sort_keys=True, ensure_ascii=False)` + newline); the committed index before this write round-trips byte-for-byte through it (checked), so the output is canonical. No LLM or embedding calls; cost 0.

## Diff against the committed index (`fefe9e25775d23cf041df501d9c22ede1db096aef52ba950ae54bfba68b33b4f`, the rollback blob)
- 1,091 nodes in both; none added or removed.
- facts 6,065 to 6,081 (+16), keyPoints 11,325 to 11,337 (+12): the five 2026-12-15 empathy summaries now contribute (28 entries).
- 8 entries re-attributed from `proportional-evaluation-approaches-open-weight-models-2026` to its canonical `open-weight-ai-models-require-proportional-evaluation-2026` with `via` set (spec 6.3, a `duplicate_of` mark): not a loss (Second Opinion's finding).
- every fact carries `doc_position` where its summary has one: supports 6,050, neutral 19, historical 6, **disputes 3**, predictive 2, qualifies 1 (6,081 of 6,081).

## Frozen record and rollback
`data-mutations/t2354/frozen_source_evidence_index.json`: one whole-file target, record hash `f07d0ee3e4612509a28c31f828dda204a1bf5516c94dde9586f1018d12f0e569`, `file_sha256` of the committed blob. Rollback: restore blob `fefe9e25...` of this file; a rollback is its own T2 round (go condition 2).

## Not regenerated here
entity_mentions, the entity-extraction proposals, the BDI evidence-boost weights (a separate ticket if needed).
