# Licence and attribution

Except as noted below, the contents of this repository are (c) 2026 Jeffrey Snover and are
licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). The full
text is in the file `LICENSE`.

This covers what the project made: the taxonomy, the edges, the summaries, the debates, the
dictionary and the analyses.

## Third-party material

The summaries, claims and debates quote and paraphrase documents written by other people. Those
quotations remain the property of their owners. They are not covered by the licence above, and
this repository grants no rights in them.

## Not covered by this licence

Copies of third-party documents, or long passages from them, kept so that claims and experiments
can be checked against their source. They remain their owners' property; this repository grants
no rights in them. This list is the inventory as of 2026-12-11, in this repository's `main`
branch:

- `claims/v2/*/runs/*/canonical.txt`: the full text of each source document.
- `research-artifacts/comp-linguist/results/claimify-paper/` and
  `research-artifacts/comp-linguist/results/wang-2026-thesis/`: text of two published papers.
- `research-artifacts/comp-linguist/training_corpus_direct.json`: short quotations from source
  documents (the `pairs[].text` field; about 16% of characters in two pair types, near 0 in the
  others, t/2686). It stays public for that reason.
- `training_corpus.json` and `training_corpus_passages.json` (passages taken from source
  documents) moved to the private `ai-triad-sources` repository on 2026-12-21 (D-224, t/2696).
  They remain readable in earlier commits of this repository, in existing clones and in forks.
- `research-artifacts/comp-linguist/affect-validation/`: the `items[].text` passages in
  `_affect_rating_manifest.json`.
- `research-artifacts/comp-linguist/results/tmp-L*/` and `debates/**` diagnostics files: the
  prompts stored in them can contain document excerpts.
- The `sources/` folder of the `staging` branch of `ai-triad-data-staging`, if you use that
  branch.

Quotations inside summaries, claims and debate transcripts are covered by the "Third-party
material" paragraph above.

## How to give credit

"AI Triad Research, ai-triad-data, https://github.com/AI-Rosetta-Stone/ai-triad-data, licensed
under CC BY 4.0", with a note of any changes you made.
