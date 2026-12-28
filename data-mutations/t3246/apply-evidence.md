# t/3246: merge 7 duplicate policies (D-277)

Authorization: PI D-277 (t/3246#10). Production condition (t/3246#14): met, checked in t/3246#20.

## What was written
- Keep <- retire: pol-1633 <- pol-3281, pol-3372 <- pol-3373, pol-1961 <- pol-3260, pol-093 <- pol-3244, pol-299 <- pol-3332, pol-1527 <- pol-2860, pol-3063 <- pol-3118.
- Retired entries stay: `status: merged`, `merged_into`, `member_count: 0`.
- Survivors: `member_count` and `source_povs` recomputed from the links; tags and references unioned.
- 7 idea links now point at the survivor: saf-intentions-218 (was pol-3244), saf-beliefs-226 (was pol-3260), saf-intentions-247 (was pol-3373), skp-beliefs-252 (was pol-3281), sit-269 (was pol-2860), sit-374 (was pol-3118), sit-439 (was pol-3332).

## Checks (on data 1fbc44fe)
- The links found equal the frozen list; every stored `member_count` of the 14 matched its links before the write.
- Each edited file round-trips byte for byte before editing.
- Test-TaxonomyNodeCompleteness -Strict passes; Write-PovTaxonomyFile tests 21 passed.
