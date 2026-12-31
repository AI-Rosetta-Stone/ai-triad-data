# t/3925: bring back ten rewritten ideas, add their new wording as separate ideas

Authorization: the PI (D-362, wording sheet sha256 51189546995f...) and the Tech Lead's go in t/3925#8, with the ruling on parents after it. The merge waits for Quality's recount, Comp-Linguist's check of the saved text, Second Opinion and the Tech Lead's go.

## What was written
- 10 ideas have their wording from before commit 0a3484fa again, with the other fields that edit changed.
- 10 new ideas carry the edited wording (acc-beliefs-168, acc-beliefs-169, acc-beliefs-170, acc-intentions-194, acc-intentions-195, saf-intentions-435, saf-intentions-436, skp-beliefs-369, skp-intentions-204, skp-intentions-205).
- 3 ideas have wider descriptions (skp-beliefs-212, acc-intentions-054, acc-beliefs-043).
- 3 other ideas gain one children entry and nothing else (skp-intentions-141, acc-intentions-088, acc-beliefs-044); two of the restored ideas gain one too.
- Phrases for the 10 new ideas (New-SyntheticCorpus, gemini-3.5-flash-lite, 190 calls, 430 statements, $0.164) and their index rows (Export-SyntheticEmbeddings, local model).

## Checks
- Wording equals the sheet; restored fields equal 0a3484fa^; nothing else changed. Comp-Linguist checked the dry run with their own script (t/3925#12).
- Camp files written by the canonical writer; main round-trips byte for byte. Write-PovTaxonomyFile tests: 25 passed.
- Test-TaxonomyNodeCompleteness -Strict: pass, no new gap.
- Schema: the 10 new ideas have no errors. The restored ideas have the debate_tested `basis` errors main already has; the error count per file is unchanged.
- Test-TaxonomyIntegrity: the one difference from main is 10 ideas without embeddings, which the workflow makes after the merge.
- Existing phrases unchanged (none lost).

## The two points in t/3925#12
- The three widened ideas keep their plain-language text. The normal step does NOT redo it: Invoke-VernacularBatch skips an idea whose text is at the current version, so it needs -Force on these three.
- The new ideas are accepted without confidence, camp tags, logical form and operationality. Confidence, priority and operationality come from Invoke-BDIWeightAssignment, logical form from Invoke-LogicalFormPass. Neither was run here.

## Renumbered before merge
Second Opinion (t/3925#18): the PI's folder gained its own unpublished acc-beliefs-148. All ten new ids were moved up (by 20; acc-intentions by 40 and saf-intentions by 160, past ids that debate files already mention; map in the record), so the PI's next new ideas have room too. The new ids are on neither main nor the folder. Only the id strings changed; phrases and vectors are the same, no new AI calls.

## Left out
embeddings.json (re-encoded after the merge). The PI's data folder is not touched; its sync is a separate step with its own go.
