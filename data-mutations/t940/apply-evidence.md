# t/940 item 20: clean the legacy community items (Azure blobs) and delete their old versions

- **Decision:** the PI, 2026-12-01, item 20 YES (relayed by the TL at t/940#13 and p/77#181). Item 19 (restore 01a5b764's synthesis) is NO.
- **Go:** the TL's go, **t/940#21**, bound to the record hash below, given after Security's independent plan hash matched and SO cleared (SO's verdict is on t/940 and on PR #95; Quality approved #95 at 6f07515a, t/940#26). The conditions in t/940#21 were met in order: the prune guard landed before the tool merged (#5773, `1d338489a`); #95 merged pinned at its approved head (merge commit `0639ddc3dd64c1b78422fe462f0c0026816effd9`); DeployAzure claimed on t/940#28 and posted the dry run before applying.

## What the record is, and why `freeze_record_check.py` does not cover it

`record_community_blobs.json` freezes **32 Azure blobs** in the prod `community` container (1 chat, 24 debates, 7 op-eds), not repo files. `.github/scripts/freeze_record_check.py` checks `data-mutations/<t>/frozen_*.json` records whose targets are files in this repo that exist at the unit's head and are changed by the same unit. This record has **no blob arm**, so that check does not apply to it. The file is named `record_community_blobs.json` because its targets are blobs; it is not named to dodge the check. **This document carries what the check would verify** (see "What the check would verify" below), and a second agent re-verifies it by hand.

- **Go binding:** the TL's go binds to **`dad44f0241e653e786809c3b2dc66c1d442ea18da85a2de213548d02fa238e34`**. That is **sha256 over the sorted blob/pre/post triples**: `sha256(utf8(JSON.stringify(targets sorted by blob, each mapped to [blob, pre, post])))`. It is not the data repo's `record_hash` definition (sorted `{targets, removals}` of `{file, id}`), so `freeze_record_check.py hash` will not reproduce it. The apply tool refuses to run unless `--go` equals this hash and the record's targets still hash to it.
- **The record file** `record_community_blobs.json` (33,560 bytes) has sha256 `ae89e4b6ded077caaa96b27996161c71edb3790c82f613dfec41cc81d8669162`. It is the file DeployAzure's read-only `plan` wrote (`C:\tmp\c\t940-record.json`), copied byte for byte.

## Freeze

- **Frozen by:** DeployAzure, read-only `plan`, 2026-12-01, p/332#9, posted on t/940. Tool commit `54e705ce5` (local branch `feat/t940-cleanup-tool` in Community's worktree). The tool is on main: **`1d338489a`** (the squash commit of #5773, the commit to run from). Its own commits are `54e705ce5` (tool) and `0dfae9729` (SO's prune guard), picked as `a04f11ae4` and `18ead7df8`. I checked that `communityCleanup.ts`, `communityCleanupCli.ts` and `communityCleanup.test.ts` on `origin/main` are byte-identical (same git blob ids) to the reviewed tip `0dfae9729`: SO and Security reviewed this code. The apply runs from main at that commit.
- **Prod build at freeze:** Deploy F, `c45f06772` (t/838#37), which already serves every legacy blob through the read-time projection (`projectStoredForRead`, #5769).
- **Container and prefixes read:** `community` only: `community/chats/`, `community/debates/`, `community/opeds/`. No `users/`, no `_submissions/`, no inquiries.
- **Counts:** scanned 47; already clean 15; **targets 32** (chats 1, debates 24, opeds 7); targets with nested content change 24; unreadable 0; not idempotent 0.
- **Targets:** a blob is a target when its stored content differs from its allowlist projection. The projection is the code that serves reads and publishes, and it is idempotent (a target's post projects to itself: checked for all 32).
- **Per target the record holds:** blob name (a public community item id), `pre` (sha256 of the stored bytes), `post` (sha256 of the projected bytes, `JSON.stringify(item, null, 2)` as publish writes), `removedTopLevelKeys` (names only), `nestedChange`. No content, no value, no `community_metadata`.
- **Removed top-level key counts** (names only; each is an owner-only key from the t/196#25 ruling): `app_version` 24, `commitments` 24, `convergence_signals` 24, `convergence_tracker` 24, `crux_tracker` 24, `debate_temperature` 24, `diagnostics` 24, `extraction_summary` 24, `generated_with_prompt_version` 24, `moderator_state` 24, `neutral_speaker_mapping` 24, `origin` 24, `process_rewards` 24, `protocol_id` 24, `run_id` 24, `source_content` 24, `source_ref` 24, `turn_embeddings` 24, `turn_validations` 24, `unanswered_claims_ledger` 24, `user_is_pover` 24, `debate_model` 23, `gap_injections` 23, `metadata` 23, `opening_order` 23, `position_drift` 23, `taxonomy_suggestions` 23, `missing_arguments` 21, `taxonomy_gap_analysis` 19, `adaptive_staging_diagnostics` 11, `calibration_log` 11, `cross_cutting_proposals` 11, `exclude_greatest_hits` 11, `failover_tracking` 7, `source_mode` 7, `model_api_id` 6, `doc_meta` 4, `source_key_claims_count` 3, `source_url` 3, `description` 1, `failover_untracked` 1, `regenerated_at` 1, `regenerated_from_version` 1, `title` 1 (an op-ed).

## What the check would verify, done by hand

| What `freeze_record_check.py` verifies for a file record | Blob equivalent here | Where |
|---|---|---|
| The record parses and has a 64-hex hash | The record parses; its hash is 64 hex | Community recomputed it from the 32 targets: matches (t/940#16) |
| The hash equals the one definition over the targets | The hash equals sha256 over the sorted blob/pre/post triples | The apply tool recomputes it and refuses on any mismatch; Security re-runs `plan` and compares |
| Every target exists at head | Every blob exists and still hashes to `pre` | `apply` dry run: `preMismatch` and `missing` must be 0 |
| The unit changes every target ("record without its write") | `post` is what the write produces | `apply` recomputes the projection per blob and requires it hash to `post` (`postMismatch` 0); `verify` after the write |
| A record is immutable | This file is never edited; a correction is a new record | Reviewer rule on this PR |

## Order, and who does what

1. **Security re-runs `plan` independently** (own read access) and compares the record hash and the removed-key counts. Must match `dad44f02...`.
2. **SO** reviews the tool and this record. **Security** confirms the removed-key list against the renderer (the readers-only rule). Any key a reader uses is added to the allowlist by ruling, not lost.
3. **TL's go** on the hash (t/940 comment, linked here when given).
4. **DeployAzure claims on t/940**, then runs from main: `apply` as a **dry run** (`wouldWrite` 32, `preMismatch` 0, `postMismatch` 0, `missing` 0), then `apply --apply`: one ETag-conditional overwrite per target, then the four listing `_index.json` files are removed so lists rebuild.
5. `verify`: all 32 current blobs hash to `post`. **Security recounts.**
6. `prune` as a **dry run** (it refuses unless `verify` passes for all 32), then `prune --apply`: deletes only the non-current versions of exactly these 32 blobs, with counts before and after.
7. Results are appended below as read-back and recount.

## Limits stated plainly

- Soft delete keeps a deleted version for up to 30 more days, so the old content is not gone immediately. The t/838 retention rule does not remove the 11-24 versions on its first run.
- The apply rewrites stored bytes to what Deploy F already serves; it changes no served output.
- `community_metadata` is kept exactly as stored for every target (the owner key included).
- Two identical-looking writes cannot happen: a re-apply finds `pre` no longer matches and writes nothing.

## Scope of the change (for the go): nested fields as well as top-level keys

Security's review (t/940#18, p/238#65): **24 of the 32 debates also lose NESTED fields**, not only the top-level keys listed above: transcript-entry metadata, `adaptive_staging`, `argument_network`, and `neutral_evaluations` diagnostics; 5 lose sub-keys inside `metadata.synthesis`. `metadata.synthesis` stays on all 21 entries that have it. Nothing a reader uses is removed: after #5769 (live since Deploy F) the viewer already sees exactly the cleaned form, so the apply makes **no difference to what viewers see**. The go covers both the top-level and the nested removals; `nestedChange` is true for those 24 targets in the record.

## Second-agent recount

- **Independent plan (Security, 54e705ce5, t/940#18, p/238#65):** record hash `dad44f0241e653e786809c3b2dc66c1d442ea18da85a2de213548d02fa238e34`, 32 targets (24 debates, 7 op-eds, 1 chat), notIdempotent 0. It equals DeployAzure's hash. Security also read the tool code (no changes asked) and found no community-view reader for any removed key, so nothing is added to the allowlist.
- **After the write (Security, t/940#38, read-only, own login):** (1) `verify` against Security's own record, taken before apply: targets 32, matchPost 32, notPost 0, missing 0. (2) A fresh `plan` over the whole community debates/chats/op-eds set: scanned 47, unreadable 0, alreadyClean 47, targets 0, nested change 0, no removed keys (its hash is the hash of an empty target list). (3) Nested diff of stored against projected over all 47 items: 0 removed paths, 0 added; `metadata.synthesis` on 21 transcript entries before and after.

## Apply, read-back and prune results

All steps ran from main at `1d338489a`, by DeployAzure (the shared sign-in, `DefaultAzureCredential`), 2026-12-01. Outputs are counts only; the full stdout is on t/940 at the comments cited.

| step | result | where |
|---|---|---|
| `apply` dry run | targets 32, wouldWrite 32, written 0, preMismatch 0, postMismatch 0, missing 0, conflict 0 | t/940#29 (14:10Z), repeated t/940#35 (14:14Z), same counts |
| `apply --apply`, first attempt (shared sign-in held Reader only) | written **0**, conflict **32**: the writes were refused for permission, not changed; a read-only `verify` showed matchPost 0, notPost 32 (blobs untouched) | t/940#30 (14:11Z). The tool counts any refused write as `conflict`; the pre-hashes matched, so none was a blob change (t/940#32) |
| Window 1: Storage Blob Data Contributor on the `community` container | created 14:13:47Z, removed 14:17:34Z (about 3m47s); ARM read-back 14:17:48Z: 0 assignments of any role at that scope | Azure, t/940#34 and #39 |
| `apply --apply`, second attempt (about a minute after the grant, role still propagating) | written 0, conflict 32 | t/940#36 |
| `apply --apply`, third attempt (14:15:56Z to 14:16:31Z) | targets 32, wouldWrite 32, **written 32**, preMismatch 0, postMismatch 0, missing 0, **conflict 0**, **indexesRemoved 4** | t/940#36 |
| `verify` | targets 32, **matchPost 32**, notPost 0, missing 0 | t/940#36 |
| Listing after apply (blob listing, counts only) | chats 13, debates 24, opeds 10 = 47 (plan scanned 47; unchanged); no `_index.json` present | t/940#36 |
| Security's recount (no grant held) | see "Second-agent recount" above | t/940#38 |
| Viewer-side read-back (Community, anonymous browser session, GET only) | lists: chats 13, debates 24, opeds 10, JSON; `@` in list bodies 0; display `Contributor-xxxxxxxx` on 13, 24 and 10; one item per kind with none of the owner-only keys, transcript or opeds present; index blobs after: chats 1, debates 1, opeds 1, inquiries 0 (rebuilds on its own first list) | t/940#41, #42 |
| Window 2: Storage Blob Data Owner on the `community` container (prune needs `deleteBlobVersion/action`, which Contributor lacks) | created 14:19:53Z, removed 14:21:52Z (20 s after prune ended); ARM read-back 14:22:04Z: 0 assignments of any role at that scope | Azure, t/940#39 and #43 |
| `prune` dry run | targets 32, versionsBefore 65, nonCurrentBefore 33, deleted 0, skippedBadListing 0 (65 = 32 current + 33 non-current: each listing had exactly one current version) | t/940#40 (14:20Z) |
| `prune --apply` (14:21:02Z to 14:21:32Z) | targets 32, versionsBefore 65, nonCurrentBefore 33, **deleted 33**, **nonCurrentAfter 0**, **skippedBadListing 0**; the run is complete | t/940#42 |

**Honest ceiling:** blob soft delete keeps a deleted version recoverable for up to 30 more days (the prod soft-delete retention), so the 33 old versions are not unrecoverable until then.

**Grants:** both t/940 grants are gone (ARM read-backs above). What the shared sign-in still holds are two account-scope roles that pre-date this ticket and were not created for it: `Storage Blob Data Reader` and `Storage Account Backup Contributor`.

**Scope as run:** top-level owner-only keys removed from all 32 blobs, and nested fields from 24 debates (Security p/238#65, accepted by the TL in t/940#21); `metadata.synthesis` kept on all 21 entries that carry it; no change to what viewers see (Deploy F already served the projected form).
