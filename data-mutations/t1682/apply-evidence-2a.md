# t/1682 part 2a: the PI's preserved POV edits with their completeness fields (one PR: the data repo's node-completeness -Strict check needs the fields in the same head as the nodes)

Anchor: t/1682 (TL p/37#937, #947; PI D-94 for the spend). Source: the PI's preserve commit fc51ed81 (3 POV files: 11 new POV nodes, 36 changed), then the generated fields. Everything was built in a scratch worktree from the sha256-verified backup of the PI's tree (C:/tmp/c/t1682/backup), never from the live tree.

## Spend (D-94: 245 calls, gemini-3.5-flash-lite, hard cap $0.40)
- H plain_description: Invoke-VernacularBatch -Id <36 ids>: 36 calls, generated 36, failed 0 (cost not metered by the cmdlet; estimated about $0.01).
- I phrases: New-SyntheticCorpus -PilotNodes <11 ids> -MaxCostUsd 0.30: 209 prompts/calls, 489 statements, input 196,703 tokens, output 42,817 tokens, measured $0.1661 (cmdlet's own usage x registry price), not halted.
- J index rows: Export-SyntheticEmbeddings (local model all-MiniLM-L6-v2), $0. Total about $0.18 against the $0.40 cap.

## Result
Test-TaxonomyNodeCompleteness -Strict on the head: PASS (36 plain_description, 11 phrases, 11 index_row gaps closed, none left).

## Landed files (sha256 of the committed blob)
- `taxonomy/Origin/accelerationist.json` sha256 `e16a1fe69ff035b2887c72ca694e8379f178a5ede7c51c1b5453f769c3677a3a`
- `taxonomy/Origin/safetyist.json` sha256 `2c6f5a556436a775b76ae12a3e96b6e0d426871808123c180e6f8df63b8edc6f`
- `taxonomy/Origin/skeptic.json` sha256 `e48df5db08438e7fff46273442ea4d23d5f64cf14825effb1964fa9febe9eb22`
- `taxonomy/Origin/synthetic/corpus_acc.json` sha256 `212b5c9bb0ee4da58951f595f3fc1541758d2e91775af97c1c648f9490e4fba2`
- `taxonomy/Origin/synthetic/corpus_saf.json` sha256 `06ecdf35c06efe4023eed98591dbc681e23415a4faca803b41aa4c381e81d1c1`
- `taxonomy/Origin/synthetic/corpus_skp.json` sha256 `5fd07853cfa424cdd199ef32dfdcb17cdce4d3ff986f85a3f7c8d222ca3a0e5c`
- `taxonomy/Origin/synthetic/embeddings_acc.npy` sha256 `9d8bdba5185803866166e581805001a3c1b1a80f58c406b8a401026320bb564b`
- `taxonomy/Origin/synthetic/embeddings_saf.npy` sha256 `b4c5c7a4a49ee981ee1e0188a8452f4bb02aea9f5a2ccf668f31e5bb6bb63ad8`
- `taxonomy/Origin/synthetic/embeddings_skp.npy` sha256 `0763ef148a723b4fb6ab4bc92d609cbecd3d2cf4cccb4170327b51bffb2a3f61`
- `taxonomy/Origin/synthetic/index_acc.json` sha256 `350b93d5457369a0290f0fc775f6a996b5f199eefc9a9a7867fca34a19cf83f1`
- `taxonomy/Origin/synthetic/index_saf.json` sha256 `a82b8dcc1042118f5a9cd0ee76873d35d3f94367dbbe918fe4338f5dbfbb06b5`
- `taxonomy/Origin/synthetic/index_skp.json` sha256 `025d1d9deae958dd5648b2f5c1d7298f6ca93d889d264f3db192a84597bd00a4`
- `taxonomy/Origin/synthetic/metadata.json` sha256 `6809afa31bfef10dc554ac2a50a8dd2dd276d2b49ebba1995bd3c1fe4be27d54`
