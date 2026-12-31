# t/3939: fields for the restored ideas' new wording and three plain texts

Authorization: Tech Lead go in t/3939#4; camp tags and link homes decided by Comp-Linguist in t/3939#5.
The merge waits for Comp-Linguist's read of the three plain texts, Quality's recount and the Tech Lead's go.

## Written (9 targets, frozen_t3939.json, committed first)
- Plain-language text redone for acc-intentions-054, acc-beliefs-043, skp-beliefs-212: Invoke-VernacularBatch -Id <3> -Force,
  gemini-3.5-flash-lite, 3 calls, $0.0011 (limit $0.05). Version flash-lite:v1 to v2.
- Comp-Linguist's read (t/3939#8): one clause corrected by hand in acc-beliefs-043 and one in skp-beliefs-212; both are now
  plain_description_provenance 'agent-corrected'.
- Confidence 0.83 on skp-beliefs-369 (formula inputs present), history date 2026-12-31.
- Camp tags on skp-beliefs-369, skp-intentions-204, skp-intentions-205 (Set-PovNodeTags, which runs the tag gate).
- NOT committed yet: the three `proposed` link moves. The rationale guard (t/2945) keys a link by its endpoints, so a moved
  link reads as a lost rationale and the commit is refused. The rationales are kept. Tech Lead ruling (t/3939#7): the moves wait for a ticket that teaches the guard about moves.

## Left empty on purpose
| Idea | Field | Missing input |
|---|---|---|
| acc-beliefs-168 | confidence | epistemic type, falsifiability |
| acc-beliefs-169 | confidence | epistemic type |
| acc-beliefs-170 | confidence | falsifiability (an empirical claim) |
| acc-intentions-194, acc-intentions-195, saf-intentions-435, saf-intentions-436, skp-intentions-204, skp-intentions-205 | operationality | falsifiability and situation links; the value would be the no-children default (4) |

Logical form stays empty on all ten (t/3939#4). The three widened ideas keep their confidence and operationality.

## Checks
- Field-by-field comparison with the base: only the frozen targets and fields changed; counts and file-level keys unchanged.
- Both camp files equal the canonical writer's output (so did the prepared edges.json). Write-PovTaxonomyFile tests against this tree: 25 passed.
- Set-PovNodeTags splices the tags in a non-canonical form; skeptic.json was re-serialized with Write-PovTaxonomyFile before commit.

## The PI's data folder
It has unpublished edits in accelerationist.json and skeptic.json, which this PR also changes (and in edges.json). Checked read only before
writing: none of them touches these ideas or links. The folder is not synced here; it follows with the next sync (t/3939#4).
