# t/2717 apply evidence (counts only)

- Decision: D-228 (b), PI-accepted (t/2686#12). Cap 0.50 inclusive, per source document, 40-char verbatim windows at stride 1, whole claims dropped (ai-triad-research #8185, 2c68fb2f2).
- Scope (frozen list, t/2717#2): 13 of 27 claims.jsonl files exceed the cap; 490 of 3,289 claims dropped (138 judge-rejected).
- Change: 13 files, 490 deletions, 0 additions, no other file touched (`git diff --numstat`).
- Result on the working tree: every trimmed file at or under 0.50 (max 0.500); claims kept per file equal before minus dropped.
- Derived `enrich/` pruned of the dropped claim_ids (TL ruling, p/140#933): 50 files; rows removed: evidence_profile 490, relations 1,478 (either end dropped), entities 62, vocabulary 157. doc_analysis: 3 rows rewritten (8 premise refs removed, 4 arguments dropped whose conclusion or premises became empty). Total 63 files, 2,677 deletions plus 3 rewritten rows.
- Not editable, named: `enrich/embeddings.index.*.json` (claim_ids, row-aligned with the matrix) and the `.npy` matrix. The `.npy` and `*.calls.*` files are not in the repo (archived in claims-v2-r5-batch1-archival.tar.gz, per `archived.json`), so the index would misalign with the archived matrix if pruned. `manifest.json` (`claims`, `embedding_matrix_sha256`) is a run-time record and is left as it was.
- Hashes: `sha256` is the gate record_hash; `plan_sha256` is over the pre-image file hashes; `file_sha256` pins the trimmed bytes.
- `go`: filled with the TL's hash-bound go comment before merge.
