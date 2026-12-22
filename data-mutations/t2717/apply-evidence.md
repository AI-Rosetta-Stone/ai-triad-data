# t/2717 apply evidence (counts only)

- Decision: D-228 (b), PI-accepted (t/2686#12). Cap 0.50 inclusive, per source document, 40-char verbatim windows at stride 1, whole claims dropped (ai-triad-research #8185, 2c68fb2f2).
- Scope (frozen list, t/2717#2): 13 of 27 claims.jsonl files exceed the cap; 490 of 3,289 claims dropped (138 judge-rejected).
- Change: 13 files, 490 deletions, 0 additions, no other file touched (`git diff --numstat`).
- Result on the working tree: every trimmed file at or under 0.50 (max 0.500); claims kept per file equal before minus dropped.
- Not changed: the derived files under `enrich/` still hold claim_ids of dropped claims (ids and numbers only, no source text). Left for a separate decision.
- Hashes: `sha256` is the gate record_hash; `plan_sha256` is over the pre-image file hashes; `file_sha256` pins the trimmed bytes.
- `go`: filled with the TL's hash-bound go comment before merge.
