# t/2040 apply evidence (D-223 a, data side)

- Decision: D-223 (a), PI-accepted. Go: t/2040#73 (TL hash-bound go on the plan hash below; restated t/2040#74).
- Frozen list: 711 files, 704 `claims/v2/<doc>/runs/20261207T200000Z-f011a1/canonical.txt` plus 7 `debates/*-diagnostics.json`, 78,165,296 bytes. Read from the frozen record `frozen_t2040_removal.json`, never re-derived at apply time.
- Hashes: `plan_sha256` (the hash the go names) is over sorted lines `<data path> <file sha256>`, `0560c218d1e1eccc068664a0caa7e1ce5b76303e6e0da53cbffaab4e9412588c`. `sha256` is the gate's `record_hash(targets, removals)`.
- Precondition: every file is held in ai-triad-sources main `e22389fd9eb06be66d9b0cbdb2be4e5882c41234` with matching bytes. Prod read gate met before the apply: signed-in `/api/documents/:id/evidence` read, `/health` `sourcesRepo` reads 1, fallbacks 0, failures 0 (t/2040#69, #71).
- Data base: `46d7a302abe0a5d5549167d917d23f0c8665e22c`. Before `git rm`, every committed blob's sha256 and byte count was checked against the frozen list (711 of 711 match).
- Diff: 711 deletions, plus this folder (`apply-evidence.md` and the record, which the freeze gate requires). No other file touched.
- History is untouched: the files stay readable in earlier commits. This is not a retraction.
- Revert: `git revert` of the squash commit restores all 711 files byte for byte.
- After the merge: signed-in prod evidence read with 0 fallbacks and 0 failures, and the desktop check (t/2040).
