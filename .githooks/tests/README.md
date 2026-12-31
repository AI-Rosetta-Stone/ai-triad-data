# Hook arm scripts

Gate Verification arms for the data-repo hooks. Every arm goes through a **real `git commit`**, so it exercises the same `GIT_INDEX_FILE` that production uses, on **both index paths** (a bare commit and a pathspec commit).

> **These scripts PRINT results; they do not ASSERT.** A CI job (t/3913) must compare each arm against the table below, checking **both** the commit outcome (`COMMIT CREATED` / `REFUSED`) **and** the hook's tagged output. In warn mode every commit succeeds, so "the commit was created" proves nothing (Sage #202). Only the printed warning distinguishes a firing arm from a silent one.

| Script | Hook | Runs in | Needs |
|---|---|---|---|
| `gv-commit-msg.sh <1\|0>` | `commit-msg` (node-removal guard, t/3851) | temp repo | bash, git, python3 |
| `gv-situations-bdi.sh <1\|0>` | `pre-commit` → `situations-bdi-check` (t/3892) | temp repo | + `pwsh`, `AI_TRIAD_CODE_ROOT` = an ai-triad-research checkout with `origin/main` fetched |
| `gv-pov-tags.sh <1\|0>` | `pre-commit` → `pov-tags-check` (t/3970) | temp repo | + `node`, `AI_TRIAD_CODE_ROOT` = an ai-triad-research checkout with `node_modules` installed |
| `gv-conflicts-shape.sh <1\|0>` | `pre-commit` → `conflicts-shape-check` (t/3953) | temp repo | + `node`, `tar`, `AI_TRIAD_CODE_ROOT` = an ai-triad-research checkout with `node_modules` installed and `conflict-shape-cli.ts` committed at `AI_TRIAD_CHECKER_REF` |
| `livefire-situations-bdi.sh [ref]` | the **deployed** situation check | **a throwaway worktree of this repo**: real `core.hooksPath`, real `situations.json`; commits are local and discarded, never pushed | + `pwsh`, the code repo as a sibling of this repo's main checkout |

`<1|0>` is `WARN_ONLY`. Run both. `HOOK_SRC` overrides which `.githooks` is under test (default: the directory above `tests/`).

**Why the live-fire exists:** the two temp-repo harnesses could not catch the two defects fixed in #17. Both appear only **inside a linked worktree**, using the **default** code-root path: `--show-toplevel` resolves to the worktree, and git exports `GIT_DIR` to hooks, which overrides `git -C`. CI should run the hook arms from a linked worktree as well as a normal checkout.

## Expected results

### `gv-commit-msg.sh`
| Arm | Blocking (`0`) | Warn (`1`) | Tag to assert | Record `result` |
|---|---|---|---|---|
| 1 clean, taxonomy untouched | created | created | none | `skip` |
| 2 removal, no ack (bare) | **refused** | created | `[node-removal-guard]` naming `acc-002` + whole-index warning | `violation` |
| 3 removal, correct ack | created | created | OK line | `pass` |
| 4 removal, wrong ack | **refused** | created | names both the spurious (`acc-999`) and the unacked (`acc-002`) id | `violation` |
| 5 addition only | created | created | none | `pass` |
| 6 malformed staged JSON | **refused** | created | COULD NOT VERIFY / refuse-to-guess | `unverified` |
| 7 HEAD malformed, commit repairs it | created | created | repair escape | `pass` |
| 8 pathspec, peer's removal staged | created (`README.md` only; 3 nodes at commit) | created | none | `skip` |
| 9 pathspec, own removal | **refused** | created | fires, trailer advice, **no** whole-index warning | `violation` |
| 10 pathspec, own removal, acked | created | created | OK line | `pass` |
| 11 reachability: unmerged path | git aborts first; the hook never runs | same | prints `OK: hook never ran` | none (correct: the hook never ran) |
| 12 whole-file deletion | **refused** | created | all of the file's nodes named | `violation` |
| 13 BOM in staged copy, no removal | created | created | none (**not** COULD NOT VERIFY) | `pass` |
| 14 BOM at HEAD, plain staged + removal | **refused** | created | fires, names `acc-002` | `violation` |
| 15 BOM on both sides + removal | **refused** | created | fires, names `acc-002` | `violation` |

