# t/651: move app user content out of the public data repo

- **Decisions:** the PI, 2026-11-25. Option (a), research-run debates stay public, a targeted Support purge, no archive copy, and the branch plan 5h. Relayed by the TL at t/651#7 to #10 and #15. Redaction ruling: TL, t/651#12. **Freeze go:** TL, t/651#21 (2026-11-30).
- **Base:** origin/main b453f5771698e0d01b7cf2eb1b43c3722b558128.
- **Pre-freeze checks (t/651#21):**
  - (1) The last debate-tested sweep run before the move (45814263273, 2026-11-26) logged 308 session files, `entriesCreated=0` and `Lag: 0`. The sweep was retired afterwards (t/709), and no `debates/debate-*` file was added after 2026-11-25.
  - (2) #5527 (merge e8ba48626) is an ancestor of the prod build 872cf8edb (prod `/health` buildSha read 2026-11-30).

## Removals (468 files, listed in frozen_t651_user_content.json)

| path | files |
|---|---|
| `debates/debate-*` (app-made debates: 308 `.json`, 1 `.json.tmp2`, 5 in one `-brief/` folder) | 314 |
| `chats/` | 23 |
| `oped-sets/` | 32 |
| `admin/errors/` | 91 |
| `admin/feedback/` | 3 |
| `analytics/` | 3 |
| `community/` | 2 |

`users/` and `preferences/` hold 0 files on main. The named research-run debates under `debates/` are untouched (PI decision): only names beginning `debate-` are removed.

## Redactions (4 targets, 1 replacement each)

`debates/validation-13`, `-14`, `-15` and `-16` (the `*-diagnostics.json` files) each held one third-party email address. Each is replaced by `[email removed]`. The write went through the files' canonical serializer, `json.dumps(indent=2, ensure_ascii=False)` with no trailing newline, which was checked to round-trip each input byte for byte first. The output equals a plain substring replacement byte for byte, re-serializes identically, and holds 0 address matches. Each file is 4 bytes shorter. Nothing else in the files changed.

## .gitignore

Adds `/analytics/`, `admin/errors/`, `admin/feedback/`, `/community/`, `/chats/`, `/oped-sets/`, `/users/` and `debates/debate-*` (anchored to the repo root, so kept research folders deeper down are not matched; SO, t/651), so a local data folder that still holds these files can't re-commit them (TL ruling t/651#4).

## Branches (after this PR merges)

The record lists all 57 non-main branches at freeze, each as `sha256(name)[0:12]` with its tip. Names stay off this repo. At freeze: 46 stale (no commit in 14 days, no open PR), 11 active, 0 with an open PR. All 57 hold at least one of the 14 purge-list files. 7 hold `preferences/`, 3 of them active. At run time, staleness and tips are re-checked. Stale branches are deleted. Each active branch gets one commit removing the 14 purge-list files (redacting the 4 research files) and `preferences/`. A branch whose tip moved is skipped and reported. The read-back goes on t/651.

## Not done here

History is not rewritten (PI decision). After the branch pass, the PI files the GitHub Support request for the 14 purge-list files (t/651#11). Before pulling, the PI runs `git rm -r --cached` on these paths in their local data folder, so the local files survive.

## Second-agent recount

Quality, on this PR's head, before merge (t/651#21 check 4).
