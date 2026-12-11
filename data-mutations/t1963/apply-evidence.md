# t/1963 apply evidence: topic.json, the AI pack manifest (staging first, then production data; $0, no model call)

**Authorization:** TL t/1963#2 (assigned to PowerShell as the writer; content applied byte for byte). Hash-bound go: to be recorded on t/1963 before merge. Staging is written first and verified (the staging app loads, its smoke test passes) before the production data repository is touched (t/1963 criterion 4).

**Record:** `frozen_t1963_topic.json`: 1 target (`topic.json`), 0 removals, record sha256 `9c8ae308c09591bccdb1dea37a8798dbe89bdcd57ddd343f1d030c9c00551837` (`freeze_record_check.py hash`), whole-file `file_sha256` `ed1bf27b82847d5e14f4153cecffdfc62330580e112bb54c5c67b6ce684f2014`, 2,555 bytes.

## What changes
One new file at the repository root: `topic.json`. Additive: nothing existing changes; the platform falls back to its built-in AI manifest when the file is absent. No `personas/` folder is written in phase 1 (t/1963#3), although the manifest names persona paths.

## Content
Taken with `git show origin/main:lib/topic/__fixtures__/ai-pack-topic.json` from ai-triad-research after #6771 (28f78ac67): 2,555 bytes, LF, no CR, sha256 as above. It is the PI-confirmed text of t/1962 (D-137 issue and roles, D-135 license `CC-BY-4.0`).

## Checks before the write
| check | result |
|---|---|
| bytes and sha256 of the file in this branch equal the source blob | 2,555 bytes, ed1bf27b... equal |
| no CR, trailing LF | yes |
| parses and passes `Test-TopicManifest` (version policy, `taxonomy/schemas/topic.schema.json`, the 13-code cross-field rules) | 0 issues |
| `Read-TopicManifest` loads it | topic id `ai-policy` |
| the paths in the change | `topic.json`, `data-mutations/t1963/frozen_t1963_topic.json`, `data-mutations/t1963/apply-evidence.md` only |

## Undo
Delete `topic.json`.
