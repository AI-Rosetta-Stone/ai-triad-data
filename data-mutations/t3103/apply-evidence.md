# t/3103 apply evidence: the AI pack's wording file, production (no model call)

**Authorization:** Tech Lead go for the live write, t/3103#50 (D-280), on data commit f87db0df. Staging write ai-triad-data-staging#21 passed Quality, Comp-Linguist and Second Opinion (t/3103#35, #38, #40).

**Record:** `frozen_t3103_ai_wording.json`: 1 target, 0 removals, record sha256 `22f89526233990858f65bd4359a634984cba78763ac0d563b247fca6c30c6dd9`. File sha256 `930eff73aab477904f2d30c29e9a80a4e24896101d4d61ecc1eba3ea52661244`.

## Checks before the write
Rebuilt twice from release 4a82a807b (live, t/3103#47): same bytes. t/3106's two-copies report: no difference in the wording file, and one changed value is reported (control). It reports differences in two files not written here (t/3103#49, t/3917). Prompt renders were compared for the staging write (t/3103#30), not repeated.

## Undo
restore wording/wording.json from blob 96c41730f8555d1a1d72566f77e83d4e297cdcbc (revert the commit)
