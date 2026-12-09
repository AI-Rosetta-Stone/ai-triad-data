# t/1682 part 2b: group B, the Repair-PovLineage output and the six BDI-decomposed situations

Anchor: t/1682 (TL p/37#955 asked for the checks below). Built from the sha256-verified backup of the PI's tree (C:/tmp/c/t1682/backup, MANIFEST.json), never from the live tree, in a scratch worktree on top of main b7c92e4f (part 2a).

## POV files: 3-way patch, checked
`git merge-file` with base = fc51ed81's file, ours = main's file (with part 2a's plain descriptions), theirs = the PI's file after Repair-PovLineage; no conflicts. Checks (C:/tmp/c/t1682-p2b-verify.py):

| file | nodes main / merged | plain_description on main | changed or lost in 2b | nodes with a lineage change | other changes vs main | differs from the PI's file other than plain_description |
|---|---|---|---|---|---|---|
| accelerationist | 235 / 235 | 235 | 0 | 16 | 0 | 0 |
| safetyist | 407 / 407 | 407 | 0 | 21 | 0 | 0 |
| skeptic | 409 / 409 | 409 | 0 | 28 | 0 | 0 |

So every plain_description on main survives unchanged, and the only POV changes are graph_attributes.intellectual_lineage on 65 nodes (Repair-PovLineage). Node ids and order are unchanged; file-level keys equal the PI's.

## situations.json: CL's BDI applied through Write-PovTaxonomyFile
Source: the PI's file from the backup (its sha256 matches the manifest). CL's file research/comp-linguist/analyses/t1682/bdi-sit498-503.json, sha256 `64200bbabb2be31633fe124d0fdb99f6f9aeaf20ec53bb1c6f858a17caa3e0d7` (6 situations x 3 POVs x belief/desire/intention/summary, none empty; agent-drafted by Comp-Linguist). Only the six nodes' `interpretations` differ from the PI's file; descriptions and every other field are unchanged; file-level keys equal. The data repo's situations-bdi pre-commit hook passed on the commit (no --no-verify). The new situations' embedding text is the description only (field_weights description=1.0), so no embedding recompute (TL p/37#933).

## Canonical bytes (6a)
The committed blobs of the four POV and situations files equal scripts/json-canonical.mjs output; lineage-enrichments.json is LF (CRLF folded).

## Landed files (sha256 of the committed blob)
- `taxonomy/Origin/accelerationist.json` sha256 `9e6b56b8a6a02ab5d968526f03c451dffaaddf5e978d68aeaa1a0dccb4d07b19`
- `taxonomy/Origin/safetyist.json` sha256 `d0a18c0f23f5c3fa7da968f92a8cb4a95b7e4860c6d4e403709d41b4b0e6e279`
- `taxonomy/Origin/skeptic.json` sha256 `84b623c2a181ea7e0a00a47f8d76910e07c22b46d4405148eaeee8da9b54a2d2`
- `taxonomy/Origin/situations.json` sha256 `eaf7926907bc8195896910b4c6269c71ba9536b7e2359c2d11e6189c6409b22a`
- `calibration/core/lineage-enrichments.json` sha256 `f0801e65fd55bf4bf68c8c776fc1d77d8fc79e38600d22d829cbae2248fd1a39`
