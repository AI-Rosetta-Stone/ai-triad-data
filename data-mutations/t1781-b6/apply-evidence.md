# t/1781 batch 6 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 100).
- Documents: 100. Claims judged: 21315 (expected 21315), accepted: 19830 (expected 19830); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b6/frozen_t1781_b6.json, sha256 864ffc82b8fb77bad6fbb0d4d1a1a31c4ed3e2eb3a513dcf943d421c31cade01, 1204 targets, 0 removals.
- Committed blobs: 1204 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1305 paths named by the manifests' enrich_current; 700 are in git, 605 are listed in the run's archived.json, 0 are missing.
- Left out of git: 908 archival files, archived (tar.gz, 33.7 MB) as claims-v2-r5/claims-v2-r5-batch6-archival.tar.gz, sha256 8d02adfdcddf919f7fe42cc7f2090d34b48dba640f20a5c1b5c862915b7007f6, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch6-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 56941759 (54.3 MB) in 1204 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 0 ().
