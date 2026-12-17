# t/2394 D-196 / D-201 (a): fill the 21 node-completeness gaps of the PI's 7-file commit

Anchor: t/2394 (PI decision D-201 (a), TL p/37#1517). Commit 1 of this PR is the PI's 7 files, byte-for-byte (sha256 in the PR body and t/2394#39). This commit adds only the generated fields.

## Spend (D-201: about 0.05; gemini-3.5-flash-lite)
- plain_description: Invoke-VernacularBatch -Id <17 ids>: 17 generated, 0 failed. Not metered (the cmdlet runs parallel runspaces; the usage log hook does not reach them): estimated under 0.01 (17 short calls).
- phrases: New-SyntheticCorpus -PilotNodes acc-intentions-146, saf-intentions-270 -MaxCostUsd 0.10: 38 calls, 86 statements, 0 failed, input 38,454 and output 8,041 tokens, **metered 0.0316**.
- index rows: Export-SyntheticEmbeddings (local all-MiniLM-L6-v2), 0.
- Total about 0.04, under the 0.05 estimate and the 0.10 cap.

## Result
Test-TaxonomyNodeCompleteness -Strict on this head: Pass True (no baseline change). TAXONOMY_VERSION is not bumped (the enrichment cmdlets do not bump it; the PI did not ask for it).

## Files changed by this commit (sha256 of the committed blob, read with git cat-file blob HEAD:path)
- `taxonomy/Origin/accelerationist.json` (5567585 bytes) sha256 `33b03b87b7b4c59a11ad1d2676b5bc0350815bbdd8527e6e3a7d2b17e78c8603`
- `taxonomy/Origin/safetyist.json` (7530996 bytes) sha256 `2b1cf81af53518af832ac9ae19ddc8fc5b553c8cfd8630fecc9f4c489204a8a5`
- `taxonomy/Origin/skeptic.json` (7158033 bytes) sha256 `38b68ccaa937ba9df134eef00e8423792e4065c6ee88ae4d06de72a455c418d0`
- `taxonomy/Origin/synthetic/corpus_acc.json` (7744242 bytes) sha256 `d5ecfd24c27dda4d5b5e39ccd065a540d960b6cd4f7cba133a371fa7ce0b1536`
- `taxonomy/Origin/synthetic/corpus_saf.json` (13975024 bytes) sha256 `6c4ae02c826a455935c54efc8d02e42f30bef7f195d08b005951585f2523690c`
- `taxonomy/Origin/synthetic/embeddings_acc.npy` (15699584 bytes) sha256 `47583577b74f545754a7c8ab00ac9901eefd78b3e52f7d9eba03f5d98758a0c3`
- `taxonomy/Origin/synthetic/embeddings_saf.npy` (27787904 bytes) sha256 `f7c8cfb1edca148b00a30af535b469d612e1c38ab1ee98cc56325f5d736cced2`
- `taxonomy/Origin/synthetic/index_acc.json` (15088 bytes) sha256 `466970efbd51bdf0cce41d1f1bec90e7ba51ec654524edce54a0cf291c2d0f94`
- `taxonomy/Origin/synthetic/index_saf.json` (26764 bytes) sha256 `7eea8385569f7c7c7887a4f493bc30c78814432cc703008862b5b14fc498beeb`
- `taxonomy/Origin/synthetic/metadata.json` (401 bytes) sha256 `0e3eaa3f492552c21f7b9348978f210fcef49c7728b9e360ce54512189e7359d`

Note: safetyist.json and skeptic.json above are the hashes after commit 00a8fcdb, which fixed three plain_descriptions (skp-intentions-164, skp-intentions-007, saf-beliefs-220) after Quality's read (t/2394#47). The five synthetic statements Quality flagged are left unpruned: they are retrieval examples, not reader text.

