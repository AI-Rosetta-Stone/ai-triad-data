# t/3249: check the laws and bills attached to policies (D-313)

Authorization: PI D-313 (t/3249#16). Confirmed rows: add `checked_at` only (t/3249#20).
Row-by-row reasons: the report behind D-313, summarised on t/3249#14.

## What was written
Only `real_world_refs` in `taxonomy/Origin/policy_actions.json`, on 52 policies.
- Removed 63 references; corrected 14; added 3.
- Kept 2 FTC Act references, rewritten as general law (partly).
- 16 confirmed rows gain `checked_at` and nothing else; their recorded `enacted` is deliberately unchanged.
- 19 rows that could not be checked are untouched.
- After: 54 references on 38 policies (before: 114 on 50).

## Bytes
- base sha256 55deb24b070d2d28d004471fc1097656704172a9f610393663361814dd9f1ddc
- result sha256 36d953b9716d1514ebbe38bcc28660ab12c36f8db83ff0a9d74a4b0a71781302
- Both round-trip through `json.dumps(indent=2, ensure_ascii=False) + newline`.

## Re-run
`python apply_frozen.py actions_t3249.json <base policy_actions.json> <out.json>` gives the result bytes above.

## Limits
- Removal judgements rest on reading saved extracts, not every law end to end.
- EU texts are as first published; later amendments were not checked. `in force` does not mean every duty applies yet.
