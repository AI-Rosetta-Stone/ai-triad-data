# t/3891: publish the PI's unpublished idea edits

Authorization: the PI (p/6#1107, 2026-12-31) and the Tech Lead's scope in t/3891#1. The merge waits for Quality's recount, Second Opinion and the Tech Lead's approval at the exact commit.

## What was written
- From a hashed copy of the PI's folder taken 2026-12-31 06:38 EST, built on data main a7d90c7a (the folder's own commit): 23 new ideas, 92 changed ideas, sit-154, 5 entities, 2 organizations, 48 links.
- Phrases for the 23 new ideas (New-SyntheticCorpus, gemini-3.5-flash-lite, 437 calls, 985 statements, $0.373) and their index rows (Export-SyntheticEmbeddings, local model).
- Plain descriptions for saf-beliefs-264, saf-intentions-272 and skp-beliefs-346 (Invoke-VernacularBatch): the PI's copy had none, and the completeness check refuses that. These fields are the only ones that differ from the PI's records.

## Held, unchanged on main and in the PI's folder (D-347)
The 19 ideas of D-299, and the debate index.
Also held: the 9 new links with a held idea at either end (`links_left_out`).

## Left out always
embeddings.json (the workflow re-encodes after the merge), the reflection-review file and __pycache__.

## Checks
- Each written record equals the PI's copy (but for the three plain descriptions); the 19 held ideas equal main; record order kept, nothing removed.
- Existing links unchanged; Write-EdgesFile round-trips main's edges.json byte for byte.
- Existing corpus entries unchanged. Existing embedding rows match within 1.3e-7 (Quality's recount), not all byte for byte.
- Test-TaxonomyNodeCompleteness -Strict passes; Write-PovTaxonomyFile tests 25 passed.

## Note
Changed ideas keep the phrases made from their old wording, as in t/3583.
