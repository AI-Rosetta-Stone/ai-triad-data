# t/2696 apply evidence (data side, step 2)

- Go: t/2696#4; plan sha256 `90f0d742d23e705437f4439c06479d902d3e4c4ab2d04d0ba4daef3632685f21`; data base `3bebf9be071b0ce2c8c5f202807451eab066187d`.
- Precondition met (t/2696#8): ai-triad-sources main `ff109619f` holds both files with git blob ids equal to the data blobs.
  - `training_corpus.json` `6dbe1d8fd2093a1e4b42a85746bb5118840a3272` (48,710,635 B)
  - `training_corpus_passages.json` `c357c3844797cd6b6504b006bddab196eef9f762` (8,708,588 B)
- Diff: 2 deletions, the `NOTICE.md` edit, this record. `training_corpus_direct.json` stays public (t/2686#8, p/140#904).
- History is untouched: the files stay readable in earlier commits, existing clones and forks. This is not a retraction.
- Revert: `git revert` of the squash commit restores both files byte for byte.
