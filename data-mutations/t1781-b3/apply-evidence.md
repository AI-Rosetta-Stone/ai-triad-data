# t/1781 batch 3 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 100).
- Documents: 100. Claims judged: 23552 (expected 23552), accepted: 22390 (expected 22390); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b3/frozen_t1781_b3.json, sha256 aa81dea7f193ba81416485032056ba8a2b01ce97b9abc22d0c33d5b0ba771d9f, 1200 targets, 12 removals.
- Committed blobs: 1200 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1315 paths named by the manifests' enrich_current; 700 are in git, 615 are listed in the run's archived.json, 0 are missing.
- Left out of git: 915 archival files, archived (tar.gz, 37.1 MB) as claims-v2-r5/claims-v2-r5-batch3-archival.tar.gz, sha256 87fa3f2790dcee66680258ebcdc26482c3296c099c1fae77d95370d4147478d5, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch3-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 62579800 (59.7 MB) in 1200 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 2 (dreyfus-revisited-third-wave-artificial-intelligence-2026/20261207T050000Z-v5c413, epistemic-boundaries-macroeconomic-realities-technical-2026-1/20261207T050000Z-v5c413).