**Execution record (t/3851).** Every arm except 11 must append **exactly one** `"hook":"node-removal"` line, printed as `telemetry: <result>/<action>`. `action` is `refused` where blocking mode refuses the commit, otherwise `allowed`. Same purpose and same log file as the situations record below: it is how the real warn cycle is read, and the only thing that tells a silent pass (arms 1, 5, 8, 13) from a hook that never ran.

### `gv-situations-bdi.sh`
| Arm | Blocking (`0`) | Warn (`1`) | Tag to assert | Record `result` |
|---|---|---|---|---|
| 1 `situations.json` not staged | created | created | none | `skip` |
| 2 valid new situation | created | created | none | `pass` |
| 3 flat new situation | **refused** | created | `[situation-bdi] WARNING` naming it | `violation` |
| 4 `N/A` belief (sentinel) | **refused** | created | `[situation-bdi] WARNING` | `violation` |
| 5 changed-only: untouched live flat + valid edit | created | created | none | `pass` |
| 6 index not disk: flat edit left unstaged | created (`sit-006` not in commit) | created | none | `pass` |
| 7 pathspec commit of a flat file | **refused** | created | `[situation-bdi] WARNING` | `violation` |
| 8 pathspec of unrelated file, peer's flat staged | created (`README.md` only) | created | none | `skip` |
| 9 checker ref unreadable | **refused** | created | `[situation-bdi] COULD NOT VERIFY` | `unverified` |
| 10 `pwsh` absent from PATH | **refused** | created | `[situation-bdi] COULD NOT VERIFY` | `unverified` |
| 11 pwsh runner crashes before emitting any VIOLATION line (t/4022) | **refused** | created | `[situation-bdi] COULD NOT VERIFY`, never WARNING | `unverified` |

**Arm 11 (t/4022) vs. arm 10:** arm 10 proves pwsh is never invoked (not on PATH). Arm 11 proves the opposite case -- pwsh *is* invoked, but the runner file itself fails to PARSE (a syntax error), which is terminating before the runner's own try/catch is ever reached. pwsh exits 1 for that, the same code the runner uses for "violations found," so this is the arm that exercises the rc=1 VIOLATION-line-vs-crash discriminator in `situations-bdi-check` -- distinct from the runner's *internal* load/parse failures (classifier/checker missing), which the runner's own try/catch already converts to exit 2 and arm 9 already covers.

