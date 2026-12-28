# t/3551 and t/3559 on live: apply evidence

Go: t/3551#18 (testing figures), t/3559#26 (47 debates). PI: D-296 (a), D-304 (a), D-309 (a).
Code: ai-triad-research `main` at `86bbb6b68` (#9084: t/3640, t/3641), `lib/debate/backfillDebateTested.ts`. No AI calls.
Base: ai-triad-data `main` at `914f03ea` (after #233).

The two steps are separate commits and separate freeze records (`data-mutations/t3551/`, `data-mutations/t3559/`).
The debates read are the same 47 as in the first build, listed with each file's sha256 in `debates.json`.
They were read from the PI's saved debates, which were not written.
`e0ded69e` (stopped at its opening) and `9d4dd6eb` (newer than the PI's yes) are left out.

## Step 1, t/3551 (commit `5cc1ad50`)

- Ideas given `testing_figures`: 1,080.
- `debate_tested` records changed: 0.

## Step 2, t/3559 (commit `21690dca`)

- Debates: 47. Entries added: 1,670, all `cited` / `not_recorded`. Entries removed or changed: 0.
- Records changed: 677 = 557 ideas with a new entry + 56 where the tier alone changes +
  30 where tier and last-tested date change + 34 where the date alone changes.
  The changes with no new entry follow from the rules approved at t/3551#18 and fixed in #9084.
- Testing figures recounted: 557.
- Tiers: untested 282 → 187, cited 83 → 178, contested 390 → 715, well_tested 325 → 0.
- Fields in an added entry: `debate_id`, `date`, `pipeline_version`, `verdict`, `basis`, `strongest_attack_encountered` (null), `claim_outcomes` (zeros), `concession` (null).

## Difference from the first build (`73e33f11`), idea by idea

Listed in `difference-from-first-build.json`: 266 ideas differ, and only in these ways.

- 50 more entries, on 46 ideas (citations written as `{node_id}` objects, t/3640). None removed or changed.
- 247 ideas have a newer `last_tested` (t/3641). No date is older than the idea's newest entry.
- 3 ideas move from no tier to `cited`.

## Checks

- Only `testing_figures` and `debate_tested` differ from `main`; idea order, ids and every other field are equal.
- No debate title appears in the written fields. No entry field holds text or a person.
- A second run of both steps leaves the three files byte-identical.
- `tests/Write-PovTaxonomyFile.Tests.ps1` on these files: 21 passed, 0 failed.
- sha256 after step 2:
  - `accelerationist.json` `d0e6b3bbc3d5ce46b372069cec67b65d873ebdcb9fc7711524eb5b3183f9ba44`
  - `safetyist.json` `1ce58f3b8276ab0ecc28a2700489c78fa45ba25d6220a6a13701ed57c86709c9`
  - `skeptic.json` `feb44e947237315dc30f63e88f142d6b87d42f51aed116f903cfd10298929163`
