# t/1478 apply evidence (D-60: the adopted v5 extraction, 3 documents)

**Authorization:** TL t/1478#1 (names this write: run 20261207T050000Z-v5c413, extraction and judge only, dreyfus, regulatory-arbitrage and epistemic-boundaries now; algorithmic-accountability later as a second mutation), TL p/140#450. PI decision D-60 (adopt the v5 extraction). Claim on the anchor: t/1478#2.

**Change:** 21 NEW files under `claims/v2/<doc>/` (`current.json` and `runs/20261207T050000Z-v5c413/{calls.jsonl, canonical.txt, claims.jsonl, dropped.jsonl, manifest.json, windows.jsonl}`) for three documents. Add only: no existing file changes, no removals. Rollback: `git revert` the write commit.

## Origin of the files
Run 20261207T050000Z-v5c413 of `Invoke-ClaimDocumentRun` (ai-triad-research origin/main 0cfd698e4 / 06c10c525 runner) with the extraction prompt variant `analyses/r5-pilot/variants/v5-cited-referents.prompt` (sha256 b1315c22acc9ef88..., every claim's `provenance.prompt_sha256` = b1315c22acc9), model gemini-3.5-flash-lite (registry apiModelId; no finer served version is exposed), judge gemini-3.1-pro-preview on the frozen judge prompt 3c02e9ff03fe. The runner wrote the store; the judge verdicts were applied with `Import-ClaimJudgeVerdicts` (444 first pass at the 8,192 output ceiling plus 20 retried with the 32,768 ceiling). Files were copied byte for byte (LF only, 0 CR; per-file sha256 in the freeze record). Copy script: `research/comp-linguist/analyses/t1413/` (docs record). The same run's fourth document, algorithmic-accountability, is NOT placed (its canonical text predates the NFC fix, #6201; it is re-extracted and placed as a second mutation). The v2 run is placed nowhere.

## Counts to recount (committed tree)
| document | claims | accepted | rejected | unjudged | dropped lines | traceable_rate |
|---|---|---|---|---|---|---|
| ai-regulation-competition-arbitrage-regulatory-capture-2026 | 280 | 271 | 9 | 0 | 1 | 1.0 |
| dreyfus-revisited-third-wave-artificial-intelligence-2026 | 36 | 21 | 15 | 0 | 9 | 1.0 |
| epistemic-boundaries-macroeconomic-realities-technical-2026-1 | 63 | 58 | 5 | 0 | 3 | 1.0 |
| **total** | **379** | **350** | **29** | **0** | **13** | |

The pilot figures behind D-60 are over four documents: 433 of 464 judged claims accepted (0.933, t/1413#17); these three are 350 of 379; the fourth (algorithmic-accountability, 83 of 85) is not placed. Each `manifest.json` carries `checks.passed = true`; `current.json` names the run id. Every claim has `status` accepted or rejected (0 unjudged), `judge.verdict`, and evidence spans with offsets into that run's `canonical.txt`.

## Checks run before the push (dry run, 0 collateral)
- Diff against origin/main is 21 additions and no modification or deletion (`git diff --name-status origin/main`).
- Freeze record: `freeze_record_check.py hash` gives the recorded sha256; `freeze_record_check.py pr --base origin/main --head HEAD` run locally (result in the PR).
- Byte identity: sha256 of every committed blob equals the sha256 of the scratch store file (the `file_sha256` map in the record).
- No canonical writer applies (jsonl and run files written by the runner's own store writer; taxonomy files are not touched). No app-quiesce needed (no taxonomy or summary file is touched). No derived index changes (`source_evidence_index.json` depends on summaries and sources, not on `claims/v2`).

## Second-agent recount (element 3)
Quality-TechLead: re-count the table above on the committed tree of the PR head (`MSYS_NO_PATHCONV=1 git show <head>:<path>`), and check each `claims.jsonl` line count, status counts, `dropped.jsonl` line counts, and that every `evidence` span lies inside `canonical.txt`. Post the count on t/1478. I merge only after it, pinned to the head sha.
