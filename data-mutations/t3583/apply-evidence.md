# t/3583: publish 13 of the PI's 12-26 idea edits (D-299 a)

Authorization: PI D-299 (t/3583#5); TL ruling t/3583#6 (ids, links, exclusions, $0.40 cap). Merge waits for t/3377 Done and the TL's approval at the exact commit.

## What was written
- Whole records copied from a hash-checked copy of the PI's folder (taken 2026-12-27 16:31 EST) onto data main: 7 new ideas, 6 rewritten. `main` had changed none of them since the PI's copy was made.
- 14 of the 18 new links. Left out, each touching a held idea: acc-intentions-148 SUPPORTS acc-beliefs-095; acc-beliefs-143 TENSION_WITH acc-beliefs-066; skp-intentions-183 TENSION_WITH skp-beliefs-246; saf-beliefs-313 RESPONDS_TO saf-beliefs-043.
- org-026 (FEC): saf-beliefs-312 and skp-intentions-183 name FEC in their text (not by id). Entities ent-1310 and ent-1311 are not named by any of the 13, so left out.
- Phrases for the 7 new ideas (New-SyntheticCorpus, gemini-3.5-flash-lite, 133 calls, 299 statements, $0.1122 measured) and their index rows (Export-SyntheticEmbeddings, local model).

## Left out, unchanged in the PI's folder
The 19 held ideas, sit-154, .debate-index.json, embeddings.json (CI rebuilds it).

## Checks
- Exactly 13 ideas differ from main, each deep-equal to the PI's record; node order and every other node unchanged.
- The existing links are unchanged and Write-EdgesFile round-trips main's edges.json byte for byte.
- Corpus and embedding rows of existing nodes unchanged; only the 7 new ids added.
- Test-TaxonomyNodeCompleteness -Strict passes; Write-PovTaxonomyFile tests 21 passed.

## Note
The 6 rewritten ideas keep the phrases made from their old wording (not asked for here).
