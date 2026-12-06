# t/1417 step 2: synthetic phrases and embeddings for 182 nodes (t/1415)

- Go: t/1417#1 and the TL's ruling (p/37#730). gemini-3.5-flash-lite only; cap $5 for both steps.
- Frozen list: 182 live POV nodes (acc 50, saf 75, skp 57) with no corpus entry; ids in the record (`node_ids`). The TL's 191 included 9 superseded nodes, which are excluded (they have no index row by design).
- Run: New-SyntheticCorpus -PilotNodes <182> per POV (skp, saf, acc), 3,458 API calls, 7,943 statements (estimate 7,950), 1 failed call (skp-desires-096, JSON parse; the node still has entries), 283 s + 364 s + 339 s. Cost: not measured (the call log recorded nothing); estimated ~$3.0 (+-30%) from 15.6M prompt characters and ~90 output tokens per statement. Step 1 was under $0.05.
- Export-SyntheticEmbeddings (local all-MiniLM-L6-v2): 1,013 nodes embedded (1,022 POV nodes minus 9 superseded).
- Verified on the files: every pre-existing corpus entry is byte-for-byte unchanged (old entries == the new file minus the 182 nodes, per POV); only entries for the 182 nodes were added; entry_count and node_count match; vector rows == index counts == non-pruned entries per POV (acc 10,429, saf 17,495, skp 17,533); all 182 are in index_<pov>.json; Test-TaxonomyNodeCompleteness (t/1418) on the result: 1,010 live nodes, 0 gaps for plain_description, phrases and index_row.
- Formatting: these files are written by generate_corpus.py, the same producer as the base; they are not in lib/data-formats/file-writers.json, so json-canonical.mjs cannot check them. Working copies are CRLF on this machine; the repo's eol=lf attribute normalises on commit. corpus_*.json now ends with a newline (the base had none).
- Not touched: 120 stale nodes (corpus description_hash != the node text: acc 32, saf 41, skp 47); the 5 situations nodes' plain text.
- metadata.json `models` now lists only the last run's model (the producer overwrites it); every entry carries its own model.
