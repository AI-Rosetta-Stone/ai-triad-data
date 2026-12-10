# t/1781 batch 7 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 98).
- Documents: 98. Claims judged: 17499 (expected 17499), accepted: 16523 (expected 16523); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b7/frozen_t1781_b7.json, sha256 f081f1395638d51c8286c6b8a51c0b05e6763c89ee8198db34ae691be772e044, 1180 targets, 0 removals.
- Committed blobs: 1180 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1271 paths named by the manifests' enrich_current; 686 are in git, 585 are listed in the run's archived.json, 0 are missing.
- Left out of git: 882 archival files, archived (tar.gz, 27.5 MB) as claims-v2-r5/claims-v2-r5-batch7-archival.tar.gz, sha256 60a5dc066522ac82fe5d49d7543bfdb028c6e530c409d81f1fa23b7fc86cf259, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch7-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 44380024 (42.3 MB) in 1180 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 0 ().
