# t/1781 batch 8 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (701 documents; this batch's 3).
- Documents: 3. Claims judged: 333 (expected 333), accepted: 322 (expected 322); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b8/frozen_t1781_b8.json, sha256 6c5f59b6a9d1b5519ba81b954e88b1cd7a15ab63b5fce855ff2b968a9f972691, 36 targets, 0 removals.
- Committed blobs: 36 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 40 paths named by the manifests' enrich_current; 21 are in git, 19 are listed in the run's archived.json, 0 are missing.
- Left out of git: 28 archival files, archived (tar.gz, 0.5 MB) as claims-v2-r5/claims-v2-r5-batch8-archival.tar.gz, sha256 ac13e4b60884dbd5238091d41e8d0b148c9d5ee5a65f91f5c50722c378427594, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch8-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 792978 (0.8 MB) in 36 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 0 ().