**Execution record (t/3892#6).** Every arm must append **exactly one** line to the hook's telemetry log, printed by the harness as `telemetry: <result>/<action>`. `action` is `refused` where blocking mode refuses the commit, otherwise `allowed`. This is the only thing that tells a silent pass (arms 2, 5, 6) from a hook that never ran, and it is what the real warn cycle is read from. The harness points `AI_TRIAD_HOOK_TELEMETRY` at a file **outside** the temp repo, because each arm's `git clean -fd` would delete one inside it. Since t/3970, `pre-commit` also runs `pov-tags-check` and appends its OWN record to this SAME shared file -- `telemetry_since()` filters to `"hook":"situation-bdi"` lines specifically, never just "the last line" or "any new line," so a sibling hook's quiet pass can't be mistaken for (or mask) this one's record.

### `gv-pov-tags.sh`
| Arm | Blocking (`0`) | Warn (`1`) | Tag to assert | Record `result` |
|---|---|---|---|---|
| 1 no watched file staged | created | created | none | `skip` |
| 2 valid tagged node, registered id, one-element array | created | created | none | `pass` |
| 3 unknown tag id | **refused** | created | `[pov-tags] WARNING` naming it | `violation` |
| 4 duplicate tag id | **refused** | created | `[pov-tags] WARNING` | `violation` |
| 5 wrong-POV id (registered for a different POV) | **refused** | created | `[pov-tags] WARNING` | `violation` |
| 6 scalar `pov_tags` (not an array) | **refused** | created | `[pov-tags] WARNING` | `violation` |
| 7 tags on a situation node | **refused** | created | `[pov-tags] WARNING` | `violation` |
| 8 unrelated file staged, peer's bad tag unstaged on disk | created (`README.md` only) | created | none | `skip` |
| 9 tsx unreachable | **refused** | created | `[pov-tags] COULD NOT VERIFY` | `unverified` |
| 10 checker fails to load (t/4022) | **refused** | created | `[pov-tags] COULD NOT VERIFY`, never WARNING | `unverified` |
| 11 valid, POSIX-form CODE_ROOT (t/4027) | created | created | none, never COULD NOT VERIFY | `pass` |

The live registry (`lib/debate/soul-docs/pov-tags.json` on `origin/main`) is empty until t/3962 starts writing tags, so arms needing a *registered* id (2–7) build a throwaway fixture code-repo nested inside `AI_TRIAD_CODE_ROOT` -- the REAL `lib/schema/{povTags,pov-tags-cli}.ts` and `lib/flight-recorder/*.ts` (never reimplemented), plus a fixture registry with one controlled tag (`tag-a`, accelerationist-only) and a `node_modules/.bin/tsx` wrapper execing the real binary, so Node's upward `node_modules` resolution (for `zod`) still reaches the real checkout's install. Arm 9 removes that wrapper to prove the unreachable-tsx arm, independent of the fixture's own install state.

**Arm 10 (t/4022) vs. arm 9:** arm 9 proves tsx is never *invoked* (no runner found at all). Arm 10 proves the opposite case -- tsx *is* invoked and extraction succeeds, but the CLI throws at load time (an uncaught import error, simulated by prepending a bad import to the fixture's `pov-tags-cli.ts`). Node exits 1 on that crash, the SAME exit code the CLI's own try/catch uses for "tags invalid" -- so this arm is the one that actually exercises the rc=1 verdict-JSON-vs-crash-trace discriminator in `pov-tags-check`, not the separate (and already-correct) "closure file missing" extraction guard.

**Arm 11 (t/4027):** the fixture wrapper used to `exec` the REAL `.bin/tsx` shim by absolute path. Under `MSYS_NO_PATHCONV=1` (which `pov-tags-check` itself always sets), that shim's own internal path resolution breaks IF the embedded path is a true POSIX-style path (`/c/...`, as `cygpath -u` would produce) rather than the `C:/...` drive-letter form every other arm happens to use -- node receives it unconverted, misreads the leading `/` as "current drive root", and mangles it to `C:\c\Users\...`, so a perfectly valid commit read COULD NOT VERIFY. The real hooks are unaffected (they invoke `.bin/tsx` directly, no re-exec layer: TL t/4021#5) -- this is harness-only. Fixed by `build_tsx_wrapper`, which skips the shim and invokes tsx's own entry point via `node`, winpath-converting the entry-point path at wrapper-creation time regardless of which form the caller's CODE_ROOT arrives in. Arm 11 rebuilds the SAME wrapper (via `build_tsx_wrapper`, not a re-derived copy) from a `cygpath -u`-converted root, proving the fix for the one combination that actually broke it.

### `gv-conflicts-shape.sh`
| Arm | Blocking (`0`) | Warn (`1`) | Tag to assert | Record `result` |
|---|---|---|---|---|
| 1 nested array (the t/3948 bug) | **refused** | created | `[conflicts-shape] WARNING` naming the path | `violation` |
| 2 non-string element | **refused** | created | `[conflicts-shape] WARNING` | `violation` |
| 3 valid file | created | created | none | `pass` |
| 4 unrelated file staged | created | created | none | `skip` |
| 5 deleted conflict file | created | created | none (nothing to validate) | `pass` |
| 6 t/3948 replay: the real `c034f34b` incident files | **refused** | created | `[conflicts-shape] WARNING` naming all 3 files | `violation` |
| 7 tsx unreachable | **refused** | created | `[conflicts-shape] COULD NOT VERIFY` | `unverified` |
| 8 checker fails to load (t/4022) | **refused** | created | `[conflicts-shape] COULD NOT VERIFY`, never WARNING | `unverified` |
| 9 valid, POSIX-form CODE_ROOT (t/4027) | created | created | none, never COULD NOT VERIFY | `pass` |

**Arm 8 (t/4022) vs. arm 7:** arm 7 proves tsx is never invoked. Arm 8 proves the opposite case -- a throwaway fixture repo under `$REAL_CODE_ROOT/tmp/` (never the shared checkout) with its own `conflict-shape-cli.ts` whose first line is a bad import, archived/extracted successfully, but throwing when tsx actually runs it. Node's exit 1 on that crash is the same code the CLI's own try/catch uses for "shape invalid," so this is the arm that exercises the rc=1 verdict-JSON-vs-crash-trace discriminator in `conflicts-shape-check`.

**Arm 9 (t/4027):** this harness's primary runner (not a nested fixture wrapper, since this hook needs no fixture code-repo) is the REAL checkout's own `node_modules/.bin/tsx`. Under `MSYS_NO_PATHCONV=1` (which `conflicts-shape-check` itself always sets), re-exec'ing that shim's own internal path resolution breaks IF the embedded CODE_ROOT is a true POSIX-style path (`/c/...`, as `cygpath -u` would produce) -- node receives it unconverted and mangles it to `C:\c\Users\...`, so a valid commit read COULD NOT VERIFY. Fixed, same as `gv-pov-tags.sh`, by `build_tsx_wrapper`: skip the shim, invoke tsx's entry point via `node`, winpath-converted at wrapper-creation time regardless of the caller's CODE_ROOT form. Arm 9 temporarily swaps the REAL checkout's `.bin/tsx` for one rebuilt from a POSIX-converted root (same swap-and-restore pattern as arm 7's tsx-unreachable test), proving the fix for the one combination that actually broke it.

Unlike `gv-pov-tags.sh`, this harness needs no fixture code-repo: `conflictFileSchema` (the rule under test) has no mutable-registry dependency, so `AI_TRIAD_CODE_ROOT`/`AI_TRIAD_CHECKER_REF` point straight at the real checkout and the branch under test. `conflict-shape-cli.ts` and its import closure (`lib/`, `taxonomy-editor/src/renderer/utils/validation.ts`, `taxonomy-editor/tsconfig*.json`) are pulled via `git archive`, not a hand-maintained file list (the `CLOSURE` list in `pov-tags-check` is a known drift vector, t/3970#5) — `validation.ts` imports through `@lib/*` aliases into a large, moving set of `lib/` files.

**Scratch-location deviation, found live-firing this hook (not in the original spec):** the extracted archive is placed at `CODE_ROOT/tmp/conflicts-shape-check.*`, **not** `CODE_ROOT/node_modules/.cache/` (which is correct for `pov-tags-check`, t/3970, but wrong here). `node_modules/.cache` resolves `zod` correctly (Node's own upward walk) but SILENTLY breaks `tsx --tsconfig`'s `@lib/*` path-alias resolution, because most resolvers — tsx's included, confirmed empirically — treat anything whose path contains a `node_modules` segment as a pre-built third-party dependency and skip alias transformation for it. `CODE_ROOT/tmp/` is already gitignored at the repo root, sits outside any `node_modules` path segment (so alias resolution runs normally), and is still close enough for Node's upward walk to find `CODE_ROOT/node_modules` for `zod`. Verified both constraints together, live, before relying on it.

### `livefire-situations-bdi.sh` (follows the DEPLOYED mode)
The script prints `deployed WARN_ONLY=N` from the hook under test, and the assertion picks the matching table; a log without that line fails. **Blocking (`WARN_ONLY=0`, deployed since the t/3892 flip):**

| Arm | Commit | Expect | Record |
|---|---|---|---|
| A flat situation, bare commit | **refused** | `[situation-bdi] WARNING` naming `sit-livefire-001`, plus the `WHOLE-INDEX commit` advice | `violation/refused worktree=true` |
| B valid relabel of `sit-001` | created | no `[situation-bdi]` output | `pass/allowed worktree=true` |
| C flat situation, pathspec commit | **refused** | `[situation-bdi] WARNING`, and **no** `WHOLE-INDEX` advice (temp index) | `violation/refused worktree=true` |
| D bogus `AI_TRIAD_CODE_ROOT` | **refused** | `COULD NOT VERIFY` naming the bogus path (override honoured) | `unverified/refused worktree=true` |

**Warn (`WARN_ONLY=1`, the pre-flip contract):** every commit is created; A and C print the `WARNING`, B is silent, D prints `COULD NOT VERIFY`; every record's action is `allowed`.

Any `COULD NOT VERIFY` in arms A–C means the check **did not run**: a defect, not a pass. The live-fire sends its records to a temp file, never the real warn-cycle log.

## `test_rationale_guard.py`

The edge rationale guard in `pre-commit`. It asserts for itself (`python3 -m unittest`), unlike the scripts above: real commits, bare and by pathspec. A moved edge (one endpoint changed, all else equal) is accepted; a changed rationale, a plain removal or two removals against one addition are refused.
