# t/1797: doc_analysis repair of 2 documents

Frozen record: `frozen_t1797_doc_analysis_repair.json`, go `t/1797#4` (TL, hash-free per its text: CL recount before merge), sha256 `1aec90ad5f8ca68653b59e53d85ffaea1c7b0604bbf82cfe4dff6609eb6bcde0` (equals `freeze_record_check.py hash`). Targets 6 (the new doc_analysis result and call log and the manifest of each document), removals 2 (the old, empty doc_analysis result of each document).

## What was run

- `Invoke-ClaimDocAnalysisPass` on the merged #6592 code (ai-triad-research origin/main), model gemini-3.5-flash-lite (the r5 enrich model), prompt claim-doc-analysis-v2a (unchanged since 2026-12-06), one call per document, no retry, on a scratch store built from the published files of the two documents (not a data copy). The ledger line was t/1050#221 (estimate 0.02 to 0.03 USD, cap 0.10); measured below.
- ai-risk-skepticism-comprehensive-survey-2026: 777 claims, 663 usable (accepted or unjudged); one call, 27,378 input tokens, 529 visible output tokens, 0 thoughts: the reply is complete (the r5 call had stopped at its 4,096-token output cap); 1 row, 0 unparsed, 0 dropped values; 0.0095359 USD.
- decodingtrust-comprehensive-assessment-trustworthiness-gpt-2026: 8 claims, all accepted (the r5 pass skipped it as no_claims when its claims were not yet usable); one call; 1 row, 0 unparsed, 0 dropped values; 0.000858 USD.
- Total measured 0.0103939 USD against the cap 0.10 and the estimate.

## What changes in the data repo (and what does not)

- Per document: `enrich/doc_analysis.<new>.jsonl` (the row, 3,048 and 1,554 bytes) and `enrich/doc_analysis.calls.<new>.jsonl` (the call record, 2,138 and 1,366 bytes) are added; the old `enrich/doc_analysis.<old>.jsonl` (2 bytes, an empty line) is removed; `manifest.json` changes in exactly two lines, `enrich_current.doc_analysis` and `doc_analysis_calls` (diff checked line by line against the published manifest: nothing else differs).
- The new call logs are IN GIT, not archived: they are 1 to 2 KB (the r5 ones are archival kinds because of their size), and an archive cannot take a late file without rewriting its sha256. The old call logs stay in the r5 archive (`claims-v2-r5/claims-v2-r5-batch1-archival.tar.gz` for the first document, listed in its archived.json, which is unchanged); the manifests no longer name them.
- Config hash: the new file names carry the config hash of the current code (ade2cc5af112, 72801027bdc8); the published ones carry the r5-time hash (8b125df75715, 6163755b5f37). A check of the same formula on two unaffected documents also gives different hashes than their stored ones, so the difference is not specific to these two (cause not traced: the formula hashes the evidence-profile file bytes, the prompt hash, the model and the schema text; the prompt file is unchanged since 2026-12-06).
- Nothing else is touched: claims.jsonl, canonical.txt, archived.json and every other enrich file of both runs are byte-identical to main (checked on the files that matter: claims, canonical, archived.json, evidence_profile).
